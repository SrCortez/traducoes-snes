# HANDOFF — traducoes-snes

Catálogo de traduções de SNES para o PS2 Kit. Regras e formato: `README.md`. Desenho: etapa 15 do PS2 Kit
(`docs/super-nintendo.md` daquele repositório).

## Como seguir sem o Claude (27/12/2026)

- **Estado:** público de novo desde 27/12/2026 à noite (decisão do dono), com 327 fichas (271 traduções de 196 jogos) tiradas
  das páginas públicas do PO.B.R.E (`romhackers.org`). Toda ficha só indica: sem `download`, `autorizacao: nenhuma`, e a
  `pagina` é a ficha da tradução no portal. O PS2 Kit (0.18.0 em diante) mostra "Só no site do grupo" e o botão Abrir site.
  Versão e progresso podem faltar numa ficha que só indica. Correções e pedidos de fora chegam pelas issues.
- **Testar:** `python scripts/conferir.py` (o catálogo) e `python scripts/test_conferir.py` (a própria conferência).
- **Publicar:** `git push` na `main`. **O push publica sozinho**: o PS2 Kit lê o `catalogo.json` direto da `main`.
- **O que roda sozinho:** a conferência no GitHub, a cada envio (`.github/workflows/conferir.yml`); o resultado aparece na
  aba Actions.
- **Se quebrar:** `git revert <commit>` e `git push`. O PS2 Kit guarda a lista por um dia.
- **Em pausa (decisão do dono, 27/12/2026):** o **download** de traduções pelo programa. Indicar a página pode; link de
  download só com autorização registrada do grupo.
- **Quando retomar:**
  1. Pedir autorização aos grupos de tradução; só entra link de download com um sim registrado.
  2. Decidir a licença das traduções próprias (proposta: CC BY 4.0).
