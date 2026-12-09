from datetime import date 

 

from django.contrib import messages

from django.core.exceptions import ValidationError

from django.core.validators import validate_email

from django.shortcuts import get_object_or_404, redirect, render 

 

from vagas.dados import MINHAS_SKILLS 

from vagas.models import Area, Assinante, Empresa, Materia, Mentora, Vaga 

from vagas.regras import compatibilidade, skills_que_faltam 

 

 

def preparar(vaga): 

    """Anota na vaga o resultado das regras, para o template mostrar.""" 

    vaga.aberta = vaga.esta_aberta() 

    vaga.compatibilidade = compatibilidade(vaga.lista_de_skills(), MINHAS_SKILLS) 

    vaga.faltam = skills_que_faltam(vaga.lista_de_skills(), MINHAS_SKILLS) 

    return vaga 

 

 

def home(request): 

    abertas = Vaga.objects.filter(prazo__gte=date.today()) 

 

    destaques = [] 

    for vaga in abertas[:3]: 

        destaques.append(preparar(vaga)) 

 

    contexto = { 

        "total": abertas.count(), 

        "destaques": destaques, 

    } 

    return render(request, "vagas/home.html", contexto) 

 

 

def mural(request): 

    area = request.GET.get("area", "") 

    nivel = request.GET.get("nivel", "") 

    modalidade = request.GET.get("modalidade", "") 

 

    vagas = Vaga.objects.filter(prazo__gte=date.today()) 

    if area: 

        vagas = vagas.filter(area__nome=area) 

    if nivel: 

        vagas = vagas.filter(nivel=nivel) 

    if modalidade: 

        vagas = vagas.filter(modalidade=modalidade) 

 

    lista = [] 

    for vaga in vagas: 

        lista.append(preparar(vaga)) 

 

    contexto = { 

        "vagas": lista, 

        "total": len(lista), 

        "filtrando": area or nivel or modalidade, 

        "area": area, 

        "nivel": nivel, 

        "modalidade": modalidade, 

        "areas": Area.objects.all(), 

        "niveis": Vaga.NIVEIS, 

        "modalidades": Vaga.MODALIDADES, 

    } 

    return render(request, "vagas/mural.html", contexto) 

 

 

def detalhe(request, vaga_id): 

    vaga = get_object_or_404(Vaga, id=vaga_id) 

    return render(request, "vagas/detalhe.html", {"vaga": preparar(vaga)}) 

 

 

def mentoras(request): 

    lista = Mentora.objects.filter(publicada=True) 

 

    so_disponiveis = request.GET.get("disponiveis") == "1" 

    if so_disponiveis: 

        lista = lista.filter(disponivel=True) 

 

    contexto = { 

        "mentoras": lista, 

        "total": lista.count(), 

        "so_disponiveis": so_disponiveis, 

    } 

    return render(request, "vagas/mentoras.html", contexto) 

 

 

def sobre(request): 

    contexto = { 

        "total": Vaga.objects.count(), 

        "empresas": Empresa.objects.count(), 

    } 

    return render(request, "vagas/sobre.html", contexto) 

 

 

def contato(request): 

    return render(request, "vagas/contato.html") 

def revista(request):
    """A capa da edição: só as matérias publicadas aparecem no site."""

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Confira o e-mail e tente de novo.")
        else:
            _, nova = Assinante.objects.get_or_create(email=email)
            if nova:
                messages.success(request, "Inscrição feita. A próxima edição chega no seu e-mail.")
            else:
                messages.info(request, "Esse e-mail já está inscrito na revista.")
        return redirect("revista")

    materias = Materia.objects.filter(publicada=True)
    destaque = materias.filter(categoria="Editorial").first() or materias.first()

    contexto = {
        "materias": materias,
        "total": materias.count(),
        "destaque": destaque,
        "chamadas": [m for m in materias if destaque is None or m.id != destaque.id][:3],
    }
    return render(request, "vagas/revista.html", contexto)


def detalhe_materia(request, materia_id):
    materia = get_object_or_404(Materia, id=materia_id, publicada=True)
    return render(request, "vagas/detalhe_materia.html", {"materia": materia})
