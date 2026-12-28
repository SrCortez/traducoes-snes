# Traduções de jogos de Super Nintendo

Catálogo de traduções em português para jogos de Super Nintendo, feito para ser lido pelo
[PS2 Kit](https://github.com/SrCortez/ps2-kit). O programa lê esta lista desde a versão 0.18.0.
Hoje ele só **indica**: para cada jogo, diz que existe uma tradução, de quem é e em que página ela está. O programa
mostra o botão **Abrir site**; quem quiser baixa lá e aplica pelo "tradução de um arquivo". Nada é baixado daqui.

As fichas atuais vêm das páginas públicas do [PO.B.R.E](https://romhackers.org/traducoes/console/super-nes/) (Portal
Brasileiro de Romhacking e Emulação), lidas em 27/12/2026: jogo, grupo, versão, quanto está traduzido e o CRC32 da ROM
que a própria página informa. O crédito é de cada grupo; a qualidade de cada tradução não foi conferida por nós.

Achou algo errado numa ficha, ou é de um grupo de tradução e quer incluir, corrigir ou tirar a sua? Abra uma
[issue](https://github.com/SrCortez/traducoes-snes/issues).

## Regras

- **Nenhuma ROM**, em nenhuma forma, nem link para ROM.
- O catálogo só guarda a ficha da tradução: jogo, CRC32 da ROM, grupo, versão e página. O arquivo da tradução fica no
  endereço de quem a fez; não guardamos cópia.
- Link de download só entra com **autorização do grupo**, registrada no campo `autorizacao`. Sem autorização, a entrada
  fica só como aviso, com a página do grupo.
- Todo download tem tamanho e SHA-256 conferidos.

## Formato (versão 1)

Cada item de `traducoes` em `catalogo.json`:

| Campo | O que é |
|---|---|
| `jogo` | Nome do jogo |
| `crcRom` | CRC32 da ROM original, 8 letras/números em maiúsculas, sem cabeçalho de copiadora |
| `semCabecalho` | `true`: o CRC32 foi calculado sem o cabeçalho de copiadora |
| `grupo`, `versao`, `progresso` | Quem traduziu, versão e porcentagem (0 a 100). Versão e porcentagem podem faltar numa ficha que só indica, quando a origem não diz |
| `pagina` | Página do grupo, em `https` |
| `autorizacao` | `própria`; `autorizado: ` e onde está registrado, com data (exemplo: `autorizado: e-mail de 20/12/2026`); ou `nenhuma`. Pedido ainda sem resposta é `nenhuma` |
| `download` | Só com autorização: `url`, `bytes`, `sha256` e `tipo` (`bps`, `ips` ou `zip`) |

## Conferir

```
python scripts/conferir.py
```

Roda também a cada envio: confere o formato e baixa cada arquivo para comparar tamanho e SHA-256.
Para testar a própria conferência: `python scripts/test_conferir.py`.
