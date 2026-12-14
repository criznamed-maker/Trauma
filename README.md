# Consultório on-line — Dr. Murilo Gandon Brandão

Kit para montar o consultório de psiquiatria on-line e chegar ao RQE (previsto para fev/mar 2027) com pacientes na fila.

| Arquivo | O que é |
|---|---|
| [`docs/plano-consultorio.md`](docs/plano-consultorio.md) | **Comece aqui.** Plano de 90 dias: regras do CFM antes e depois do RQE, posicionamento, checklist legal e operacional, captação de pacientes e preços |
| [`docs/modelos-mensagens.md`](docs/modelos-mensagens.md) | Mensagens prontas para psicólogos, dermatologistas, colegas e para a lista de espera |
| [`docs/conteudo-12-semanas.md`](docs/conteudo-12-semanas.md) | Cronograma de Instagram e ideias de artigos para o blog |
| [`docs/plano-google-ads.md`](docs/plano-google-ads.md) | Plano de Google Ads (antes e depois do RQE), presença do seu nome na busca e estratégia de conteúdo |
| [`docs/plano-google-ads-90-dias.md`](docs/plano-google-ads-90-dias.md) + [`modelo-google-ads-90-dias.xlsx`](docs/modelo-google-ads-90-dias.xlsx) | Plano de 90 dias para 60 primeiras consultas pelo Google Ads: cidade, cenários, CAC, cronograma, anúncios, página de agendamento e mensuração |
| [`docs/plano-carreira-psiquiatria.md`](docs/plano-carreira-psiquiatria.md) + [`modelo-carreira-psiquiatria.xlsx`](docs/modelo-carreira-psiquiatria.xlsx) | Planejamento de carreira em 24 meses: mercado, carteira de pacientes, preço, duração das consultas, marketing, engenharia reversa, nicho, finanças PF × PJ, capital de giro, ética e painel de indicadores |
| [`docs/cronograma-cenarios.md`](docs/cronograma-cenarios.md) + [`cronograma-cenarios.xlsx`](docs/cronograma-cenarios.xlsx) | Cronograma dez/2026 → dez/2027 (residência, RQE, crescimento) com 3 cenários, modelos de preço, gatilhos de decisão e mensagens prontas |
| [`docs/central-atendimento.md`](docs/central-atendimento.md) | Central de atendimento da secretária: regras, técnicas de Dale Carnegie, ~45 cenários com respostas-modelo (agendamento, preço, urgência, receitas, faltas, reclamações) e prompt para assistente virtual |
| [`roteiro/COMO-MELHORAR.md`](roteiro/COMO-MELHORAR.md) | Roteiro versionado da secretária (`roteiro/roteiro.json`), casos de teste e `scripts/roteiro.py` (check/build/versao) que gera a página da central |
| [`docs/agenda-contatos.html`](docs/agenda-contatos.html) | Protótipo da agenda de contatos da secretária (estilo WhatsApp, pacientes fictícios): ficha administrativa sem dados clínicos e sugestão de resposta a partir do roteiro |
| [`docs/simulador-atendimento.html`](docs/simulador-atendimento.html) | Simulador de WhatsApp para treinar a secretária: o Claude faz pacientes fictícios (`roteiro/personas.json`) e avalia as respostas, ou duas pessoas conversam ao vivo |
| [`site/`](site/) | Site estático: página inicial, lista de espera, 4 artigos educativos (`site/conteudos/`), política de privacidade, banner de cookies e conversão do Google Ads |

## Publicar o site

1. Abra `site/index.html` e edite o bloco `window.CONFIG` no topo: CRM, WhatsApp, e-mail.
2. **Formulário:** crie um formulário gratuito no [Formspree](https://formspree.io) e cole a URL em `FORM_ENDPOINT`. Sem isso, o botão abre o WhatsApp com a mensagem preenchida.
3. **Hospedagem gratuita:** arraste a pasta `site/` em [app.netlify.com/drop](https://app.netlify.com/drop), ou ative o GitHub Pages neste repositório. Depois aponte o domínio `.med.br`.
4. **No dia do RQE:** troque `MODO: "pre-rqe"` por `MODO: "pos-rqe"`, preencha o `RQE` e o `AGENDA_URL`. O site passa a dizer "Médico Psiquiatra" e o botão vira "Agendar consulta". Troque também "Médico residente em Psiquiatria" por "Médico Psiquiatra" nos artigos e nos dados estruturados (`jobTitle`).
5. **Substituir os textos de exemplo em todo o site:** troque `SEU-DOMINIO` pelo seu domínio e `CRM-RS 00000` pelo seu CRM, em todos os arquivos de `site/` (localizar e substituir no editor).
6. **Google Analytics e Ads:** cole os IDs em `site/assets/analytics.js` (veja `docs/plano-google-ads.md`).

Para testar localmente: `cd site && python3 -m http.server 8000` e abra http://localhost:8000.
