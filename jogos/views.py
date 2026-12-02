import json
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Jogo


def jogo_para_dict(jogo):
    return {
        'id': jogo.id,
        'titulo': jogo.titulo,
        'plataforma': jogo.plataforma,
        'ano': jogo.ano,
        'concluido': jogo.concluido,
    }


def validar(dados):
    for campo in ['titulo', 'plataforma', 'ano']:
        if campo not in dados or dados[campo] is None or dados[campo] == '':
            return f'O campo {campo} é obrigatório.'
    for campo, limite in [('titulo', 150), ('plataforma', 80)]:
        if not isinstance(dados[campo], str) or not dados[campo].strip():
            return f'O campo {campo} deve conter um texto.'
        if len(dados[campo]) > limite:
            return f'O campo {campo} deve ter até {limite} caracteres.'
    if type(dados['ano']) is not int or not 1 <= dados['ano'] <= 9999:
        return 'O ano deve ser um número inteiro entre 1 e 9999.'
    if 'concluido' in dados and type(dados['concluido']) is not bool:
        return 'O campo concluido deve ser true ou false.'
    return None


@csrf_exempt
def jogos(request):
    if request.method == 'GET':
        lista = []
        for jogo in Jogo.objects.all().order_by('titulo'):
            lista.append(jogo_para_dict(jogo))
        return JsonResponse({'jogos': lista})

    if request.method == 'POST':
        try:
            dados = json.loads(request.body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            return JsonResponse({'erro': 'JSON inválido.'}, status=400)
        if not isinstance(dados, dict):
            return JsonResponse({'erro': 'Envie um objeto JSON.'}, status=400)
        erro = validar(dados)
        if erro:
            return JsonResponse({'erro': erro}, status=400)
        jogo = Jogo.objects.create(
            titulo=dados['titulo'],
            plataforma=dados['plataforma'],
            ano=dados['ano'],
            concluido=dados.get('concluido', False),
        )
        return JsonResponse(jogo_para_dict(jogo), status=201)

    return JsonResponse({'erro': 'Método não permitido.'}, status=405)


@csrf_exempt
def jogo_detalhe(request, id):
    try:
        jogo = Jogo.objects.get(id=id)
    except Jogo.DoesNotExist:
        return JsonResponse({'erro': 'Jogo não encontrado.'}, status=404)

    if request.method == 'GET':
        return JsonResponse(jogo_para_dict(jogo))

    if request.method == 'PUT':
        try:
            dados = json.loads(request.body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            return JsonResponse({'erro': 'JSON inválido.'}, status=400)
        if not isinstance(dados, dict):
            return JsonResponse({'erro': 'Envie um objeto JSON.'}, status=400)
        novos_dados = {
            'titulo': dados.get('titulo', jogo.titulo),
            'plataforma': dados.get('plataforma', jogo.plataforma),
            'ano': dados.get('ano', jogo.ano),
            'concluido': dados.get('concluido', jogo.concluido),
        }
        erro = validar(novos_dados)
        if erro:
            return JsonResponse({'erro': erro}, status=400)
        jogo.titulo = novos_dados['titulo']
        jogo.plataforma = novos_dados['plataforma']
        jogo.ano = novos_dados['ano']
        jogo.concluido = novos_dados['concluido']
        jogo.save()
        return JsonResponse(jogo_para_dict(jogo))

    if request.method == 'DELETE':
        jogo.delete()
        return HttpResponse(status=204)

    return JsonResponse({'erro': 'Método não permitido.'}, status=405)


def pagina(request):
    return render(request, 'jogos/index.html')
