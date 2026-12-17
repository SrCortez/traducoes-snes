import copy
import hashlib
import unittest

import conferir as c

DADOS = b"PATCH"
BOM = {"formato": 1, "hosts": sorted(c.HOSTS), "traducoes": [{
    "jogo": "Jogo", "crcRom": "0123ABCD", "semCabecalho": True, "grupo": "Grupo", "versao": "1.0",
    "progresso": 100, "pagina": "https://exemplo.org/", "autorizacao": "própria",
    "download": {"url": "https://github.com/a/b/releases/download/v1/x.ips", "bytes": len(DADOS),
                 "sha256": hashlib.sha256(DADOS).hexdigest(), "tipo": "ips"}}]}


class Testes(unittest.TestCase):
    def erros(self, muda=lambda t: None, dados=DADOS):
        cat = copy.deepcopy(BOM)
        muda(cat["traducoes"][0])
        return c.conferir(cat, lambda url, limite: dados)

    def test_certo(self):
        self.assertEqual([], self.erros())

    def test_autorizado(self):
        self.assertEqual([], self.erros(lambda t: t.update(autorizacao="autorizado: e-mail de 20/12/2026")))

    def test_vazio(self):
        self.assertEqual([], c.conferir({**BOM, "traducoes": []}))

    def test_so_aviso(self):
        self.assertEqual([], self.erros(lambda t: (t.pop("download"), t.update(autorizacao="nenhuma"))))

    def test_recusados(self):
        casos = {
            "sem autorização": lambda t: t.update(autorizacao="Nenhuma"),
            "pedido sem resposta": lambda t: t.update(autorizacao="pedido enviado em 20/12/2026"),
            "http": lambda t: t["download"].update(url="http://github.com/x"),
            "host de fora": lambda t: t["download"].update(url="https://github.com.mau.example/x"),
            "usuário no endereço": lambda t: t["download"].update(url="https://github.com@mau.example/x"),
            "tamanho": lambda t: t["download"].update(bytes=4),
            "sha256": lambda t: t["download"].update(sha256="0" * 64),
            "tipo": lambda t: t["download"].update(tipo="exe"),
            "crc": lambda t: t.update(crcRom="123"),
            "progresso": lambda t: t.update(progresso=101),
            "sem grupo": lambda t: t.pop("grupo"),
        }
        for nome, muda in casos.items():
            with self.subTest(nome):
                self.assertTrue(self.erros(muda))

    def test_formato_e_hosts(self):
        self.assertTrue(c.conferir({**BOM, "formato": 2}))
        self.assertTrue(c.conferir({**BOM, "hosts": ["mau.example"], "traducoes": []}))

    def test_redirecionamento_para_fora(self):
        with self.assertRaises(ValueError):
            c.SoHostsPermitidos().redirect_request(None, None, 302, "", {}, "https://mau.example/x")


if __name__ == "__main__":
    unittest.main()
