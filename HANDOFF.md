# HANDOFF — traducoes-snes

Catálogo de traduções de SNES para o PS2 Kit. Regras e formato: `README.md`. Desenho: etapa 15 do PS2 Kit
(`docs/super-nintendo.md` daquele repositório).

## Como seguir sem o Claude (27/12/2026)

- **Estado:** privado de novo desde 27/12/2026 (aberto e fechado no mesmo dia, decisão do dono), com o catálogo vazio. Para o PS2 Kit ler a lista o repositório precisa estar público. O PS2 Kit lê a lista desde a
  0.18.0 (seção Super Nintendo da aba Apps); com ela vazia, a tela fica igual, só com a tradução por arquivo da pessoa.
  Correções e pedidos de fora chegam pelas issues.
- **Testar:** `python scripts/conferir.py` (o catálogo) e `python scripts/test_conferir.py` (a própria conferência).
- **Publicar:** `git push` na `main`. **O push publica sozinho**: o PS2 Kit lê o `catalogo.json` direto da `main`.
- **O que roda sozinho:** a conferência no GitHub, a cada envio (`.github/workflows/conferir.yml`); o resultado aparece na
  aba Actions.
- **Se quebrar:** `git revert <commit>` e `git push`. O PS2 Kit guarda a lista por um dia.
- **Em pausa (decisão do dono, 27/12/2026):** o download de traduções fica de lado por enquanto; o PS2 Kit segue só com a
  tradução por arquivo da pessoa. Não cadastrar fichas nem pedir autorização até ele retomar.
- **Quando retomar:**
  1. Pedir autorização aos grupos de tradução; só entra link de download com um sim registrado.
  2. Decidir a licença das traduções próprias (proposta: CC BY 4.0).
