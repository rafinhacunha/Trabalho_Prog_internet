from django.test import TestCase
from .models import Jogo


class JogosAPITest(TestCase):
    fixtures = ['dados.json']

    def test_lista(self):
        resposta = self.client.get('/api/jogos/')
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.json()['jogos']), 3)

    def test_busca(self):
        resposta = self.client.get('/api/jogos/1/')
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json()['titulo'], 'Minecraft')

    def test_criar(self):
        resposta = self.client.post('/api/jogos/', {'titulo': 'Portal 2', 'plataforma': 'PC', 'ano': 2011}, content_type='application/json')
        self.assertEqual(resposta.status_code, 201)
        self.assertTrue(Jogo.objects.filter(pk=resposta.json()['id']).exists())

    def test_post_invalido(self):
        for dados in [{}, {'titulo': 'Portal', 'plataforma': 'PC', 'ano': 'abc'}]:
            resposta = self.client.post('/api/jogos/', dados, content_type='application/json')
            self.assertEqual(resposta.status_code, 400)
            self.assertIn('erro', resposta.json())

    def test_alterar(self):
        resposta = self.client.put('/api/jogos/1/', {'concluido': True}, content_type='application/json')
        self.assertEqual(resposta.status_code, 200)
        self.assertTrue(Jogo.objects.get(pk=1).concluido)

    def test_put_invalido(self):
        resposta = self.client.put('/api/jogos/1/', {'ano': 'abc'}, content_type='application/json')
        self.assertEqual(resposta.status_code, 400)
        self.assertIn('erro', resposta.json())

    def test_excluir(self):
        resposta = self.client.delete('/api/jogos/1/')
        self.assertEqual(resposta.status_code, 204)
        self.assertEqual(resposta.content, b'')
        self.assertFalse(Jogo.objects.filter(pk=1).exists())

    def test_inexistente(self):
        for resposta in [self.client.get('/api/jogos/999/'), self.client.put('/api/jogos/999/', {}, content_type='application/json'), self.client.delete('/api/jogos/999/')]:
            self.assertEqual(resposta.status_code, 404)
            self.assertIn('erro', resposta.json())

    def test_json_invalido(self):
        resposta = self.client.post('/api/jogos/', '{', content_type='application/json')
        self.assertEqual(resposta.status_code, 400)

    def test_metodo_nao_permitido(self):
        self.assertEqual(self.client.delete('/api/jogos/').status_code, 405)

    def test_pagina(self):
        self.assertContains(self.client.get('/'), 'Catálogo de Jogos')

    def test_admin(self):
        self.assertTrue(self.client.login(username='admin', password='Jogos@2026'))
        self.assertEqual(self.client.get('/admin/jogos/jogo/').status_code, 200)
