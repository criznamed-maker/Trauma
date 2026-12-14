# Como melhorar o roteiro da secretária

O roteiro mora num arquivo só: `roteiro/roteiro.json`. A página da central, o documento de leitura (`ROTEIRO.md`) e os testes são gerados a partir dele. Para mudar uma resposta, mude o JSON, nunca a página.

## Arquivos

| Arquivo | O que é | Quem edita |
|---|---|---|
| `roteiro/roteiro.json` | As 47+ respostas-modelo, exemplos e histórico de versões | Claude (a partir do seu retorno) |
| `roteiro/casos-teste.json` | Mensagens de teste e o que a resposta deve ou não conter | Claude; cada problema real vira um caso |
| `roteiro/central.template.html` | Visual e lógica da página | Só quando mudar o layout |
| `scripts/roteiro.py` | Verifica as regras e gera a página | — |
| `roteiro/agenda.template.html` | Protótipo da agenda de contatos | Só quando mudar o layout |
| `roteiro/simulador.template.html`, `roteiro/personas.json` | Simulador de treino e os pacientes fictícios que o Claude interpreta | Claude; cada situação difícil real pode virar uma persona |
| `roteiro/comum.js` | Detecção de risco e de assunto usada pela agenda e pelo simulador | Claude |
| `docs/central-atendimento.html`, `docs/agenda-contatos.html`, `docs/simulador-atendimento.html`, `roteiro/ROTEIRO.md` | Gerados; não editar à mão | — |

## O ciclo (uma rodada leva poucos minutos)

1. **Você me manda o retorno** num destes formatos, quantos quiser de uma vez:

   ```
   MENSAGEM: (o que o paciente escreveu, sem nome, CPF, telefone ou detalhe que identifique)
   FASE: antes do RQE | depois do RQE
   RESPOSTA QUE SAIU: (cole, se tiver)
   PROBLEMA: frio demais / longo / errou o preço / prometeu algo / faltou cenário / ...
   COMO EU QUERIA: (opcional, do seu jeito)
   ```

   Também vale: "a secretária perguntou X e não tinha modelo", "esse cenário nunca aparece, pode tirar", "paciente reclamou de Y".

2. **Eu atualizo** `roteiro.json` (ajusto ou crio o cenário) e acrescento em `casos-teste.json` um caso que pega exatamente esse erro, para ele não voltar.

3. **Eu rodo** `python3 scripts/roteiro.py check` e `build`. O `check` barra:
   - urgência sem 188/190/192;
   - promessa de cura ou resultado, "últimas vagas", "promoção" e afins;
   - "é psiquiatra" fixo no texto (antes do RQE a página troca `[psiq]` pela formulação de residente);
   - dose em mg;
   - respostas longas demais para WhatsApp (avisa acima de 700 caracteres);
   - marcadores desconhecidos.

4. **Eu registro a versão**: `python3 scripts/roteiro.py versao "o que mudou"` (1.0 → 1.1 …).

5. **Eu republico** a central no mesmo link, então quem já usa não precisa trocar nada.

6. **Você (ou a secretária) roda os testes** na seção "Testar o roteiro" da página: cada caso é enviado ao Claude e marcado como passou/falhou. Se algo falhar, me mande o print e voltamos ao passo 2.

## Regras que nenhuma melhoria pode quebrar

- Não anunciar especialidade antes do RQE.
- Não orientar dose, diagnóstico ou troca de remédio por mensagem.
- Risco: acolher e indicar 192 / emergência / CVV 188 primeiro, e avisar o Dr. Murilo.
- Sem promessa de cura, urgência artificial ou desconto como isca.
- Paciente do ambulatório da residência continua no serviço; não é convidado para o particular.
- Nada de dados de saúde de paciente em ferramenta de anúncio.

As técnicas de Carnegie (nome, interesse genuíno, deixar a pessoa falar, dar a ideia como dela) servem para acolher, nunca para pressionar quem está fragilizado.

## Treino com o simulador

No simulador, depois da avaliação, abra "Levar para o roteiro" e copie o bloco: ele já vem no formato acima. Cole na conversa comigo para virar melhoria do roteiro e caso de teste.

## Dica: as melhores fontes de melhoria

- Mensagens que a secretária demorou para responder ou respondeu "vou ver com o doutor".
- Pacientes que perguntaram o preço e sumiram.
- Qualquer resposta que você mesmo reescreveu antes de enviar.

Junte 5 a 10 por semana e mande de uma vez.
