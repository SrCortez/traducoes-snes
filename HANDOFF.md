# HANDOFF — traducoes-snes

Catálogo de traduções de SNES para o PS2 Kit. Regras e formato: `README.md`. Desenho: etapa 15 do PS2 Kit
(`docs/super-nintendo.md` daquele repositório).

## Como seguir sem o Claude (26/12/2026)

- **Estado:** em construção, parado desde 17/12/2026. O catálogo está vazio e o repositório é privado, então o PS2 Kit
  ainda não consegue lê-lo (recebe 404 e segue sem aviso). A parte de Super Nintendo também está escondida no PS2 Kit público.
- **Testar:** `python scripts/conferir.py` (o catálogo) e `python scripts/test_conferir.py` (a própria conferência).
- **Publicar:** `git push` na `main`. Enquanto o repositório for privado, ninguém vê. Depois de público, **o push publica
  sozinho**: o PS2 Kit lê o `catalogo.json` direto da `main`.
- **O que roda sozinho:** a conferência no GitHub, a cada envio (`.github/workflows/conferir.yml`); o resultado aparece na
  aba Actions.
- **Se quebrar:** `git revert <commit>` e `git push`. O PS2 Kit guarda a lista por um dia.
- **Falta fazer:**
  1. Pedir autorização aos grupos de tradução; só entra link de download com um sim registrado.
  2. Decidir a licença das traduções próprias (proposta: CC BY 4.0).
  3. Decidir quando abrir o repositório ao público.
