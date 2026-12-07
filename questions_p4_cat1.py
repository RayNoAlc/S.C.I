# -*- coding: utf-8 -*-
"""
35 questões padrão da Categoria 1 (Prova 4): Fluoretação das Águas, Heterocontrole e Métodos Coletivos
"""

QUESTIONS_P4_CAT1 = [{'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': 'Historicamente, qual fenômeno clínico observacional despertou as primeiras pesquisas que levaram à '
          'descoberta do benefício anticárie do flúor?',
  'options': ['A redução imediata de doenças periodontais em trabalhadores de minas de cálcio.',
              'O aparecimento de dentes manchados por fluorose endêmica em Colorado Springs.',
              'A alta incidência de hipoplasia unilateral após traumas em dentes decíduos.',
              'A erosão dentária generalizada observada em crianças consumidoras de sal iodado.'],
  'answer': 1,
  'target': 'historia_mckay_dean',
  'hint': 'Em 1911, o cirurgião-dentista Frederick McKay investigava manchas no esmalte no Colorado, EUA.',
  'explanation': 'Segundo Murray et al. (1991), foi justamente o aparecimento dos efeitos deletérios na aparência do '
                 'esmalte (fluorose, investigada por McKay em 1911 em Colorado Springs) que impulsionou as pesquisas '
                 'que revelaram menor cárie nessas populações.',
  'wrongReasons': ['O ponto de partida foi o manchamento do esmalte dentário, não doenças periodontais.',
                   None,
                   'Hipoplasia focal por trauma/infecção do decíduo refere-se ao Dente de Turner, sem relação com a '
                   'descoberta do flúor.',
                   'Sal iodado não tem relação com a descoberta histórica da ação anticárie do flúor.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': "Nas investigações de 1916 realizadas por McKay e G.V. Black sobre as chamadas 'Manchas de Colorado', qual "
          'fator foi diretamente correlacionado ao manchamento e à menor experiência de cárie?',
  'options': ['A idade avançada e o sexo feminino dos moradores da área urbana.',
              'O nível socioeconômico elevado e a dieta rica em proteínas animais.',
              'Substância presente na água de abastecimento subterrâneo público.',
              'O uso precoce de escovas dentárias com cerdas naturais duras.'],
  'answer': 2,
  'target': 'historia_mckay_dean',
  'hint': 'Eles compararam moradores da área urbana (poços subterrâneos) com moradores da área rural (água de rio).',
  'explanation': 'Em 1916, McKay e Black descartaram idade, sexo, raça, fatores socioeconômicos e nutricionais, '
                 'estabelecendo relação direta com a água de abastecimento subterrâneo da área urbana em contraste com '
                 'a água de rio da zona rural.',
  'wrongReasons': ['McKay e Black não encontraram correlação das manchas com idade ou sexo.',
                   'Fatores socioeconômicos e nutricionais foram explicitamente descartados em 1916.',
                   None,
                   'O fenômeno afetava dentes em calcificação independentemente de hábitos de escovação.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': 'Em 1931, qual evento em Bauxite (Arkansas, EUA) permitiu identificar finalmente o fluoreto como o agente '
          'químico responsável pelas manchas no esmalte?',
  'options': ['A introdução comercial do primeiro dentifrício com fluoreto estanhoso.',
              'A publicação do Estudo das 21 Cidades liderado por Trendley Dean.',
              'A promulgação da primeira lei nacional americana obrigando a fluoretação.',
              'Análise de Petrey (ALCOA) detectando 13,7 ppm de flúor na água de Bauxite.'],
  'answer': 3,
  'target': 'historia_mckay_dean',
  'hint': 'Um químico de uma companhia de alumínio analisou a água da cidade após McKay suspeitar de 3 cidades do '
          'Arkansas.',
  'explanation': 'Em 1931, Petrey, químico da companhia ALCOA, analisou a água de Bauxite e detectou concentração '
                 'altíssima de flúor (13,7 ppm), identificando o fluoreto como o agente causal das manchas durante a '
                 'calcificação.',
  'wrongReasons': ['Dentifrícios fluoretados passaram a ser comercializados apenas décadas depois (anos 1950/60).',
                   'O Estudo das 21 Cidades de Dean et al. ocorreu posteriormente, em 1942.',
                   'Não houve lei federal americana obrigando fluoretação em 1931; a fluoretação artificial iniciou só '
                   'em 1945.',
                   None]},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': "O clássico 'Estudo das 21 Cidades' conduzido por Dean et al. (1942) estabeleceu uma relação fundamental "
          'para a saúde pública. O que esse estudo demonstrou?',
  'options': ['Que próximo de 1,0 ppm F obtém-se máxima redução de cárie com fluorose mínima.',
              'Que concentrações acima de 5,0 ppm F são necessárias para reduzir o CPO-D em 10%.',
              'Que a fluoretação só funciona se aplicada em cidades com clima frio abaixo de 10 ºC.',
              'Que o flúor ingerido na água provoca redução do CPO-D apenas na dentição decídua.'],
  'answer': 0,
  'target': 'historia_mckay_dean',
  'hint': 'Observe o cruzamento das curvas de CPO-D e fluorose em torno de 1,0 ppm F.',
  'explanation': 'O Estudo das 21 Cidades (Dean et al., 1942) mostrou que em torno de 1,0 ppm F na água atinge-se '
                 'substancial redução do CPO-D mantendo a fluorose em níveis muito leves/questionáveis sem relevância '
                 'estética coletiva.',
  'wrongReasons': [None,
                   'Concentrações de 5,0 ppm provocam fluorose moderada a severa, muito acima da dose ótima.',
                   'A inclusão da variável temperatura média anual foi feita só em 1957 por Galagan e Vermillion.',
                   'O estudo avaliou adolescentes na dentição permanente (12-14 anos), demonstrando grande queda do '
                   'CPO-D.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': 'Qual variável ambiental foi incorporada por Galagan e Vermillion (1957) para ajustar a dosagem ideal de '
          'flúor na água de consumo, resultando na faixa de 0,7 a 1,2 ppm para os EUA?',
  'options': ['A altitude média acima do nível do mar.',
              'A temperatura média anual da localidade.',
              'A dureza total em carbonato de cálcio da água.',
              'O índice de radiação ultravioleta regional.'],
  'answer': 1,
  'target': 'galagan_cecol',
  'hint': 'Em lugares mais quentes a população bebe mais água diariamente.',
  'explanation': 'Galagan e Vermillion (1957) acrescentaram a temperatura média anual da localidade na fórmula da dose '
                 'ótima de flúor na água, pois o consumo hídrico varia com o clima.',
  'wrongReasons': ['A fórmula clássica de Galagan e Vermillion baseia-se na temperatura média anual, não na altitude.',
                   None,
                   'A dureza da água não foi o parâmetro do ajuste climático de Galagan e Vermillion.',
                   'A radiação solar não integra o cálculo da concentração ótima de fluoretação das águas.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': "Sobre o conceito de 'concentração ótima' de fluoreto em águas de abastecimento público, qual afirmação é "
          'tecnicamente correta?',
  'options': ['É a concentração que garante zero casos de fluorose dentária na população.',
              'É qualquer concentração abaixo de 0,3 ppm F para impedir qualquer alteração de esmalte.',
              'É a faixa de melhor balanço: máxima redução de cárie e mínimo risco de fluorose.',
              'É a concentração acima de 2,5 ppm F capaz de mineralizar lesões cavitadas.'],
  'answer': 2,
  'target': 'concentracao_otima',
  'hint': "'Sem significado para saúde pública' não é sinônimo de 'nenhuma fluorose ocorre'.",
  'explanation': 'Concentração ótima não significa ausência absoluta de fluorose, mas sim a faixa que resulta no '
                 'melhor equilíbrio benefício/risco: máxima redução de cárie com o mínimo de fluorose (leve/muito '
                 'leve), sem relevância de saúde pública.',
  'wrongReasons': ['Mesmo na concentração ótima ocorrem casos discretos de fluorose muito leve, sem significado de '
                   'saúde pública.',
                   'Abaixo de 0,3 ppm F há perda do benefício anticárie populacional.',
                   None,
                   'Acima de 2,5 ppm F o risco de fluorose moderada/severa torna-se elevado e inaceitável.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': 'Quais foram, respectivamente, os municípios pioneiros e os anos de início da fluoretação artificial das '
          'águas nos Estados Unidos, Canadá e Brasil?',
  'options': ['Bauxite (1931), Ottawa (1946) e Maringá (1953).',
              'Colorado Springs (1911), Toronto (1945) e Piracicaba (1970).',
              'Newburgh (1945), Montreal (1950) e Curitiba (1958).',
              'Grand Rapids (1945), Brantford (1946) e Baixo Guandu (1953).'],
  'answer': 3,
  'target': 'fluoretacao_artificial',
  'hint': 'No Brasil, a primeira cidade fluoretada fica no Espírito Santo, em 1953.',
  'explanation': 'A fluoretação artificial das águas iniciou-se em 1945 em Grand Rapids (Michigan, EUA), em 1946 em '
                 'Brantford (Ontário, Canadá) e em 1953 em Baixo Guandu (Espírito Santo, Brasil).',
  'wrongReasons': ['Bauxite (1931) foi onde se detectou 13,7 ppm de flúor natural, não fluoretação artificial.',
                   'Colorado Springs tinha fluoretação natural observada em 1911; Piracicaba iniciou em 1970.',
                   'Baixo Guandu (ES) em 1953 foi a primeira cidade brasileira, não Curitiba.',
                   None]},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Considerando as diferenças climáticas brasileiras, qual faixa geral de teor de flúor na água (em ppm ou mg '
          'F/L) recomendada pelo consenso CECOL/USP abrange todo o país?',
  'options': ['De 0,45 a 0,94 ppm.', 'De 0,10 a 0,40 ppm.', 'De 0,70 a 1,50 ppm.', 'De 1,20 a 2,00 ppm.'],
  'answer': 0,
  'target': 'galagan_cecol',
  'hint': 'O menor teor recomendado em regiões muito quentes é 0,45 ppm e o teto em regiões mais amenas é 0,94 ppm.',
  'explanation': 'Segundo o documento de consenso do CECOL/USP (2011) para o Brasil, o menor teor ótimo nas águas '
                 'situa-se em 0,45 ppm (regiões >32,5 ºC) e o maior em 0,94 ppm (regiões <26,3 ºC).',
  'wrongReasons': [None,
                   'Valores entre 0,10 e 0,40 ppm ficam abaixo do necessário para benefício anticárie máximo.',
                   '0,7 a 1,2 ppm foi a faixa estabelecida originalmente para os Estados Unidos.',
                   '1,20 a 2,00 ppm ultrapassaria o limite seguro no clima brasileiro, elevando o risco de fluorose.']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Pelo critério do CECOL/USP, em uma localidade brasileira cuja média das temperaturas máximas anuais '
          'situa-se entre 26,3 ºC e 32,5 ºC, qual é a faixa de melhor benefício-risco de flúor na água?',
  'options': ['0,25 a 0,44 mg/L.', '0,55 a 0,84 mg/L.', '0,45 a 0,74 mg/L.', '0,65 a 0,94 mg/L.'],
  'answer': 1,
  'target': 'galagan_cecol',
  'hint': 'É a faixa intermediária da tabela CECOL (abaixo de 26,3 ºC é 0,65–0,94; acima de 32,5 ºC é 0,45–0,74).',
  'explanation': 'Para médias térmicas máximas entre 26,3 ºC e 32,5 ºC, o consenso CECOL/USP define como faixa de '
                 'máximo benefício anticárie e baixo risco de fluorose os valores de 0,55 a 0,84 mg/L (ppm F).',
  'wrongReasons': ['0,25 a 0,44 mg/L corresponde a subdosagem em qualquer faixa térmica do país.',
                   None,
                   '0,45 a 0,74 mg/L aplica-se a localidades mais quentes, com média máxima acima de 32,5 ºC.',
                   '0,65 a 0,94 mg/L aplica-se a localidades mais amenas, com média máxima abaixo de 26,3 ºC.']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'No ranking mundial de fluoretação das águas de abastecimento público, qual posição o Brasil ocupa e qual '
          'sua cobertura aproximada segundo Frazão (2022)?',
  'options': ['Primeiro maior sistema do mundo, cobrindo 95% da população sem obrigatoriedade legal.',
              'Quarto maior sistema do mundo, restrito apenas às capitais do Sul e Sudeste.',
              'Segundo maior sistema do mundo, beneficiando cerca de 76% da população por lei nacional.',
              'Décimo sistema mundial, cobrindo cerca de 35% da população por adesão voluntária.'],
  'answer': 2,
  'target': 'fluoretacao_artificial',
  'hint': 'Os EUA têm o maior sistema em números absolutos (~209 milhões), e o Brasil vem logo em seguida (>150 '
          'milhões).',
  'explanation': 'O Brasil dispõe do segundo maior sistema de fluoretação das águas de abastecimento do mundo (atrás '
                 'apenas dos EUA em número absoluto), beneficiando cerca de 76% da população (>150 milhões) com '
                 'obrigatoriedade por lei nacional.',
  'wrongReasons': ['Os EUA ocupam o primeiro lugar em número absoluto (~209 milhões), e no Brasil a fluoretação é '
                   'obrigatória por lei.',
                   'O alcance é nacional (~76% da população), muito além das capitais do Sul e Sudeste.',
                   None,
                   'A cobertura brasileira é de aproximadamente 76% e obrigatória por lei federal.']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Se um indivíduo que não costuma beber água diretamente da torneira consome diariamente arroz e feijão '
          'preparados com água fluoretada, qual afirmação descreve o efeito observado por Lima et al. (2019)?',
  'options': ['Não há qualquer absorção ou efeito tópico porque o calor da cocção evapora o flúor.',
              'A cocção concentra o flúor acima de 100 ppm, formando grandes reservatórios de CaF₂.',
              'O flúor dos alimentos cozidos age exclusivamente via incorporação sistêmica pré-eruptiva.',
              'Há aumento da concentração de flúor na saliva e no fluido do biofilme durante a refeição.'],
  'answer': 3,
  'target': 'agua_alimentos_cozidos',
  'hint': 'O efeito anticárie da água não depende apenas de bebê-la diretamente do filtro ou torneira.',
  'explanation': 'Lima et al. (2019) demonstraram que durante o consumo de refeições à base de arroz e feijão cozidos '
                 'com água fluoretada ocorre aumento da concentração de fluoreto tanto na saliva quanto no fluido do '
                 'biofilme.',
  'wrongReasons': ['O íon flúor não evapora na cocção normal; ele permanece nos alimentos preparados com a água.',
                   'Os teores nos alimentos cozidos ficam na faixa de ação iônica tópica, não atingindo 100 ppm F.',
                   'O mecanismo continua sendo tópico/local no meio bucal durante a ingestão dos alimentos.',
                   None]},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Quando indivíduos residentes em cidades com água fluoretada mudam-se para regiões sem fluoretação (ou '
          'quando o serviço é interrompido), o que acontece com seu padrão de cárie ao longo do tempo?',
  'options': ['Passam a apresentar padrão de cárie semelhante ao de moradores sem água fluoretada.',
              'Mantêm proteção vitalícia devido à fluorapatita incorporada na infância.',
              'Desenvolvem resistência cruzada que dobra a proteção dos dentifrícios comuns.',
              'Sofrem fluorose tardia por rebote de liberação do mineral armazenado na dentina.'],
  'answer': 0,
  'target': 'agua_alimentos_cozidos',
  'hint': 'O efeito do flúor dura apenas enquanto houver disponibilidade constante na cavidade bucal.',
  'explanation': 'Como o efeito do flúor é local e depende da manutenção constante nos fluidos bucais, indivíduos que '
                 'deixam regiões fluoretadas passam a apresentar padrão de cárie semelhante ao de regiões não '
                 'fluoretadas.',
  'wrongReasons': [None,
                   'O efeito anticárie do flúor não é permanente nem sistêmico vitalício.',
                   'A interrupção reduz a disponibilidade constante de flúor, aumentando o risco de cárie.',
                   'Fluorose ocorre apenas durante a formação/calcificação pré-eruptiva do esmalte, nunca após '
                   'interrupção.']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'O experimento de 1955 que comparou crianças usando pastilhas fluoretadas dissolvidas na boca contra pílulas '
          'fluoretadas engolidas diretamente demonstrou que:',
  'options': ['As pílulas engolidas foram superiores por elevarem o flúor plasmático antes da erupção.',
              'As crianças que dissolveram pastilhas na boca tiveram menor número de lesões de cárie.',
              'Não houve diferença entre os dois grupos após acompanhamento longitudinal.',
              'Apenas o grupo das pílulas atingiu proteção nas superfícies oclusais posteriores.'],
  'answer': 1,
  'target': 'agua_alimentos_cozidos',
  'hint': 'Esse estudo histórico foi uma das primeiras evidências da superioridade do contato local/tópico.',
  'explanation': 'O estudo de 1955 comparando pastilhas (dissolvidas na cavidade bucal) e pílulas (ingeridas) mostrou '
                 'que as crianças que usaram pastilhas desenvolveram menor número de lesões de cárie, reforçando o '
                 'efeito tópico.',
  'wrongReasons': ['As pílulas engolidas sem contato bucal prolongado tiveram desempenho inferior ao das pastilhas.',
                   None,
                   'Houve diferença clara favorável ao contato local na cavidade bucal.',
                   'O maior efeito preventivo observou-se no grupo de dissolução bucal (pastilhas).']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Antes da ampla difusão dos dentifrícios fluoretados, quais eram os benefícios médios atribuídos à '
          'fluoretação das águas de abastecimento público?',
  'options': ['Redução de 10% na cárie e aumento de 20% na perda de primeiros molares.',
              'Eliminação de 100% das cáries oclusais sem interferir em lesões proximais.',
              'Redução de 50% a 60% na cárie e 80% menos extrações de primeiros molares.',
              'Redução de apenas 18% na cárie permanente sem impacto na dentição decídua.'],
  'answer': 2,
  'target': 'efetividade_equidade',
  'hint': 'Também havia 6x mais crianças livres de cárie e redução de ~95% nas proximais ântero-superiores.',
  'explanation': 'Antes da exposição a outras fontes de flúor, a água fluoretada reduzia de 50% a 60% a prevalência de '
                 'cárie, diminuía em 80% as extrações de 1º molares, multiplicava por 6 as crianças livres de cárie e '
                 'reduzia ~95% das cáries proximais ântero-superiores.',
  'wrongReasons': ['A redução era muito superior a 10%, e as extrações de 1º molares caíram em 80%.',
                   'A maior redução proporcional ocorria justamente em superfícies lisas/proximais (~95% '
                   'ântero-superiores).',
                   None,
                   '18% refere-se ao diferencial pós-dentifrícios observado nos EUA por Brunelle (1990).']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Mesmo em um cenário em que a população brasileira já utiliza dentifrícios fluoretados, qual foi a redução '
          'de CPO-D encontrada em municípios com água fluoretada (Cruz & Narvai 2018; SB Brasil 2003)?',
  'options': ['Zero por cento, pois o dentifrício anulou completamente o efeito da água.',
              'Cerca de 5%, restrita apenas a comunidades rurais isoladas.',
              'Exatamente 85% de redução uniforme em todos os estratos de renda.',
              'Entre 32,3% e 33,3% de redução no índice CPO-D em relação a não expostos.'],
  'answer': 3,
  'target': 'efetividade_equidade',
  'hint': 'Em Cruz & Narvai (2018), o CPO-D caiu de 2,60 (não expostos) para 1,80 (expostos).',
  'explanation': 'Estudos brasileiros contemporâneos (Cruz & Narvai 2018: 32,31%; SB Brasil 2003: 33,3%) comprovam que '
                 'a fluoretação da água segue reduzindo o CPO-D em cerca de um terço mesmo na era dos dentifrícios '
                 'fluoretados.',
  'wrongReasons': ['A água fluoretada mantém forte efetividade adicional no Brasil, especialmente por desigualdades '
                   'sociais.',
                   'A redução observada nos estudos brasileiros foi muito expressiva (~32% a 33%).',
                   'A redução de ~32-33% é maior justamente onde há maior desigualdade social, não 85% uniforme.',
                   None]},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Em países marcados por elevada desigualdade social, como o Brasil, por que a fluoretação da água mantém '
          'grande relevância estratégica mesmo existindo cremes dentais com flúor?',
  'options': ['Porque seu impacto preventivo é proporcionalmente maior em populações vulneráveis.',
              'Porque o dentifrício brasileiro não possui regulamentação de flúor solúvel pela ANVISA.',
              'Porque a água fluoretada substitui integralmente a escovação em escolas públicas.',
              'Porque apenas famílias de alta renda têm acesso à rede pública de água tratada.'],
  'answer': 0,
  'target': 'efetividade_equidade',
  'hint': 'Relaciona-se ao princípio da equidade: trabalho e renda influenciam o acesso regular a escova e pasta.',
  'explanation': 'Em contextos desiguais, nem todos têm acesso contínuo a dentifrício e escova. A água fluoretada '
                 'promove equidade ao beneficiar proporcionalmente mais quem mais precisa, reduzindo iniquidades em '
                 'cárie.',
  'wrongReasons': [None,
                   'Os dentifrícios são regulamentados pela ANVISA (Resolução 79/2000, máx 1.500 ppm F).',
                   'A água fluoretada atua como base coletiva complementar, jamais substituindo a escovação.',
                   'Redes públicas urbanas atendem amplamente periferias e bairros populares.']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'De acordo com os dados do Projeto SB Brasil 2003 sobre médias de CPO-D aos 12 anos segundo o porte '
          'populacional dos municípios, observa-se que:',
  'options': ['Municípios com menos de 5 mil habitantes apresentaram o menor CPO-D (1,97).',
              'Municípios maiores (100 mil hab ou mais) apresentaram média de CPO-D menor (1,97 vs 3,43).',
              'Não houve diferença entre municípios pequenos e grandes (todos ficaram em 2,78).',
              'Municípios de 50 a 100 mil habitantes apresentaram CPO-D duas vezes maior que a média nacional.'],
  'answer': 1,
  'target': 'efetividade_equidade',
  'hint': 'Cidades maiores tinham maior cobertura de água fluoretada e programas coletivos.',
  'explanation': 'No SB Brasil 2003, municípios maiores (100 mil+ hab) tiveram CPO-D de 1,97, enquanto municípios '
                 'menores (<5 mil hab) registraram 3,43 (média Brasil = 2,78), evidenciando menor cobertura de '
                 'fluoretação em cidades pequenas.',
  'wrongReasons': ['Municípios com menos de 5 mil habitantes registraram o maior CPO-D (3,43), não o menor.',
                   None,
                   '2,78 foi a média geral do Brasil, com clara disparidade entre pequeno e grande porte.',
                   'Municípios de 50 a 100 mil hab tiveram CPO-D de 2,87, muito próximo da média nacional (2,78).']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Sobre a análise econômica da Fluoretação Artificial das Águas de Abastecimento Público (FAAP), qual '
          'afirmação reflete os dados apresentados nos slides?',
  'options': ['O custo per capita anual é maior em metrópoles acima de 500 mil habitantes do que em vilas.',
              'O custo evitado em tratamentos odontológicos é inferior ao investimento anual per capita.',
              'Em cidades grandes (520 mil hab), custa US$ 0,14/hab/ano e evita US$ 174,40/criança.',
              'A medida só se torna custo-efetiva após 30 anos contínuos de operação em cidades médias.'],
  'answer': 2,
  'target': 'efetividade_equidade',
  'hint': 'Quanto maior a população atendida, menor o custo anual por habitante (economia de escala).',
  'explanation': 'O custo anual per capita da FAAP cai com o porte populacional: de US$ 7,35 (<2.000 hab) para US$ '
                 '0,14 (520.000 hab), gerando economia estimada de US$ 174,40 em tratamentos evitados por criança de 3 '
                 'a 12 anos.',
  'wrongReasons': ['O custo per capita é inverso ao porte: muito menor em metrópoles (US$ 0,14) do que em cidades '
                   'pequenas (US$ 7,35).',
                   'O custo evitado (US$ 174,40 por criança) supera largamente o investimento anual de centavos a '
                   'poucos dólares.',
                   None,
                   'A análise econômica considerou um período de acompanhamento de 5 anos.']},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': "Como Paulo Capel Narvai (1982; 2000) diferencia conceitualmente o 'controle operacional' do "
          "'heterocontrole' na fluoretação das águas?",
  'options': ['Controle operacional mede o CPO-D anual; heterocontrole mede apenas a turbidez na ETA.',
              'Controle operacional cabe ao Ministério Público; heterocontrole cabe exclusivamente à companhia de '
              'água.',
              'Controle operacional coleta amostras em UBSs; heterocontrole coleta apenas dentro dos poços artesianos.',
              'Operacional é da saneamento na ETA; heterocontrole é independente na ponta da rede.'],
  'answer': 3,
  'target': 'heterocontrole_vigilancia',
  'hint': "O prefixo 'hetero' indica outro ator — distinto da empresa responsável pela fluoretação.",
  'explanation': 'O controle operacional é executado pela própria empresa de saneamento dentro da ETA para ajustar a '
                 'dosagem. O heterocontrole é a vigilância feita por instituição independente (saúde '
                 'pública/universidade) em torneiras na ponta da rede.',
  'wrongReasons': ['Ambos monitoram o processo e teores de flúor na água, diferenciando-se por quem executa e onde '
                   'coleta.',
                   'Inverte completamente os papéis: a companhia faz controle operacional e o setor saúde/sociedade '
                   'faz vigilância.',
                   'A coleta na ponta da rede (torneiras de UBSs) é característica do heterocontrole, não do controle '
                   'operacional na ETA.',
                   None]},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': "Por que o heterocontrole da fluoretação das águas exige coleta de amostras na 'ponta da rede' (como "
          'Unidades Básicas de Saúde próximas e distantes das ETAs)?',
  'options': ['Para verificar os teores reais que chegam ao consumidor, evitando subdosagem e superdosagem.',
              'Porque o flúor só é adicionado à água quando ela entra nos reservatórios das UBSs.',
              'Para substituir a necessidade de calibração dos aparelhos dosadores da companhia de saneamento.',
              'Porque amostras coletadas dentro da ETA não permitem leitura em laboratório bioquímico.'],
  'answer': 0,
  'target': 'heterocontrole_vigilancia',
  'hint': 'Entre a estação de tratamento e a torneira da população podem ocorrer oscilações e misturas de setores.',
  'explanation': 'Coletar na ponta da rede em pontos próximos e distantes das ETAs garante que o consumidor receba '
                 'água na faixa ótima, evitando tanto subdosagem (perda do benefício anticárie) quanto superdosagem '
                 '(risco de fluorose).',
  'wrongReasons': [None,
                   'O flúor é adicionado na Estação de Tratamento de Água (ETA), não nas UBSs.',
                   'O heterocontrole complementa e audita o controle operacional, não substitui a operação na ETA.',
                   'Amostras da ETA também são analisáveis, mas não refletem perdas ou variações ao longo da rede de '
                   'distribuição.']},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': 'No Estado do Paraná, qual rede estadual formada por 12 laboratórios atua por meio do LACEN-PR no '
          'monitoramento da qualidade da água, incluindo o teor de flúor?',
  'options': ['Rede Vigifluor-Sul.', 'Rede Vigiagua.', 'Rede Sisagua-Oral.', 'Rede Pro-Água.'],
  'answer': 1,
  'target': 'heterocontrole_vigilancia',
  'hint': 'É o sistema nacional/estadual de vigilância da qualidade da água para consumo humano.',
  'explanation': 'O LACEN-PR atua no controle e vigilância da qualidade da água no estado através da Rede Vigiagua, '
                 'composta por 12 laboratórios que realizam análises microbiológicas e físico-químicas, incluindo o '
                 'flúor.',
  'wrongReasons': ['Vigifluor é o projeto de pesquisa multicêntrico liderado pela FSP/USP, não a rede estadual de '
                   'laboratórios do LACEN-PR.',
                   None,
                   'Essa denominação não corresponde à rede de 12 laboratórios vinculada ao LACEN-PR.',
                   'Essa denominação não corresponde ao programa oficial citado nos slides.']},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': 'Em estudos paranaenses de heterocontrole citados nos slides, qual município apresentou o melhor resultado '
          'histórico em 2010 (86% das amostras na faixa de melhor benefício-risco) e qual teve 2/3 das amostras fora '
          'do padrão?',
  'options': ['Melhor: Ponta Grossa (86%); Fora do padrão: Maringá (2/3).',
              'Melhor: Cascavel (86%); Fora do padrão: Curitiba (2/3).',
              'Melhor: Maringá (86%); Fora do padrão: Ponta Grossa (2/3).',
              'Melhor: Londrina (86%); Fora do padrão: Maringá (2/3).'],
  'answer': 2,
  'target': 'heterocontrole_vigilancia',
  'hint': 'Em Ponta Grossa predominaram amostras com superdosagem (13,4% acima de 1,1 ppm).',
  'explanation': 'Segundo Bergamo et al. (2015), Maringá atingiu 86% de adequação em 2010 (melhor resultado do PR). Já '
                 'em Ponta Grossa (2007), dois terços das amostras estavam fora do padrão ideal de 0,55–0,84 ppm, com '
                 'predomínio de superdosagem.',
  'wrongReasons': ['Os dois municípios estão invertidos nessa alternativa.',
                   'Cascavel apresentou entre 63,9% e 80,6% de adequação nos acompanhamentos da UNIOESTE, não 86% em '
                   '2010.',
                   None,
                   'Londrina não foi o município citado com 86% nesse comparativo.']},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': 'No heterocontrole contínuo realizado pela UNIOESTE em Cascavel/PR (6 UBSs abrangendo as 3 ETAs), qual '
          'metodologia analítica foi empregada nas amostras coletadas?',
  'options': ['Análise única por fita colorimétrica diretamente na torneira.',
              'Dosagem exclusiva de cálcio total sem medição direta do íon fluoreto.',
              'Estimativa indireta baseada apenas no consumo anual de ácido fluossilícico da ETA.',
              'Análise em duplicata no laboratório de bioquímica utilizando a média dos valores.'],
  'answer': 3,
  'target': 'heterocontrole_vigilancia',
  'hint': 'Cada amostra passa por duas leituras laboratoriais para maior confiabilidade analítica.',
  'explanation': 'As amostras coletadas mensalmente nas seis UBSs de Cascavel foram analisadas em duplicata no '
                 'laboratório de bioquímica do Curso de Odontologia da UNIOESTE, utilizando-se a média dos valores.',
  'wrongReasons': ['Não foi feita apenas fita colorimétrica na torneira, e sim análise laboratorial em duplicata.',
                   'A análise avaliou diretamente o teor de flúor (em ppm ou mg/L) nas amostras.',
                   'O heterocontrole mede diretamente a água na ponta da rede, não por estimativa contábil da ETA.',
                   None]},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': 'Se um cidadão ou profissional de saúde solicita informações sobre a fluoretação da água à Secretaria de '
          'Saúde e à empresa de saneamento e não obtém resposta, quais órgãos podem ser acionados?',
  'options': ['O Conselho Municipal de Saúde e o Ministério Público.',
              'Apenas o Conselho Federal de Odontologia (CFO) e a Receita Federal.',
              'Exclusivamente a Polícia Civil para abertura de inquérito sanitário.',
              'A Organização Mundial da Saúde (OMS) em Genebra para intervenção direta.'],
  'answer': 0,
  'target': 'heterocontrole_vigilancia',
  'hint': 'Envolve o órgão de controle social local do SUS e o fiscal da lei.',
  'explanation': 'Conforme orientação final dos slides de método sistêmico, se a informação sobre fluoretação não for '
                 'fornecida pela Secretaria de Saúde ou pela empresa de saneamento, o Conselho Municipal de Saúde e o '
                 'Ministério Público podem ser acionados.',
  'wrongReasons': [None,
                   'O CFO fiscaliza o exercício profissional odontológico, não a companhia de saneamento.',
                   'Os canais institucionais apropriados são o controle social (CMS) e o Ministério Público.',
                   'A OMS emite diretrizes técnicas internacionais, sem jurisdição administrativa municipal no '
                   'Brasil.']},
 {'cat': 1,
  'sub': 'fluorose_endemica_sal',
  'pool': 'all',
  'text': 'Nos episódios brasileiros de fluorose dentária endêmica (como em Pereira Barreto/SP, Icém/SP, Urussanga/SC '
          'e distritos de MG e CE), qual é a origem comum do excesso de flúor?',
  'options': ['Erro sistemático na adição industrial de fluoreto ao sal de cozinha nacional.',
              'Captação de poços profundos (água subterrânea) com excesso natural de flúor.',
              'Uso indiscriminado de verniz fluoretado semanal em creches municipais.',
              'Contaminação aérea por fábricas de dentifrícios próximas às zonas rurais.'],
  'answer': 1,
  'target': 'fluorose_endemica_br',
  'hint': 'Em Pereira Barreto, três poços apresentavam teores variando entre 2,5 e 17,5 ppm F.',
  'explanation': 'Os registros brasileiros de fluorose endêmica (como Pereira Barreto 2,5–17,5 ppm, Urussanga 1,2–5,6 '
                 'mg/L, Nova Venécia até 7,1 ppm e distritos de MG/CE) decorrem de captação de água subterrânea em '
                 'poços com alto teor natural de fluoretos.',
  'wrongReasons': ['O Brasil não adota fluoretação universal do sal de cozinha.',
                   None,
                   'Verniz fluoretado é de baixa frequência e não explica fluorose endêmica regional.',
                   'A causa documentada nos municípios citados é geológica, na água captada de poços.']},
 {'cat': 1,
  'sub': 'fluorose_endemica_sal',
  'pool': 'all',
  'text': 'Sobre os dados de prevalência da fluorose dentária aos 12 anos no Brasil comparando o SB Brasil 2003 e o SB '
          'Brasil 2010, qual tendência foi observada?',
  'options': ['Queda da fluorose de 16,7% para 8,5%, com predomínio na Região Norte.',
              'Estabilidade em 50% de casos graves em todas as cinco macrorregiões.',
              'Aumento de 8,5% para 16,7% (predomínio Muito Leve/Leve), maior no Sudeste (~19%).',
              'Desaparecimento completo da forma muito leve e explosão da forma grave (10%).'],
  'answer': 2,
  'target': 'fluorose_endemica_br',
  'hint': 'No SB Brasil 2010, 83,3% não tinham fluorose e a forma grave foi 0,0%.',
  'explanation': 'Entre 2003 e 2010, a prevalência aos 12 anos passou de 8,5% para 16,7%, concentrada nas formas muito '
                 'leve (10,8%) e leve (4,3%), com 0,0% de forma grave em 2010; os maiores índices ocorreram no Sudeste '
                 '(~19%) e menores no Norte (~10,4%).',
  'wrongReasons': ['Houve aumento numérico de 8,5% (2003) para 16,7% (2010), e o maior índice foi no Sudeste (~19%).',
                   'A forma grave foi 0,1% em 2003 e 0,0% em 2010.',
                   None,
                   'A maioria absoluta dos casos com fluorose foi muito leve (10,8%) e leve (4,3%), sem casos graves '
                   'em 2010.']},
 {'cat': 1,
  'sub': 'fluorose_endemica_sal',
  'pool': 'all',
  'text': 'Qual país foi o pioneiro na adoção da fluoretação do sal de cozinha como método coletivo de prevenção da '
          'cárie dentária?',
  'options': ['Estados Unidos.', 'Brasil.', 'Colômbia.', 'Suíça.'],
  'answer': 3,
  'target': 'fluoretacao_sal',
  'hint': 'País europeu que também inspirou França e Alemanha no uso do sal fluoretado.',
  'explanation': 'A Suíça foi a pioneira mundial na adoção da fluoretação do sal como veículo coletivo de prevenção da '
                 'cárie, seguida por outros países como França, Alemanha, México e Colômbia.',
  'wrongReasons': ['Os EUA foram pioneiros na fluoretação das águas de abastecimento (1945), não do sal.',
                   'O Brasil adota a fluoretação das águas (desde 1953) e não fluoreta o sal de cozinha.',
                   'A Colômbia realizou importante estudo comparativo (1965–1972), mas a pioneira foi a Suíça.',
                   None]},
 {'cat': 1,
  'sub': 'fluorose_endemica_sal',
  'pool': 'all',
  'text': 'Na clássica investigação colombiana de 7 anos (1965–1972) comparando 4 cidades (San Pedro, Montebello, '
          'Armênia e Don Matías), qual foi a conclusão principal sobre a fluoretação do sal?',
  'options': ['O sal com NaF ou CaF₂ reduziu o CPO-D em quase 50%, próximo aos 60% da água fluoretada.',
              'O sal com fluoreto aumentou a cárie em 4% quando comparado à cidade-controle.',
              'Apenas o fluoreto de cálcio no sal teve efeito, enquanto o NaF falhou completamente.',
              'A cidade-controle Don Matías apresentou redução de 60% equivalente à de San Pedro.'],
  'answer': 0,
  'target': 'fluoretacao_sal',
  'hint': 'San Pedro (água) reduziu 60%, Montebello (sal NaF) 49,68%, Armênia (sal CaF₂) 48,37% e Don Matías '
          '(controle) 4%.',
  'explanation': 'Após 7 anos (Gilespie & Roviralta, 1985), o CPO-D caiu 60% em San Pedro (água), 49,68% em Montebello '
                 '(sal com NaF), 48,37% em Armênia (sal com CaF₂) e apenas 4% em Don Matías (controle), validando o '
                 'sal como alternativa coletiva.',
  'wrongReasons': [None,
                   'Don Matías (controle) teve redução de apenas 4%, enquanto as cidades com sal tiveram queda de '
                   '~48–50%.',
                   'Tanto o sal com NaF (49,68%) quanto o sal com CaF₂ (48,37%) alcançaram reduções muito próximas.',
                   'Don Matías era a cidade-controle sem fluoretação e teve apenas 4% de redução.']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Por que, segundo o consenso apresentado nos slides (2023), não fluoretar a água ou interromper sua '
          'continuidade nas condições brasileiras atuais é considerado inaceitável?',
  'options': ['Porque torna impossível fabricar dentifrícios com carbonato de cálcio no país.',
              'É medida juridicamente ilegal, cientificamente insustentável e socialmente injusta.',
              'Porque provoca aumento imediato de fluorose severa na dentição decídua.',
              'Porque impede que os laboratórios Vigiagua analisem bactérias coliformes na rede.'],
  'answer': 1,
  'target': 'efetividade_equidade',
  'hint': 'Há lei federal obrigatória, sólida comprovação científica e impacto direto sobre a desigualdade social.',
  'explanation': 'Nas condições brasileiras atuais, deixar de fluoretar ou interromper a fluoretação da água é '
                 'considerado juridicamente ilegal (há obrigatoriedade legal), cientificamente insustentável '
                 '(efetividade comprovada) e socialmente injusto (agrava iniquidades).',
  'wrongReasons': ['A fabricação de dentifrícios independe da fluoretação da água de abastecimento.',
                   None,
                   'Interromper a fluoretação aumenta o risco de cárie, não de fluorose.',
                   'Análises microbiológicas da rede não dependem da presença de flúor na água.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': 'Nas classificações dos meios de uso de fluoretos (Maltz 1995; Pereira 2009; Cury 2010), quais são os dois '
          'meios básicos considerados de abrangência coletiva?',
  'options': ['Aplicação de verniz em consultório e uso diário de fio dental fluoretado.',
              'Uso de pastilhas sistêmicas prescritas em receita e gel em moldeira individual.',
              'Fluoretação artificial das águas de consumo e fluoretação do sal.',
              'Selantes resinosos ionoméricos e dentifrício de alta concentração (5.000 ppm).'],
  'answer': 2,
  'target': 'fluoretacao_sal',
  'hint': 'São veículos populacionais que atingem toda a comunidade simultaneamente sem depender de prescrição '
          'clínica.',
  'explanation': 'Conforme os slides introdutórios de uso coletivo, o uso de flúor de forma coletiva sistêmica é '
                 'obtido basicamente por meio da fluoretação artificial das águas de abastecimento e da fluoretação do '
                 'sal.',
  'wrongReasons': ['Verniz e fio dental têm caráter profissional/individual ou de programas escolares focados, não '
                   'coletivo universal.',
                   'Formas sistêmicas medicamentosas como pílulas/gotas são contraindicadas hoje e têm uso individual.',
                   None,
                   'Dentifrício de 5.000 ppm e selantes são intervenções clínicas individuais.']},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': 'Em um município com 12 meses de heterocontrole na região metropolitana de Curitiba (Ditterich et al., '
          '2022), observou-se grande oscilação de flúor (<0,001 a 1,480 mg/L), com 35,56% abaixo do ideal e 13,34% '
          'acima. Qual o risco sanitário dessa dupla falha?',
  'options': ['As amostras abaixo do ideal geram fluorose grave e as acima causam perda total de CaF₂.',
              'Abaixo do ideal afeta apenas adultos acima de 60 anos e acima afeta apenas molares decíduos.',
              'A oscilação é irrelevante pois a média anual de 0,71 mg/L garante proteção uniforme.',
              'Amostras abaixo do ideal perdem benefício anticárie e amostras acima aumentam risco de fluorose.'],
  'answer': 3,
  'target': 'heterocontrole_vigilancia',
  'hint': 'A média anual pode mascarar períodos prolongados tanto de subdosagem quanto de superdosagem.',
  'explanation': 'A vigilância busca estabilidade na faixa ótima: a subdosagem prolongada (35,56%) leva à perda do '
                 'benefício preventivo anticárie, enquanto a superdosagem (13,34%) eleva o risco de intoxicação '
                 'crônica (fluorose dentária).',
  'wrongReasons': ['É o inverso: subdosagem perde proteção contra cárie e superdosagem gera risco de fluorose.',
                   'A falta de flúor contínuo afeta todas as idades, e o excesso crônico afeta dentes em formação na '
                   'infância.',
                   'Uma média aparentemente normal (0,71 mg/L) pode esconder oscilações perigosas entre falta e '
                   'excesso.',
                   None]},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Sobre a comparação do impacto da fluoretação da água nos países europeus e no Brasil frente ao declínio da '
          'cárie, qual explicação é destacada nos slides para a queda semelhante observada em países que não fluoretam '
          'a água?',
  'options': ['Acesso maciço a dentifrícios fluoretados e mudanças de higiene e açúcar.',
              'A proibição legal completa de sacarose na merenda escolar desde 1960.',
              'A substituição genética das populações por cepas incapazes de abrigar S. mutans.',
              'A presença natural de mais de 5,0 ppm de flúor em todas as nascentes europeias.'],
  'answer': 0,
  'target': 'efetividade_equidade',
  'hint': 'Países de alta renda sem água fluoretada compensaram amplamente com acesso universal a creme dental '
          'fluoretado.',
  'explanation': 'Países de alta renda que não fluoretam a água tiveram queda semelhante da cárie principalmente pela '
                 'universalização dos dentifrícios fluoretados, melhora na higiene oral e mudanças no consumo de '
                 'açúcar.',
  'wrongReasons': [None,
                   'Não houve proibição legal absoluta da sacarose em escolas explicando o fenômeno.',
                   'Não existe substituição genética humana tornando populações imunes a S. mutans.',
                   '5,0 ppm de flúor natural provocaria fluorose endêmica severa, não sendo padrão das águas '
                   'europeias.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'all',
  'text': 'Qual erro conceitual histórico predominou logo após a descoberta da relação entre água fluoretada e menor '
          'cárie, antes da consolidação do paradigma do efeito tópico?',
  'options': ['Acreditava-se que o flúor só funcionava se aplicado por via tópica após os 18 anos.',
              'Pensava-se ser necessária ingestão infantil para incorporar fluorapatita ao dente.',
              'Acreditava-se que o flúor eliminava a película adquirida impedindo a aderência de mucina.',
              'Acreditava-se que apenas o cálcio da água, e não o flúor, reduzia a solubilidade da dentina.'],
  'answer': 1,
  'target': 'agua_alimentos_cozidos',
  'hint': 'Pensava-se que a proteção vinha da fluorapatita formada dentro do cristal antes do dente erupcionar.',
  'explanation': 'Inicialmente acreditou-se que o efeito protetor exigia ingestão nos primeiros anos de vida para '
                 'incorporar fluorapatita ao dente em formação. Hoje sabe-se que o mecanismo é local/tópico contínuo '
                 'após a erupção.',
  'wrongReasons': ['O equívoco inicial era justamente atribuir tudo ao efeito sistêmico pré-eruptivo na infância.',
                   None,
                   'Nunca se atribuiu o efeito anticárie do flúor à remoção da película adquirida.',
                   'Desde 1931 (Bauxite) já se sabia que o agente responsável era o fluoreto.']},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'all',
  'text': 'Nos estudos de Cascavel/PR (2022–2026) utilizando o critério do CECOL, 63,89% a 80,6% das amostras '
          'estiveram adequadas na faixa de 0,55 a 0,84 mg/L (ou 0,65–0,94 mg/L em outra referência). Por que a escolha '
          'dos 6 pontos em UBSs foi estratégica?',
  'options': ['Porque o laboratório da UNIOESTE só aceita amostras colhidas dentro de consultórios odontológicos.',
              'Porque apenas as UBSs consomem água tratada pelas três ETAs municipais.',
              'Porque as UBSs selecionadas cobriam regiões próximas e distantes das três ETAs da cidade.',
              'Porque as UBSs possuem filtros de osmose reversa que concentram o flúor antes da leitura.'],
  'answer': 2,
  'target': 'heterocontrole_vigilancia',
  'hint': 'O mapa do estudo mostra 3 setores de abastecimento (ETA 1, ETA 3 e Poços) e UBSs distribuídas '
          'geograficamente.',
  'explanation': 'As 6 UBSs (como Los Angeles, Floresta, XIV de Novembro, Parque São Paulo, Parque Verde e Morumbi) '
                 'foram escolhidas por estarem próximas e distantes das ETAs, cobrindo geograficamente todos os '
                 'setores de abastecimento.',
  'wrongReasons': ['A escolha deveu-se à representatividade geográfica da rede de distribuição, não à restrição do '
                   'laboratório.',
                   'As UBSs representam a rede pública que abastece toda a população dos respectivos bairros.',
                   None,
                   'Coleta-se água diretamente da rede de abastecimento (sem filtro que altere o teor de flúor).']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'all',
  'text': 'Considerando todos os veículos coletivos e individuais, por que Cury e Tenuta (2008; 2010) afirmam que o '
          'mecanismo de ação do íon flúor é sempre o mesmo independente do veículo?',
  'options': ['Porque todos os produtos comerciais são formulados exclusivamente com fluoreto estanhoso.',
              'Porque todos os veículos possuem exatamente 1.000 ppm F após diluídos na saliva.',
              'Porque qualquer veículo depende da deglutição para atingir o dente via circulação pulpar.',
              'Água, pasta, bochecho e verniz fornecem íons F⁻ agindo na interface biofilme-dente.'],
  'answer': 3,
  'target': 'mecanismo_topico_fluor',
  'hint': 'Muda a concentração e a frequência de entrega, mas a química do íon F⁻ na boca é idêntica.',
  'explanation': 'Água fluoretada, dentifrícios, bochechos, materiais liberadores e aplicações profissionais fornecem '
                 'o mesmo íon flúor (F⁻) para a cavidade bucal, atuando localmente no controle da DES-RE.',
  'wrongReasons': ['Os sais mais usados são NaF, Na₂FPO₃ (MFP) e ácido fluorídrico/NaF em géis, não fluoreto estanhoso '
                   'em todos.',
                   'As concentrações variam enormemente (de ~0,7 ppm na água até 22.600 ppm no verniz).',
                   'O mecanismo é local (tópico) na cavidade bucal, não via circulação sanguínea ou pulpar.',
                   None]}]

