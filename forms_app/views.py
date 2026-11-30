from django.http import HttpResponse
from django.shortcuts import render,get_object_or_404,redirect
from .forms import FormContatto
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from .models import Contatto
# Create your views here.
def contatti(request):
    #form = FormContatto()
    #Se la richiesta è di tipo POST, possiamo processare i dayi
    if request.method == "POST":
        #Creiamo l'istanza del form e la popoliamo con i dati della POST request (operazione di "binding")
        form=FormContatto(request.POST)
        if form.is_valid():
            #A questo punto possiamo usare i dati validi
            #La funzione .cleaned_data["nome_dato"] ci permette di accedere ai dati validati e convertiti in tipi standard di Python
            print("Il Form è valido!")
            print("NOME:",form.cleaned_data["nome"])
            print("COGNOME:",form.cleaned_data["cognome"])
            print("EMAIL:",form.cleaned_data["email"])
            print("CONTENUTO:",form.cleaned_data["contenuto"])
            print("Salvo contatto nel database")
            nuovo_contatto = form.save()
            print("new_post: ",nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)
            #Ringraziamo l'utente per averci contattato (potevamo anche fare un redirect ad un'altra pagina)
            return HttpResponse("<h1>Grazie per averci contattato!<h1>")
    #Se la richiesta ha qualsiasi metodo che non sia POST, allora creo il form di default vuoto
    else:
        form=FormContatto()
    #Arriveremo a questo punto se si tratta della prima volta che la pagina viene richiesta (metodo GET), o se il form non è valido e ha errori
    context ={"form":form}
    return render(request, "forms_app/contatto.html",context)
def lista_contatti(request):
    utenti=Contatto.objects.all()
    context={
        'contatti':utenti
    }
    return render(request,'forms_app/lista_contatti.html',context)
'''
@login_required
è un decorator utilizzato per protegger le views e garantire che solo gli utenti autenticati possano usarla
I decorator consentono di modificare il comportamento di una funzione o di una classe senza modifcarne il codice
In questo caso aggiunge la funzionalità aggiuntiva di permettere la modifica solo ad utente loggato
'''
@login_required(login_url="/accounts/login")
def modifica_contatto(request,pk):
    contatto=get_object_or_404(Contatto,id=pk)
    '''
    Se l'oggetto non viene trovato, get_object_or_404 restituisce una pagina di errore HTTP 404 (pagina non trovata)
    In Django, ci sono principalmente due tipi di richieste HTTP che una view può gestire: GET e POST.
    Le richieste GET sono utilizzate per recuperare dati dal server,
    mentre le richieste POST sono utilizzate per inviare dati al server,
    ad esempio quando si invia un modulo HTML come in questo caso.
    '''
    if request.method == "GET": #prima chiamata GET per caricare il form
        form = FormContatto(instance=contatto) #Al costruttore del form passo il contatto prelevato dal db
    if request.method == "POST": #seconda chiamata post per modificare il contatto
        form=FormContatto(request.POST, instance=contatto)
        if form.is_valide():
            form.save()
            return redirect('forms_app:lista_contatti') #Url che reindirizza a lista_contatti.html
    context={'form':form,'contatto':contatto}
    return render(request, 'forms_app/modifica_contatto.html',context)
#decoratore che permette di cancellare il conttato solo ad un admin
@staff_member_required(login_url="/accounts/login")
def elimina_contatto(request,pk):
    contatto = get_object_or_404(Contatto, id=pk)
    if request.method == "POST": #vuol dire che l'utente ha inviato il form che conferma l'eliminazione
        contatto.delete() #elimina il contatto
        return redirect('forms_app:lista_contatti')
    context={'contatto':contatto}
    return render(request,"forms_app/elimina_contatto.html",context),