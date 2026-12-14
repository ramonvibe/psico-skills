---
name: psico-usabilidade
description: Psicologia cognitiva e motora aplicada à usabilidade de interfaces web e mobile. Use ao projetar ou revisar navegação, menus, formulários, alvos de toque, tempos de resposta e loading, mensagens de erro, fluxos de várias etapas, interrupções, acessibilidade, e ao planejar testes de usabilidade (quantos usuários, que métricas). Não cobre estética e primeira impressão (psico-design-pagina), persuasão no CTA (psico-cta-conversao), hábito e retenção (psico-criacao-produto) nem viralidade (psico-distribuicao).
---

# Psicologia da usabilidade

Baseada em 35 artigos (1952–2016). As fichas estão em `references/fichas.md`, e os ids `[NNN]` remetem a elas. Escala de evidência: A = meta-análise corrigida ou replicação multilab; B = campo grande ou meta-análise sem correção; C = estudo único; D = teoria ou modelo; X = não replicou. Itens marcados *(conhecimento prévio)* vêm de artigos sem resumo no corpus: são consenso da área, mas não foram relidos aqui.

Esta é a área mais sólida das cinco. Leis psicofísicas (Fitts, Hick) replicam há 70 anos. O que falha é a extrapolação delas para contextos onde não valem.

## O que fazer

1. **Alvos grandes e perto de onde a mão ou o cursor já está** (Fitts [086][087], C/D com décadas de replicação). O tempo cresce com a distância e cai com o tamanho do alvo. Bordas e cantos de tela funcionam como alvos "infinitos" no desktop.
   → No toque com o polegar, use alvos de **≥9,2 mm** em toques isolados e **≥7,6 mm** em sequências [113] (C), o que é coerente com os 44 pt e 48 dp das plataformas.
   → A ação primária fica na zona do polegar. Ações destrutivas ficam longe da primária.

2. **Hick vale para escolha entre opções desconhecidas e equiprováveis** [088][089] (C). O tempo de decisão cresce com o logaritmo do número de opções. Em menus familiares a pessoa *procura*, não decide, e Hick deixa de ser o limite.
   → **Veredicto:** não corte opções por causa de Hick. Organize-as: agrupe, ordene por frequência e dê rótulos que se distinguem entre si. Corte só o que ninguém usa.

3. **"7±2" é mito aplicado a menu.** A capacidade real da memória de trabalho é de cerca de **4 blocos** [091] (C/D, revisão muito citada), e um bloco depende do conhecimento prévio. Menu é *reconhecimento* (está na tela), não *memória*. Esse limite só vale para o que o usuário precisa *lembrar* entre telas.
   → Não obrigue a decorar código, número de pedido ou passo anterior. Mostre de novo, copie automaticamente e mantenha o contexto visível. Reconhecer é melhor que lembrar.

4. **Carga cognitiva: tire do caminho o que não é a tarefa** [092] (C). Usuário novo resolvendo problema novo tem pouca memória sobrando.
   → Use exemplos preenchidos, valores sugeridos e uma decisão por tela nos fluxos difíceis. Deixe as opções avançadas recolhidas.

5. **Rótulo é promessa (cheiro de informação).** O usuário escolhe o link que mais *parece* levar ao objetivo e abandona quando o "cheiro" enfraquece [106][107] (D, modelo bem fundamentado).
   → Rótulos com as palavras do usuário, não com jargão interno. Cada clique deve confirmar que a pessoa está chegando perto (título da página igual ao link clicado).
   → *(conhecimento prévio)* Navegação larga e rasa tende a superar a estreita e profunda, desde que os rótulos sejam bons. O artigo buscado veio trocado [108].

6. **Tempo de resposta.**
   - A tolerância na web gira em torno de **2 s** para recuperar informação, e o *feedback estende a tolerância* [100] (C).
   - *(conhecimento prévio)* Os limiares clássicos são 0,1 s (instantâneo), 1 s (fluxo mantido) e 10 s (perda de atenção) [098][099].
   - Barra de progresso ajuda quando há trabalho perceptível [101] (C). O formato da barra muda a duração percebida [102] (C).
   → Abaixo de 1 s: nada, ou só o estado do botão. De 1 a 10 s: esqueleto ou spinner com contexto. Acima de 10 s: progresso real, estimativa e possibilidade de sair e voltar. Combine com a "ilusão de trabalho" da skill psico-cta-conversao [077]: mostre as etapas reais.

7. **Interrupções custam caro, mesmo quando não parecem.** Interrompidas, as pessoas compensam terminando *mais rápido* e sem perder qualidade, mas a um custo de estresse, como diz o título [103] (C). A retomada de tarefas é lenta [104] (C). Tarefas inacabadas deixam "resíduo de atenção" que piora a tarefa seguinte [105] (C).
   → Salve rascunhos automaticamente, faça a retomada voltar ao ponto exato e mantenha o estado visível. Não interrompa fluxos com modais e notificações que não sejam críticos.

8. **Erros: previna os deslizes e torne tudo reversível.** Deslizes (ação errada com a intenção certa) são diferentes de enganos (intenção errada) [115] (D). A manipulação direta, com ação visível e reversível, reduz os dois [109] (D).
   → Use desfazer em vez de "tem certeza?". Confirmação só para o irreversível, e dizendo *o que* se perde. Botões destrutivos devem ficar distantes e diferentes dos outros.

9. **Formulários.** Formulários reescritos com 20 diretrizes empíricas ficaram mais rápidos de preencher, com menos erros e menos esforço visual [111][112] (C).
   → Peça só o necessário, com rótulo visível (não placeholder), formato indicado antes do erro e validação inline, que diz como corrigir. Agrupe os campos por assunto.

10. **Acessibilidade não é extra.** Para 100 usuários cegos, as frustrações principais foram layout confuso e formulários e gráficos sem rótulo, quase todas fáceis de corrigir [114] (C).
    → Use rótulos programáticos, ordem de foco lógica e texto alternativo, e teste com leitor de tela.

11. **Mobile em movimento significa atenção dividida.** Quem anda falando ao celular anda mais devagar, muda mais de direção e nota menos o entorno, inclusive um palhaço de monociclo [120] (C).
    → Tarefas mobile curtas, interrompíveis, com feedback tátil e sonoro e sem exigir leitura contínua.

12. **Fim da experiência.** Em experiências *curtas* e desagradáveis, a lembrança segue o pico e o fim: as pessoas preferiram repetir a versão mais longa que terminava menos mal [116] (C). Em eventos *longos* e reais, várias médias predizem igualmente bem [117] (C).
    → **Veredicto:** cuide do fim de cada sessão curta (confirmação clara, próximo passo, sem surpresa no checkout). Um bom final não compensa um produto ruim no dia a dia.

## Testes de usabilidade: quantos usuários?

- O modelo de Nielsen e Landauer [094] (C) diz que cerca de 5 usuários acham a maior parte dos problemas *se* a probabilidade de detecção for alta e o público for homogêneo.
- *(conhecimento prévio)* Faulkner [095] mostrou grande variação entre amostras de 5.
- **Veredicto:** os dois estão certos em objetivos diferentes.
  - **Descoberta qualitativa iterativa:** de 5 a 8 por perfil de usuário, por rodada, repetindo depois de corrigir.
  - **Métrica comparativa** (taxa de sucesso, tempo, SUS entre versões): 20 ou mais por versão, com intervalo de confiança.
- Avaliação heurística: vários avaliadores independentes, porque um só acha poucos problemas [093] (C).
- Meça desempenho (sucesso, tempo, erros) separado de percepção (SUS) [110][118], porque estética infla a percepção (ver psico-design-pagina).

## Mitos

- "Regra dos 3 cliques": não há base. O que importa é o cheiro de informação [107].
- "Máximo de 7 itens no menu": mau uso de Miller e Cowan [091].
- "Fadiga de decisão / esgotamento do ego" como justificativa: replicação multilab falhou [119] (X). Reduza a fricção por causa da carga cognitiva e do tempo, não por um "tanque de força de vontade".

## Checklist

- [ ] Os alvos de toque têm ≥ 9 mm e a ação primária está ao alcance do polegar?
- [ ] O usuário precisa lembrar algo de uma tela anterior? Se sim, mostre de novo.
- [ ] Os rótulos estão nas palavras do usuário e o destino confirma o clique?
- [ ] Toda espera acima de 1 s tem feedback, e acima de 10 s tem progresso real?
- [ ] Existe desfazer, e a confirmação aparece só no irreversível?
- [ ] O formulário tem rótulo visível, formato antecipado e erro que diz como corrigir?
- [ ] O fluxo funciona com leitor de tela e teclado?
- [ ] O fluxo sobrevive a interrupção (rascunho e retomada)?
