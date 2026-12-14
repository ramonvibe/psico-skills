---
name: psico-design-pagina
description: Psicologia da percepção aplicada ao design visual de páginas (landing, home, página de produto, tela de app). Use ao decidir layout, hierarquia, estética, cor, tipografia, densidade, primeira impressão, credibilidade visual e onde a atenção vai cair. Não cobre o texto e a mecânica do botão de ação (use psico-cta-conversao), a eficiência de interação (psico-usabilidade), retenção (psico-criacao-produto) nem compartilhamento (psico-distribuicao). Combine com a skill impeccable para a execução visual.
---

# Psicologia do design de página

Baseada em 36 artigos (1968–2023). As fichas completas estão em `references/fichas.md`, e os ids `[NNN]` remetem a elas. Para calibrar a confiança, veja `references/replicacao.md`.

## Força da evidência

- **A**: meta-análise corrigida por viés, ou replicação pré-registrada em vários laboratórios.
- **B**: RCT de campo grande, ou meta-análise sem correção.
- **C**: estudo único de laboratório, ou correlacional.
- **D**: teoria ou revisão narrativa.
- **X**: falhou ao replicar.

Quase tudo em design visual é **C**: estudos pequenos, com universitários de países ricos e medidas de percepção, não de comportamento. Trate cada regra como aposta com bom prior e valide com teste.

## O que fazer

1. **A primeira tela decide se a pessoa fica, não se ela compra.** O julgamento de apelo visual se forma em cerca de 50 ms e quase não muda até 500 ms [001] (C). Em sites de saúde, o visual pesou na *rejeição* rápida, enquanto credibilidade e conteúdo pesaram na *escolha* [016] (C). Em 2.684 avaliações, a aparência foi o item mais citado ao julgar credibilidade [015] (C).
   → Modelo em dois estágios: o design é o filtro de entrada e o conteúdo fecha. Gaste esforço visual para não ser descartado, mas não espere que o visual converta sozinho.

2. **Seja prototípico na estrutura e original na marca.** A baixa complexidade visual e a alta prototipicidade (cara de "site desse tipo") predizem melhor primeira impressão [006][007] (C). Cor e complexidade explicam cerca de metade da variância do apelo, e a idade e a escolaridade mudam o ponto ótimo [006].
   → Use a estrutura que o público já conhece para a categoria (onde ficam menu, preço, login) e diferencie em tipografia, imagem, tom e cor.

3. **Fluência: o fácil de processar parece bonito, verdadeiro e confiável** [008][009] (D, base sólida).
   - O inverso falhou: fonte difícil "para aprender melhor" não replicou em 17 estudos [010→011] (X).
   - Não degrade a legibilidade por nenhum motivo: contraste alto, hierarquia óbvia, agrupamento por proximidade e semelhança [029] (D).

4. **Estética e usabilidade se contaminam nos dois sentidos.**
   - A beleza aumenta a usabilidade *percebida* [002][003][034] (C).
   - Uma experiência frustrante reduz a beleza percebida [005] (C).
   - Beleza e "bondade" são dimensões distintas [004].
   - **Veredicto:** o halo [033] existe, mas é frágil. O visual compra tolerância no primeiro contato e perde para a fricção no uso. Em testes, meça desempenho separado da opinião.

5. **A atenção segue saliência e tarefa, não intenção do designer.** A saliência visual (contraste, cor, movimento) puxa o olhar [030][014] (D/C). Quem está focado numa tarefa deixa de ver até o que é óbvio [031] (C).
   → O que importa precisa estar *no caminho da tarefa* (perto do campo, do preço, do botão), não num banner lateral.

6. **O que parece anúncio é ignorado.** A cegueira a banners persiste mesmo com cor e relevância [012] (C).
   → Nunca dê ao conteúdo importante (aviso, oferta, CTA) a forma de anúncio: caixa colorida isolada no topo ou na lateral, carrossel, imagem com texto embutido.

7. **Destaque funciona por contraste com o resto, e só se for um.** O efeito de isolamento [032] mostra que algo se destaca por diferir de um conjunto *coerente*. Dez destaques equivalem a nenhum.
   → Um elemento primário por tela. Os demais ficam neutros.

8. **Não existe cor mágica.** O "efeito vermelho" não replicou com 830 participantes [023] (X). A revisão sobre psicologia da cor pede cautela [022] (D). Preferências cromáticas seguem associações aprendidas, que são culturais [021] (C).
   → Cor serve para hierarquia, estado e contraste legível [024] (C), e para identidade. Discussão de "botão verde × laranja" é discussão de contraste com o entorno.

9. **Texto na tela.**
   - Largura de linha e espaçamento afetam a leitura em tela, mas o ótimo depende do contexto [025] (D).
   - Leitura dinâmica e RSVP trocam velocidade por compreensão [026] (D).
   → Escreva para escaneamento: títulos que informam, frases curtas, listas, o essencial no início de cada bloco.

10. **Familiaridade ajuda, até saturar.**
    - A mera exposição aumenta a preferência [027][028] (B na meta-análise de 1989).
    - O efeito é condicionado e tem forma de U invertido [185] (ver fichas da skill psico-distribuicao).
    → Consistência visual entre páginas e com o mercado ajuda. Repetir o mesmo apelo na mesma tela não.

11. **Formas curvas** são levemente preferidas a angulosas [020] (C, efeito pequeno). Vale como desempate, não como estratégia.

12. **Cultura muda os pesos** [017] (C, 3 países). Público brasileiro não é o público dos estudos (em geral EUA, Europa e universitários). Teste com o público real antes de tratar qualquer item acima como lei.

## Conflitos resolvidos

| Conflito | Veredicto |
|---|---|
| A beleza torna usável [002] × o uso torna belo [005] | Causalidade recíproca. A beleza domina antes do uso e a experiência domina depois. |
| O visual gera credibilidade [015] × o visual só serve para rejeitar [016] | Os dois são verdadeiros em estágios diferentes: o visual filtra e o conteúdo escolhe. |
| A disfluência ajuda a aprender [010] × não ajuda [011] | Fica [011]: são 17 estudos contra um. A disfluência sai do repertório. |
| A cor muda o comportamento [022] × o vermelho não replica [023] | Fica [023] para alegações específicas. A cor trabalha por contraste e associação, não por efeito fisiológico. |

## Mitos a não repetir

- "Vermelho/laranja converte mais": X [023].
- "Fonte difícil faz lembrar": X [011].
- "Bonito resolve usabilidade": falso [005][004].
- "Padrão F/Z universal" e "geração Y lê diferente": os dados vêm de amostras pequenas e específicas [014][035].

## Checklist rápido

- [ ] Em 1 segundo dá para saber o que é, para quem é e qual a ação principal?
- [ ] A estrutura é a esperada para a categoria?
- [ ] Há um único destaque primário, e ele está no caminho da tarefa?
- [ ] Nada importante tem forma de anúncio?
- [ ] O contraste e a legibilidade estão altos em todo o texto?
- [ ] O conteúdo que fecha a decisão (prova, preço, garantia) está logo abaixo da primeira dobra?
- [ ] Há teste com o público real, medindo comportamento e não só opinião?
