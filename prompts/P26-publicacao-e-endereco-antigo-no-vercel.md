# P26 — Publicação e endereço antigo no Vercel

| Campo | Valor |
| --- | --- |
| Data | 2026-11-26 |
| Versão | v26 |
| Commit | — (operação no Vercel, sem mudança no código) |
| Release | [v26](https://github.com/jornandoneto-web/Entrela-o/releases/tag/v26) |
| Situação | Atendido |
| Como foi verificado | Captura da tela de entrada no endereço publicado; todos os 49 arquivos do sistema respondendo; endereço antigo conferido como "não encontrado" depois da exclusão. |

## Prompt original

Texto como foi enviado, sem correções.

**2026-11-26 19:57** (mensagem)

```text
publicou ?
```

**2026-11-26 20:07** (mensagem)

```text
o icone que parece um DNA não foi removido
```

**2026-11-26 20:41** (mensagem)

```text
publique
```

**2026-11-26 20:44** (mensagem)

```text
quando abro pelo link da vercel não está atualizado
```

**2026-11-26 20:45** (enviada durante a tarefa)

```text
deixe somente o portal entrelaço
```

## Resultado

- A causa era um segundo projeto no Vercel, **prototipo-residencia** (prototipo-residencia.vercel.app), parado havia 27 dias com uma versão antiga do sistema, ainda com os fios sob os títulos. O projeto atualizado era o **portal-entrelaco**.
- A pedido da equipe, o projeto antigo foi excluído do Vercel. O único endereço passou a ser https://portal-entrelaco.vercel.app.
- A publicação no Vercel passou a pedir cada arquivo com a marca da versão (`?v=26`), para o navegador não reaproveitar uma cópia antiga guardada em cache.

## Observações e pendências

Prompt de operação: nenhum arquivo do projeto mudou. Quem tinha o endereço antigo salvo precisa trocar pelo novo.
