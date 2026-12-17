# Traduções de jogos de Super Nintendo

Catálogo de traduções em português para jogos de Super Nintendo, feito para ser lido pelo
[PS2 Kit](https://github.com/SrCortez/ps2-kit). **Ainda está vazio** e o programa ainda não o usa.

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
| `grupo`, `versao`, `progresso` | Quem traduziu, versão e porcentagem (0 a 100) |
| `pagina` | Página do grupo, em `https` |
| `autorizacao` | `própria`, o registro do pedido com data, ou `nenhuma` |
| `download` | Só com autorização: `url`, `bytes`, `sha256` e `tipo` (`bps`, `ips` ou `zip`) |

## Conferir

```
python scripts/conferir.py
```

Roda também a cada envio: confere o formato e baixa cada arquivo para comparar tamanho e SHA-256.
Para testar a própria conferência: `python scripts/test_conferir.py`.
