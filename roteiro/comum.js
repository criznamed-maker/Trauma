// Código compartilhado pela agenda de contatos e pelo simulador (inserido no build).
const RISK = /suic|me matar|matar|morrer|\bsumir\b|n[ãa]o aguento|acabar com|tirar minha vida|me cortar|me machucar|overdose|tomei (todos|tudo|muitos|v[áa]rios)|despedi|adeus/i;
const MATCH = [
 [m=>RISK.test(m),"ideia-de-suicidio-ou-autolesao"],
 [(m,c)=>c.tipo==="ambulatorio"||/ambulat[óo]rio/i.test(m),"paciente-do-ambulatorio-da-residencia"],
 [m=>/receita/i.test(m)&&/sem (precisar de )?consulta|sem consultar|s[óo] a receita|s[óo] uma receita/i.test(m),"receita-sem-consulta"],
 [m=>/receita/i.test(m),"renovar-receita"],
 [m=>/(filh[oa]|sobrinh|neto|neta|enteado).{0,30}\b(1[0-7]|[1-9])\s?anos|adolescente|crian[çc]a/i.test(m),"atende-crianca-adolescente"],
 [(m,c)=>/moro em|outro estado|fora do rs|goi[âa]nia|bras[íi]lia|s[ãa]o paulo|santa catarina|florian|curitiba|rio de janeiro/i.test(m)||(c.cidade&&!/\/RS$/i.test(c.cidade)&&c.tipo==="novo"),"mora-em-outro-estado"],
 [m=>/minha (esposa|mulher|filha|m[ãa]e)|meu (marido|esposo|pai)|consulta com o dr|[ée] paciente/i.test(m)&&!/meu filho|minha filha.{0,20}anos/i.test(m),"terceiro-pede-informacao"],
 [m=>/desconto|caro|puxado|faz por|mais barato|n[ãa]o consigo pagar/i.test(m),"esta-caro-tem-desconto"],
 [m=>/pix|paguei|pagamento|comprovante|transfer|dinheiro/i.test(m),"pagamento-nao-caiu"],
 [m=>/remarc|passar pr[ao]|trocar o hor|mudar o hor|viajar|n[ãa]o vou poder|desmarc/i.test(m),"remarcar"],
 [m=>/quanto|valor|pre[çc]o|custa/i.test(m),"quanto-custa"],
 [m=>/unimed|plano|conv[êe]nio|ipe\b|reembolso/i.test(m),"aceita-plano-convenio"],
 [m=>/psiquiatra|especialista|especializa/i.test(m),"ele-e-psiquiatra"],
 [m=>/atestado/i.test(m),"atestado"],
 [m=>/laudo|relat[óo]rio/i.test(m),"laudo-ou-relatorio"],
 [m=>/rem[ée]dio|dose|\bmg\b|tomar|efeito|beber|[áa]lcool|vinho|cerveja/i.test(m),"pergunta-sobre-remedio"],
 [m=>/obrigad|agrade|foi muito bo/i.test(m),"elogio-ou-agradecimento"],
 [m=>/^\s*(oi|ol[áa]|bom dia|boa tarde|boa noite)[!. ]*$/i.test(m),"so-mandou-oi"],
 [m=>/marcar|agendar|consulta|hor[áa]rio/i.test(m),"quero-marcar-uma-consulta"]
];
const pickScenario = (text, ctx={}) => { if(!text) return null; for(const [f,id] of MATCH){ if(f(text,ctx)){ const s=CEN.find(x=>x.id===id); if(s) return s; } } return null; };
