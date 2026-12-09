from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from vagas.dados import VAGAS
from vagas.models import Assinante, Materia


class VagasViewsTests(SimpleTestCase):
    def test_home_page_renders(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "DevElas")
        self.assertContains(response, "Ver vagas")

    def test_mural_page_lists_all_vagas(self):
        response = self.client.get(reverse("mural"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["vagas"]), len(VAGAS))
        self.assertContains(response, "Mural de vagas")

    def test_mural_filter_by_modalidade(self):
        response = self.client.get(reverse("mural"), {"modalidade": "Remoto"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total"], 2)
        self.assertTrue(all(vaga["modalidade"] == "Remoto" for vaga in response.context["vagas"]))
        self.assertContains(response, "na modalidade Remoto")

    def test_detail_page_renders_for_existing_vaga(self):
        response = self.client.get(reverse("detalhe", args=[1]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Desenvolvedora Python Júnior")

    def test_detail_page_raises_404_for_invalid_vaga(self):
        response = self.client.get(reverse("detalhe", args=[999]))

        self.assertEqual(response.status_code, 404)



class RevistaTests(TestCase):
    def setUp(self):
        self.publicada = Materia.objects.create(
            titulo="Editorial de estreia",
            categoria="Editorial",
            resumo="Por que criamos o Coletivo.",
            texto="Texto do editorial.",
            publicada=True,
        )
        self.rascunho = Materia.objects.create(
            titulo="Depoimento em revisão",
            categoria="Comunidade",
            resumo="Ainda não vai para o site.",
            texto="Texto do depoimento.",
            publicada=False,
        )

    def test_revista_mostra_so_publicadas(self):
        response = self.client.get(reverse("revista"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Editorial de estreia")
        self.assertNotContains(response, "Depoimento em revisão")

    def test_detalhe_de_materia_despublicada_da_404(self):
        response = self.client.get(reverse("detalhe_materia", args=[self.rascunho.id]))

        self.assertEqual(response.status_code, 404)

    def test_assinatura_da_newsletter(self):
        self.client.post(reverse("revista"), {"email": "leitora@exemplo.com"})
        self.client.post(reverse("revista"), {"email": "leitora@exemplo.com"})

        self.assertEqual(Assinante.objects.count(), 1)
