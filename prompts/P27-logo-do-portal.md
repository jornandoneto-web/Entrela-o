# P27 — Logo do portal

| Campo | Valor |
| --- | --- |
| Data | 2026-12-09 |
| Versão | v27 |
| Commit | ver a release v27 |
| Release | [v27](https://github.com/jornandoneto-web/Entrela-o/releases/tag/v27) |
| Situação | Atendido |
| Como foi verificado | Teste automático de 135 telas para 16 usuários, sem erro e com a logo em todos os perfis; capturas da tela de entrada, do painel e da versão para celular conferidas. |

## Prompt original

Texto como foi enviado, sem correções.

**2026-12-09 09:09** (mensagem, com a imagem da logo anexada)

```text
Essa é a logo do portal, adicione ela
```

## Resultado

- A logo criada pela equipe (livro aberto envolvido pela fita violeta, sobre fundo escuro) entrou como ícone de cantos arredondados:
  - na barra lateral, ao lado do nome Entrelaço;
  - no topo da versão para celular;
  - na tela de entrada, sobre o painel violeta;
  - no ícone da aba do navegador.
- O fundo escuro da imagem original foi mantido: sem ele, o livro branco some nos fundos claros e a fita violeta some no painel violeta.
- Novos arquivos: `assets/logo-entrelaco.png` (256 px), `assets/favicon.png` (64 px) e `assets/logo-entrelaco-original.png` (a imagem enviada).

## Arquivos alterados

| Arquivo | Mudança |
| --- | --- |
| `app.js` | alterado |
| `index.html` | alterado |
| `assets/logo-entrelaco.png` | novo |
| `assets/favicon.png` | novo |
| `assets/logo-entrelaco-original.png` | novo |
| `CHANGELOG.md` | alterado |
| `prompts/` | P25 completado, P26 e P27 novos, matriz e PDF atualizados |
