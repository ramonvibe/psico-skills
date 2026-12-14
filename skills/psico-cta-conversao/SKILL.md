---
name: psico-cta-conversao
description: Psicologia da decisão aplicada a CTA e conversão. Use ao escrever ou revisar botões, ofertas, páginas de preço, planos, checkout, opt-in, formulários de cadastro, pedidos de permissão, urgência, escassez, prova social, avaliações, ancoragem de preço, defaults e opções pré-marcadas. Também serve para auditar padrões obscuros (dark patterns). Não cobre layout ou estética (psico-design-pagina), eficiência de interação (psico-usabilidade), retenção (psico-criacao-produto) nem viralidade (psico-distribuicao).
---

# Psicologia do CTA e da conversão

Baseada em 49 artigos (1966–2022). As fichas estão em `references/fichas.md`, e os ids `[NNN]` remetem a elas. Escala de evidência: A = meta-análise corrigida ou replicação multilab; B = campo grande ou meta-análise sem correção; C = estudo único; D = teoria; X = não replicou.

## Calibragem antes de tudo: os efeitos publicados são inflados

- Em 126 RCTs de unidades de nudge (23 milhões de pessoas), o efeito médio foi **+1,4 p.p.**, contra **+8,7 p.p.** nos artigos acadêmicos. Viés de publicação e baixo poder explicam cerca de 70% da diferença [044] (B).
- Corrigindo o viés, a meta-análise de nudges cai de d=0,43 para **d≈0,04** [042→043] (A). Lembretes e informação ficam com evidência *contra*. Mudanças de estrutura (defaults) ficam *indefinidas*, isto é, não refutadas.
- Na prática:
  - Espere ganhos de 1 a 2 p.p. por intervenção.
  - Calcule o tamanho de amostra antes de rodar um A/B.
  - Desconfie de "case com +300%".
  - Teste várias ideias em paralelo, porque juízes imparciais não previram quais das 54 intervenções de um megaestudo funcionariam, e só 8% tiveram efeito depois que o estímulo parou [084] (B).

## O que fazer

1. **O default é a alavanca mais forte, e serve ao usuário ou não serve.** A meta-análise de 58 estudos (N=73.675) achou d=0,68, cerca de 27 p.p. em escolhas binárias, com efeito maior quando o default parece recomendação ou status quo [041] (B). Corrigido o viés, fica indefinido, mas é o único grupo que não caiu [043].
   → Pré-selecione o plano, a quantidade ou a opção que *você recomendaria a um amigo*. Diga que é recomendação e deixe a saída a um clique [040].
   → Opt-in pré-marcado para marketing, seguro adicional ou doação é padrão obscuro, além de ilegal pela LGPD e pelo CDC.

2. **Sobrecarga de escolha existe só sob condições.** O estudo famoso das geleias [037] (C) se dilui: a meta-análise de 50 experimentos dá efeito médio **zero** [038] (B). A segunda meta-análise mostra quando ele aparece [039] (B): opções complexas, difíceis de comparar, preferência incerta e pessoa querendo poupar esforço.
   → Em página de planos: 3 ou 4 opções com atributos alinhados em tabela e uma marcada como recomendada.
   → Em catálogo: mantenha o sortimento e dê filtros, ordenação e "mais escolhido".

3. **Opção isca (efeito de atração) funciona em tabela numérica e some em produto sensorial** [045][047] × [046] (C).
   → Pode ajudar numa tabela de preços com atributos numéricos. Não espere efeito em fotos, experiências ou produto testado. Se usar, a isca precisa ser uma opção real e vendável.

4. **Aversão à perda é real em risco, mas não é regra de copy.**
   - A teoria da perspectiva replicou em 19 países e mais de 4 mil pessoas, com efeitos menores [048→050] (B).
   - A revisão crítica mostra que perdas *não* pesam mais que ganhos de forma geral, sobretudo em valores pequenos [049] (D).
   - **Veredicto:** "Não perca" só funciona quando há perda concreta e verificável (trabalho não salvo, crédito que expira, preço que muda numa data). Para o resto, descreva o ganho com clareza [051].

5. **Âncora: a informativa sim, a arbitrária não.** O clássico do número aleatório [052] (C) falhou ao replicar com mais poder [053] (X para âncoras arbitrárias).
   → Preço de referência real ("plano anual = 10 meses do mensal") ajuda a julgar. "De R$ 999 por R$ 99" falso é ilegal e corrói a confiança.

6. **Preço: apresentação muda a percepção, mas a ocultação vence só no curto prazo.**
   - O grátis tem peso desproporcional [054] (C). Um plano gratuito ou um primeiro mês grátis muda a escolha, mas precisa de condições claras.
   - O dígito à esquerda (R$ 49,90 vs R$ 50) mexe com a percepção perto de limiares [055] (C).
   - "Centavos por dia" reduz a sensação de custo [056] (C). Mostre também o total.
   - No StubHub, esconder taxas até o fim *aumentou* a quantidade e o valor das compras [076] (B). **Veredicto:** funciona, e por isso é a definição de padrão obscuro (drip pricing), proibido pelo CDC. Mostre o preço final desde o início.

7. **Escassez e urgência só valem quando são reais.** Escassez aumenta o valor percebido [057][058] (C/B). Pressão de tempo distorce o julgamento de preço [073] (C). Padrões obscuros leves *dobraram* a adesão a um serviço duvidoso e os agressivos quase *quadruplicaram*, mas o "aja agora" sozinho não vendeu o serviço caro, e o que funcionou foi ocultação, pergunta-armadilha e obstrução [071] (C). Uma varredura de cerca de 11 mil lojas achou 1.818 ocorrências de padrões obscuros, e 183 sites eram enganosos de fato [070] (C).
   → Prazo real, estoque real, vaga real, com o motivo. Contador que reinicia ao recarregar é fraude. Se a escassez gerar reatância (sensação de manipulação), ela inverte [059] (D).

8. **Prova social: verdadeira, específica e sem bumerangue.**
   - A norma descritiva ("a maioria faz X") funciona [061] (C), mas na replicação não superou o apelo comum [062] (C). Não é bala de prata.
   - **Bumerangue:** mostrar a média puxa para baixo quem está acima dela. Somar aprovação explícita (☺) elimina o efeito [063] (C).
   - Avaliações só ajudam se forem vistas [081], e as pessoas preferem mais avaliações a uma nota melhor [069] (C).
   → Mostre nota, quantidade, distribuição e data. Nunca diga "só 5% das pessoas fazem X" quando você quer que façam.

9. **Autonomia explícita aumenta a adesão.** "Mas você é livre para recusar" aumenta a aceitação, segundo meta-análise de 42 estudos [068] (B), com efeito menor quando a decisão não é imediata. Também reduz reatância [059].
   → Microcopy perto do CTA: "Cancele quando quiser", "Sem cartão", "Você pode mudar depois". Isso responde à objeção e devolve o controle.

10. **Dê um motivo, mesmo que curto.** "Porque..." aumentou a adesão a pedidos pequenos, mesmo com motivo vazio [064] (C, antigo). Para pedidos grandes, o motivo precisa ser real.
    → O CTA e o texto ao lado dizem *o que acontece* e *por quê*: "Criar conta e importar planilha", não "Enviar".

11. **Escadas de compromisso: pequeno primeiro, mas sem armadilha.** Pé na porta [065][066] e porta na cara [067] (C/D) funcionam com efeito modesto e variável.
    → Primeiro passo de baixo custo (e-mail, teste sem cartão) e depois o pedido maior. Cada passo é consentimento separado e recusável.

12. **Profundidade do argumento depende do envolvimento** [074] (D).
    - Compra barata e rápida: sinais periféricos (selo, prova social, clareza).
    - Compra cara ou B2B: argumento verificável, comparação, garantia e demonstração.
    - Em avaliação isolada, atributos fáceis de julgar dominam [083] (C). Ofereça comparação lado a lado quando ajudar.

13. **Mostre o trabalho que está sendo feito.** A ilusão de trabalho mostra que exibir o esforço real (buscando, comparando, gerando) aumenta o valor percebido e a satisfação, mesmo com espera maior [077] (C).
    → Em geração com IA, busca ou cálculo, mostre as etapas reais. Nunca invente espera.

14. **Curiosidade puxa o clique, mas a promessa tem de ser cumprida.** A lacuna de informação motiva a busca [082] (D). Palavras negativas aumentam o clique em manchetes [176] (B, ver psico-distribuicao).
    → Um título que abre a lacuna é legítimo se o destino a fecha. Clickbait aumenta o clique e destrói a confiança na volta.

## Mitos e efeitos que caíram

- "Seja um eleitor" (substantivo identitário) > "vote": não replicou [078→079] (X).
- Assinatura no topo do formulário reduz desonestidade: não replicou, e o estudo original foi retratado por dados fabricados [075] (X).
- "Esgotamento do ego / fadiga de decisão" como justificativa de CTA: replicação multilab falhou [119, fichas de psico-usabilidade] (X).
- "Mais de 7 opções derruba a conversão": efeito médio zero [038].

## Linha ética (inegociável)

O teste é: se o usuário entendesse exatamente o que a interface faz, ele concordaria? Se não, é padrão obscuro [070][071][072]. Ocultar o preço, pré-marcar extras, confirmshaming ("Não, prefiro pagar mais"), obstruir o cancelamento e criar urgência falsa aumentam a conversão de curto prazo, geram risco legal (CDC, LGPD, Procon) e aumentam o churn e os reembolsos.

## Checklist de CTA

- [ ] O verbo diz o resultado ("Começar teste grátis"), não a mecânica ("Enviar")?
- [ ] Há uma ação primária por tela, com secundária neutra?
- [ ] A objeção principal está respondida ao lado do botão (custo, compromisso, tempo)?
- [ ] O default é o que você recomendaria, sinalizado como recomendação?
- [ ] O preço final aparece antes do clique?
- [ ] A urgência e a escassez são verdadeiras e têm motivo?
- [ ] A prova social é real, recente e sem bumerangue?
- [ ] O A/B tem amostra calculada para detectar cerca de 1–2 p.p.?
