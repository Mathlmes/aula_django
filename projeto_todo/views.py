from django.http import HttpResponse

def aluno_view(request):
    return HttpResponse("Realizado com sucesso a atividade")