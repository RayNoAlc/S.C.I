# -*- coding: utf-8 -*-
"""
21 questões difíceis/ranqueadas (7 por categoria) + 36 flashcards (12 por categoria) da Prova 4.
"""

HARD_QUESTIONS_P4 = [{'cat': 0,
  'sub': 'biofilme_pelicula',
  'pool': 'ranked',
  'text': 'Analise as afirmativas sobre a formação da película adquirida e sucessão microbiana no biofilme dental:\n'
          'I. Os grupos fosfato (PO₄³⁻) próximos à superfície do esmalte conferem carga negativa, atraindo cátions '
          'como Ca²⁺ que formam a camada de hidratação.\n'
          'II. A película adquirida é facilmente removida pela escovação dental diária com cerdas macias sem '
          'abrasivo.\n'
          'III. Streptococcus salivarius, S. oralis, S. mitis, S. sanguinis e S. gordonii respondem por cerca de 95% '
          'dos estreptococos iniciais.\n'
          'IV. Na microbiota inicial, Streptococcus mutans já representa 60% a 80% das bactérias aderidas à película.\n'
          'Estão CORRETAS apenas:',
  'options': ['I, III e IV.', 'I, II e III.', 'II e IV.', 'I e III.'],
  'answer': 3,
  'target': 'pelicula_adquirida',
  'hint': 'A película adquirida se embrenha entre os prismas (não sai na escovação comum) e S. mutans é <=2% no '
          'início.',
  'explanation': 'I e III estão corretas. II é incorreta: a película adquirida não é removida pela escovação comum '
                 '(exige profilaxia abrasiva). IV é incorreta: 60–80% é o total dos colonizadores iniciais, enquanto '
                 'S. mutans soma <=2% no início (10–18% na placa cariogênica).',
  'wrongReasons': ['IV é incorreta porque S. mutans representa <=2% na fase inicial.',
                   'II é incorreta porque a película adquirida não sai na escovação comum.',
                   'Ambas as afirmativas II e IV estão incorretas.',
                   None]},
 {'cat': 0,
  'sub': 'metabolismo_sacarose',
  'pool': 'ranked',
  'text': 'Um paciente consome açúcar refinado (sacarose) diversas vezes ao dia entre as refeições e apresenta '
          'biofilme espesso na margem gengival. Considerando os polissacarídeos produzidos nesse cenário, assinale a '
          'análise correta:',
  'options': ['A GTF produz mutano insolúvel (alfa 1-3) que concentra ácidos e impede o tampão salivar.',
              'A FTF produz mutano solúvel e a GTF degrada o glicogênio intracelular em ácido fórmico.',
              'Os polissacarídeos intracelulares (PIC) dependem exclusivamente da sacarose para sua formação.',
              'O levano (beta 2-6) não pode ser degradado no biofilme porque falta levanase bacteriana.'],
  'answer': 0,
  'target': 'pec_mutano_levano',
  'hint': 'Identifique corretamente enzima (GTF), polímero insolúvel estrutural (mutano) e sua resistência enzimática.',
  'explanation': 'A glucosiltransferase (GTF) polimeriza a glicose da sacarose em mutano (ligações alfa 1-3, '
                 'insolúvel). Por ser gelatinoso e sem mutanase no biofilme, aumenta a adesividade, concentra ácido '
                 'lático junto ao esmalte e bloqueia a saliva.',
  'wrongReasons': [None,
                   'Mutano é produzido por GTF (não FTF) e é insolúvel; GTF não degrada glicogênio.',
                   'Os PIC (glicogênio) formam-se a partir de qualquer açúcar conversível em glicose (glicose, '
                   'lactose, maltose, sacarose).',
                   'Tanto o levano (levanase) quanto o dextrano (dextranase) são degradáveis no biofilme; quem não tem '
                   'enzima é o mutano.']},
 {'cat': 0,
  'sub': 'des_re_ph_critico',
  'pool': 'ranked',
  'text': 'Paciente idoso com retração gengival e exposição radicular apresenta biofilme na região cervical. Após '
          'ingestão de carboidrato fermentável, o pH na superfície radicular cai para 5,9 e permanece nessa faixa por '
          '20 minutos, sem flúor na saliva. Qual desfecho ocorrerá?',
  'options': ['Nenhuma estrutura dental sofrerá perda mineral porque pH 5,9 está acima do pH crítico de 5,5.',
              'A dentina radicular sofrerá desmineralização ativa, pois seu pH crítico situa-se em torno de 6,3.',
              'O esmalte cervical sofrerá desmineralização intensa enquanto a dentina permanece supersaturada.',
              'Ocorrerá precipitação espontânea de fluoridroxiapatita mesmo na ausência de flúor na saliva.'],
  'answer': 1,
  'target': 'esmalte_vs_dentina',
  'hint': 'A dentina tem mais carbonato (6%) e matriz orgânica, tornando-se mais solúvel que o esmalte.',
  'explanation': 'Embora pH 5,9 ainda seja seguro para o esmalte (pH crítico 5,5), ele já está abaixo do pH crítico da '
                 'dentina (~6,3). Portanto, a dentina exposta sofrerá desmineralização ativa.',
  'wrongReasons': ['5,5 é o pH crítico do esmalte; na dentina exposta a desmineralização inicia já abaixo de ~6,3.',
                   None,
                   'Ocorre o inverso: em pH 5,9 a dentina desmineraliza enquanto o esmalte ainda está protegido.',
                   'Sem flúor na saliva não há formação de fluoridroxiapatita.']},
 {'cat': 0,
  'sub': 'des_re_ph_critico',
  'pool': 'ranked',
  'text': 'Analise a tabela físico-química das trocas minerais na interface esmalte-saliva:\n'
          'I. Em pH 6,0 com flúor na saliva, não ocorre dissolução de HA e ocorre formação de FA.\n'
          'II. Em pH 5,0 sem flúor na saliva, ocorre dissolução de HA sem formação de FA.\n'
          'III. Em pH 5,0 com flúor na saliva, ocorrem dissolução de HA e formação simultânea de FA sem dissolução de '
          'FA.\n'
          'IV. Em pH 4,0 com flúor na saliva, a formação de FA compensa totalmente a perda mineral.\n'
          'Estão CORRETAS apenas:',
  'options': ['I e IV.', 'II e IV.', 'I, II e III.', 'II, III e IV.'],
  'answer': 2,
  'target': 'ph_critico_fluor',
  'hint': 'Abaixo de pH 4,5 (como pH 4,0) o meio é crítico até para a fluoridroxiapatita (dissolve HA e FA).',
  'explanation': 'I, II e III reproduzem exatamente a tabela dos slides (faixas 6,5–5,5 e 5,5–4,5). IV está incorreta: '
                 'abaixo de pH 4,5, mesmo na presença de flúor, ocorre dissolução tanto de HA quanto de FA sem '
                 'formação de FA.',
  'wrongReasons': ['IV é incorreta porque em pH 4,0 (<4,5) a FA também se dissolve.',
                   'IV é incorreta, e I e III também estão corretas.',
                   None,
                   'IV é incorreta pois pH 4,0 está abaixo do pH crítico da própria fluoridroxiapatita (4,5).']},
 {'cat': 0,
  'sub': 'reservatorio_caf2',
  'pool': 'ranked',
  'text': 'Uma criança recebe aplicação tópica de gel fluoretado acidulado (1,23%, pH 3,5) em superfície vestibular '
          'com mancha branca ativa. Qual sequência físico-química explica a proteção prolongada do reservatório '
          'formado?',
  'options': ['Apenas em esmalte hígido forma-se CaF₂; na mancha branca ativa a acidez impede a precipitação.',
              'O gel acidulado dissolve a mancha branca e forma fluorapatita pura resistente abaixo de pH 3,0.',
              'O gel impede a deposição de proteínas salivares sobre o dente para manter F⁻ livre por 6 meses.',
              'O gel cria uma camada de CaF₂ que é revestida por CaHPO₄ salivar e só libera F⁻ quando o pH cai.'],
  'answer': 3,
  'target': 'reservatorio_caf2',
  'hint': 'Lembre das 5 etapas do ciclo CaF₂ + CaHPO₄ e que menor pH e lesão de cárie aumentam a formação.',
  'explanation': 'A aplicação (>=100 ppm F, potencializada por baixo pH e porosidade da mancha branca) forma glóbulos '
                 'de CaF₂ imediatamente recobertos por CaHPO₄ e proteínas salivares; a cada queda de pH, o CaHPO₄ '
                 'dissolve e o CaF₂ libera F⁻.',
  'wrongReasons': ['Dentes com lesão de cárie formam MAIOR quantidade de CaF₂ do que superfícies hígidas.',
                   'Não se forma fluorapatita pura resistente a pH 3,0; abaixo de pH 4,5 tanto HA quanto FA dissolvem.',
                   'Na verdade, as proteínas e o CaHPO₄ salivar que recobrem o CaF₂ são essenciais para estabilizá-lo '
                   'até o desafio ácido.',
                   None]},
 {'cat': 0,
  'sub': 'des_re_ph_critico',
  'pool': 'ranked',
  'text': 'Sobre a comparação entre o efeito do flúor da água (0,7 ppm) e dos géis/vernizes profissionais (12.300 a '
          '22.600 ppm), julgue as proposições:\n'
          'I. A água fluoretada a 0,7 ppm é incapaz de formar glóbulos de CaF₂ sobre a superfície dentária.\n'
          'II. Concentrações acima de 100 ppm são necessárias para precipitar reservatórios de CaF₂.\n'
          'III. O gel profissional é mais eficiente que o uso diário de dentifrício fluoretado, dispensando '
          'escovação.\n'
          'IV. Dentifrícios compensam a menor formação pontual de CaF₂ pela alta frequência diária de uso.\n'
          'Estão CORRETAS apenas:',
  'options': ['I, II e IV.', 'I e III.', 'II e III.', 'I, III e IV.'],
  'answer': 0,
  'target': 'reservatorio_caf2',
  'hint': 'Aplicação profissional isolada NÃO é mais eficiente que o dentifrício fluoretado diário.',
  'explanation': 'I, II e IV estão corretas. III está incorreta: conforme os slides de mecanismo de ação, a aplicação '
                 'profissional não é mais eficiente que o dentifrício fluoretado diário, pois a frequência diária '
                 'compensa o menor depósito pontual de CaF₂.',
  'wrongReasons': [None,
                   'III é incorreta pois aplicação profissional não supera nem dispensa o dentifrício diário.',
                   'III é incorreta e I e IV são verdadeiras.',
                   'III é incorreta pelo mesmo motivo: frequência diária + remoção mecânica do biofilme tornam o '
                   'dentifrício fundamental.']},
 {'cat': 0,
  'sub': 'biofilme_pelicula',
  'pool': 'ranked',
  'text': 'Um estudante afirma que bactérias cariogênicas aderem diretamente à hidroxiapatita do esmalte após a '
          'escovação e iniciam imediatamente produção intensa de ácido lático. À luz da Cariologia, por que essa '
          'afirmação tem dois erros?',
  'options': ['Porque aderem apenas à dentina exposta e levam no mínimo 30 dias para fermentar sacarose.',
              'Porque aderem primeiro à película adquirida e o biofilme precisa ~2 dias para resposta ácida plena.',
              'Porque S. mutans é o colonizador pioneiro absoluto (95%) e produz apenas ácido acético no açúcar.',
              'Porque a escovação comum elimina a película adquirida e impede toda adesão bacteriana por 7 dias.'],
  'answer': 1,
  'target': 'biofilme_dental',
  'hint': 'Pense em onde os microrganismos colonizam primeiro e quanto tempo a placa leva para maturar.',
  'explanation': 'Os microrganismos não colonizam diretamente o esmalte mineralizado, mas sim a película adquirida '
                 '(mediada por Ca²⁺ e adesinas); além disso, a placa necessita cerca de dois dias de existência antes '
                 'de gerar resposta ácida intensa.',
  'wrongReasons': ['A película adquirida forma-se imediatamente no esmalte também, e o tempo de maturação acidogênica '
                   'citado é ~2 dias, não 30.',
                   None,
                   'S. mutans soma <=2% inicialmente (não 95%) e produz ácido lático frente à sacarose.',
                   'A escovação comum não remove a película adquirida, e a colonização inicial recomeça rapidamente.']},
 {'cat': 1,
  'sub': 'historia_fluoretacao',
  'pool': 'ranked',
  'text': 'Ordene e relacione os marcos históricos da fluoretação das águas:\n'
          'I. Em 1916, McKay e Black correlacionaram manchas e redução de cárie à água de abastecimento.\n'
          'II. Em 1931, Petrey (ALCOA) detectou 13,7 ppm de flúor na água de Bauxite.\n'
          'III. Em 1942, Dean (21 Cidades) estabeleceu o ponto ótimo próximo a 1,0 ppm F.\n'
          'IV. Em 1953, o Brasil iniciou a fluoretação artificial em Baixo Guandu (ES), após EUA (1945) e Canadá '
          '(1946).\n'
          'Estão CORRETAS:',
  'options': ['Apenas I e III.', 'Apenas II e IV.', 'I, II, III e IV.', 'Apenas I, II e III.'],
  'answer': 2,
  'target': 'historia_mckay_dean',
  'hint': 'Confira cada data e localidade citada nos slides históricos.',
  'explanation': 'Todas as quatro assertivas estão corretas e descrevem fielmente a evolução histórica: 1916 (McKay & '
                 'Black), 1931 (Bauxite 13,7 ppm), 1942 (21 Cidades de Dean) e início artificial em 1945 (EUA), 1946 '
                 '(Canadá) e 1953 (Baixo Guandu, ES).',
  'wrongReasons': ['II e IV também estão corretas conforme a cronologia histórica dos slides.',
                   'I e III também estão corretas.',
                   None,
                   'IV também está correta (Baixo Guandu/ES iniciou em 1953).']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'ranked',
  'text': 'Uma prefeitura de região brasileira com média das temperaturas máximas anuais de 29,5 ºC decide fluoretar '
          'sua água. Um vereador questiona a medida alegando que moradores compram água mineral engarrafada e que a '
          "concentração deve ser 'zero fluorose'. Com base nos slides, qual resposta técnica está correta?",
  'options': ['Basta garantir concentração de 0,10 mg/L na ETA, pois o calor evapora a água e concentra o flúor na '
              'torneira.',
              'A faixa CECOL para essa temperatura é 1,20–1,50 mg/L; apenas quem bebe água da torneira tem benefício.',
              'Em cidades quentes acima de 26 ºC deve-se suspender o flúor na água para garantir zero fluorose na '
              'população.',
              'CECOL 0,55–0,84 mg/L; alimentos cozidos agem localmente e dose ótima aceita risco mínimo.'],
  'answer': 3,
  'target': 'galagan_cecol',
  'hint': 'Lembre da faixa térmica intermediária do CECOL (26,3 a 32,5 ºC), do papel dos alimentos cozidos (Lima et '
          'al. 2019) e do conceito de dose ótima.',
  'explanation': 'Para 26,3–32,5 ºC o CECOL define 0,55 a 0,84 mg/L; mesmo quem não bebe água da torneira beneficia-se '
                 'pelos alimentos cozidos (arroz/feijão); e dose ótima significa melhor balanço benefício/risco, não '
                 'zero fluorose.',
  'wrongReasons': ['0,10 mg/L é subdosagem ineficaz, e o flúor não se concentra dessa forma na rede.',
                   '1,20–1,50 mg/L causaria risco excessivo de fluorose no Brasil, e alimentos cozidos também veiculam '
                   'flúor.',
                   'Cidades quentes apenas ajustam a faixa para teores menores (0,55–0,84 ou 0,45–0,74 mg/L), não '
                   'suspendem a política.',
                   None]},
 {'cat': 1,
  'sub': 'vigilancia_heterocontrole',
  'pool': 'ranked',
  'text': 'Durante auditoria em um município brasileiro, constatou-se que apenas a companhia estadual de saneamento '
          'analisava a água dentro da estação de tratamento (ETA), registrando 100% de adequação, enquanto análise '
          'independente em 6 UBSs mostrou 35% das amostras fora da faixa ideal. Qual conceito explica essa situação?',
  'options': ['Apenas o controle operacional existia, faltando heterocontrole na ponta da rede.',
              'Havia heterocontrole completo na ETA, faltando controle operacional nas UBSs.',
              'O sistema Vigiagua proíbe análises independentes fora dos laboratórios das ETAs.',
              'A divergência prova que a água deve ser fluoretada diretamente nos reservatórios das UBSs.'],
  'answer': 0,
  'target': 'heterocontrole_vigilancia',
  'hint': 'Controle operacional = empresa na ETA; Heterocontrole = órgão externo na ponta da rede (Narvai).',
  'explanation': 'Quando apenas a empresa de saneamento monitora na ETA, há apenas controle operacional. Somente a '
                 'vigilância independente na ponta da rede (torneiras das UBSs) caracteriza o heterocontrole '
                 'preconizado por Narvai.',
  'wrongReasons': [None,
                   'Os conceitos estão invertidos: controle operacional é na ETA e heterocontrole é na ponta da rede.',
                   'O Vigiagua/LACEN justamente promove a vigilância independente na ponta da rede.',
                   'A fluoretação é feita na ETA, cabendo monitoramento e correção na distribuição caso haja desvios '
                   'na ponta.']},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'ranked',
  'text': 'Analise as evidências sobre efetividade e economia da fluoretação das águas no Brasil:\n'
          'I. Em Cruz & Narvai (2018), o CPO-D foi 1,8 em expostos à água fluoretada contra 2,60 em não expostos '
          '(queda de 32,3%).\n'
          'II. No SB Brasil 2003, municípios com 100 mil+ habitantes apresentaram CPO-D menor (1,97) que municípios <5 '
          'mil hab (3,43).\n'
          'III. A fluoretação tende a ter maior impacto preventivo relativo onde há maior desigualdade social.\n'
          'IV. Em cidades pequenas (<2.000 hab), o custo anual per capita (US$ 7,35) supera o custo evitado de US$ '
          '174,40 por criança.\n'
          'Estão CORRETAS apenas:',
  'options': ['I e IV.', 'I, II e III.', 'II e IV.', 'I, III e IV.'],
  'answer': 1,
  'target': 'efetividade_equidade',
  'hint': 'US$ 7,35 por ano (em 5 anos = ~US$ 36,75) ainda é muito menor que US$ 174,40 em tratamentos evitados.',
  'explanation': 'I, II e III estão corretas conforme os dados dos slides. IV é incorreta: mesmo em municípios '
                 'pequenos (<2.000 hab), o custo per capita anual (US$ 7,35) é largamente compensado pelos US$ 174,40 '
                 'em tratamentos odontológicos evitados por criança.',
  'wrongReasons': ['IV é incorreta porque o investimento por habitante é muito menor que o tratamento odontológico '
                   'evitado.',
                   None,
                   'IV é incorreta e I e III são verdadeiras.',
                   'IV é incorreta ao afirmar que US$ 7,35/ano supera US$ 174,40 evitados.']},
 {'cat': 1,
  'sub': 'fluorose_endemica_sal',
  'pool': 'ranked',
  'text': 'Um município do interior do Paraná apresenta alta prevalência de fluorose moderada a severa em moradores '
          'nascidos e criados na zona rural abastecida por poço profundo sem tratamento químico adicional. A dosagem '
          'na água do poço revelou 4,2 mg F/L. Qual paralelo histórico e nacional dos slides explica esse caso?',
  'options': ['Trata-se de efeito esperado da concentração ótima CECOL em regiões brasileiras abaixo de 26,3 ºC.',
              'Trata-se de erro industrial do programa nacional de fluoretação obrigatória do sal de cozinha no '
              'Brasil.',
              'Fluorose endêmica natural em poços profundos, como Pereira Barreto e Urussanga.',
              'Trata-se de contaminação aguda por descarte de dentifrícios infantis de 500 ppm F no lençol freático.'],
  'answer': 2,
  'target': 'fluorose_endemica_br',
  'hint': 'Lembre dos exemplos brasileiros de poços tubulares com fluorose endêmica natural (SP, SC, RS, ES, MG, CE).',
  'explanation': 'Águas subterrâneas de poços profundos podem conter concentrações naturais elevadas de flúor (como em '
                 'Pereira Barreto 2,5–17,5 ppm, Icém 2,6–4,0 mg/L, Urussanga 1,2–5,6 mg/L), causando fluorose '
                 'endêmica.',
  'wrongReasons': ['A faixa CECOL máxima para climas amenos é 0,65–0,94 mg/L, muito abaixo de 4,2 mg/L.',
                   'O Brasil não possui programa nacional de fluoretação do sal.',
                   None,
                   'Trata-se de ocorrência geológica natural em águas subterrâneas, não descarte de pasta.']},
 {'cat': 1,
  'sub': 'fluorose_endemica_sal',
  'pool': 'ranked',
  'text': 'Sobre a comparação entre fluoretação das águas e fluoretação do sal no estudo colombiano de 1964–1972 '
          '(Gilespie & Roviralta, 1985), analise:\n'
          'I. San Pedro (água com NaF) atingiu redução de 60% no CPO-D.\n'
          'II. Montebello (sal com NaF) e Armênia (sal com CaF₂) atingiram ~48% a 50% de redução.\n'
          'III. Don Matías (cidade-controle) apresentou redução de apenas 4%.\n'
          'IV. Os resultados provaram que o sal com CaF₂ é completamente ineficaz frente ao NaF.\n'
          'Estão CORRETAS apenas:',
  'options': ['I e IV.', 'I, III e IV.', 'II e IV.', 'I, II e III.'],
  'answer': 3,
  'target': 'fluoretacao_sal',
  'hint': 'Armênia (sal com CaF₂) reduziu 48,37%, praticamente igual a Montebello (sal com NaF, 49,68%).',
  'explanation': 'I, II e III refletem exatamente os números do estudo colombiano (60%, 49,68%, 48,37% e 4%). IV está '
                 'incorreta: o sal com CaF₂ teve eficácia muito próxima à do sal com NaF.',
  'wrongReasons': ['IV é incorreta pois Armênia (CaF₂) teve redução de 48,37%.',
                   'IV é incorreta ao negar a eficácia observada em Armênia.',
                   'IV é incorreta e I e III são corretas.',
                   None]},
 {'cat': 1,
  'sub': 'fluoretacao_aguas_brasil',
  'pool': 'ranked',
  'text': "Analise a comparação de cobertura internacional da fluoretação das águas e a dinâmica de 'fake news' citada "
          'ao final da aula:\n'
          'I. Singapura e Hong Kong atingem 100% de cobertura populacional.\n'
          'II. Os EUA têm o maior número absoluto (~209 milhões), representando cerca de 63% de sua população.\n'
          'III. Em países com queda da cárie por dentifrícios, informações falsas em redes sociais têm gerado pressão '
          'para interromper a fluoretação da água.\n'
          'IV. A OMS e a OPS deixaram de recomendar a fluoretação da água após a popularização do creme dental.\n'
          'Estão CORRETAS apenas:',
  'options': ['I, II e III.', 'I e IV.', 'II e IV.', 'I, III e IV.'],
  'answer': 0,
  'target': 'fluoretacao_artificial',
  'hint': 'A OMS e a OPS continuam recomendando a fluoretação das águas, apesar do desestímulo em alguns países e da '
          'desinformação digital.',
  'explanation': 'I, II e III estão corretas conforme os slides. IV está incorreta: a OMS e a OPS mantêm a '
                 'recomendação da fluoretação das águas como medida segura e efetiva de saúde pública.',
  'wrongReasons': [None,
                   'IV é incorreta pois OMS e OPS seguem recomendando a fluoretação das águas.',
                   'IV é incorreta e I e III são corretas.',
                   'IV é incorreta ao afirmar que OMS e OPS abandonaram a recomendação.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'ranked',
  'text': 'Uma indústria deseja lançar um dentifrício econômico para licitação pública utilizando Carbonato de Cálcio '
          '(CaCO₃) como abrasivo. Qual formulação química deve escolher e qual critério técnico de estabilidade '
          '(Cury/FDI) deve respeitar?',
  'options': ['Usar NaF (1.500 ppm) para ação imediata, mantendo pelo menos 500 ppm solúvel após 2 anos.',
              'Usar MFP (<=1.500 ppm), com >=1.000 ppm solúvel fresco e >=800 ppm após 2 anos.',
              'Usar NaF (1.100 ppm) sem umectantes, pois o CaCO₃ protege o íon flúor contra o calor tropical.',
              'Usar MFP (2.500 ppm) para compensar a inativação imediata de 90% pelo carbonato na fabricação.'],
  'answer': 1,
  'target': 'mfp_vs_naf',
  'hint': 'NaF reage com CaCO₃ formando CaF₂ insolúvel; o MFP é compatível, mas exige controle de F solúvel ao longo '
          'da validade.',
  'explanation': 'Com CaCO₃, deve-se formular com MFP (Na₂FPO₃), que não reage imediatamente com o cálcio. Pela norma '
                 'proposta por Cury/FDI, deve ter <=1.500 ppm FT, >=1.000 ppm F solúvel fresco e >=800 ppm F solúvel '
                 'após 2 anos.',
  'wrongReasons': ['NaF é incompatível com CaCO₃ (forma CaF₂ inativo) e o mínimo após 2 anos é 800 ppm, não 500 ppm.',
                   None,
                   'NaF reage imediatamente com CaCO₃ formando CaF₂ inativo, e umectantes são necessários contra '
                   'ressecamento.',
                   '2.500 ppm excede o teto ANVISA de 1.500 ppm e o MFP não sofre inativação imediata de 90% na '
                   'fabricação.']},
 {'cat': 2,
  'sub': 'dentifricios_clinica',
  'pool': 'ranked',
  'text': 'Mãe leva filho de 2 anos (13 kg) à UBS. Ele mora em cidade com água fluoretada (0,7 ppm), apresenta manchas '
          'brancas ativas por uso de mamadeira noturna e escova os dentes 2x/dia com pasta sem flúor por medo de '
          'fluorose. Qual conduta está baseada em evidências?',
  'options': ['Manter pasta sem flúor até os 6 anos e prescrever bochecho semanal de NaF 0,2%.',
              'Prescrever pasta infantil de 500 ppm em quantidade longitudinal (1 g) para paralisar as manchas '
              'brancas.',
              'Trocar para pasta 1.000–1.500 ppm (grão de arroz/ervilha), orientar e aplicar verniz.',
              'Aplicar gel fluoretado 1,23% em moldeira dupla na UBS e proibir escovação noturna até os 4 anos.'],
  'answer': 2,
  'target': 'prescricao_infantil',
  'hint': 'Criança <6 anos com lesões ativas: pasta 1.000–1.500 ppm em quantidade controlada + única APF permitida '
          '(<6a).',
  'explanation': 'Para crianças pequenas com atividade de cárie, pasta sem flúor ou de 500 ppm é inadequada. Deve-se '
                 'usar 1.000–1.500 ppm em quantidade reduzida (grão de arroz/ervilha), corrigir mamadeira noturna e '
                 'aplicar verniz (única APF indicada <6 anos).',
  'wrongReasons': ['Pasta sem flúor não controla lesões ativas e bochecho é contraindicado para menores de 6 anos.',
                   'Pasta de 500 ppm é menos efetiva em lesões ativas, e 1 g longitudinal excede o limite de Burt.',
                   None,
                   'Gel em moldeira é contraindicado para crianças de 2 anos pelo alto risco de deglutição e '
                   'toxicidade aguda.']},
 {'cat': 2,
  'sub': 'dentifricios_clinica',
  'pool': 'ranked',
  'text': 'Calcule o risco crônico segundo Burt (1992): uma criança de 2 anos e meio pesando 15 kg escova os dentes 2 '
          'vezes ao dia usando 1,0 g de dentifrício de 1.100 ppm F por escovação (sem supervisão), ingerindo 48% da '
          'pasta. Considerando o limite de 0,06 mg F/kg/dia, qual é a situação?',
  'options': ['Ingere 0,10 mg/dia no total, ficando muito abaixo do limite diário de 0,9 mg.',
              'Não há risco de fluorose nos incisivos permanentes porque aos 30 meses eles já erupcionaram.',
              'Ingere 5,0 mg/kg/dia, atingindo imediatamente a Dose Certamente Letal (DCL).',
              'Ingere ~0,5 mg/escovação (~1,0 mg/dia), excedendo o limite de 0,9 mg/dia só na pasta.'],
  'answer': 3,
  'target': 'prescricao_infantil',
  'hint': '15 kg × 0,06 mg = 0,9 mg/dia de limite; 1 g de 1.100 ppm = 1,1 mg F (48% ≈ 0,5 mg por escovação).',
  'explanation': 'Conforme o exemplo exato de Burt (1992) nos slides: 15 kg × 0,06 mg = 0,9 mg/dia de limite. '
                 'Ingerindo 48% de 1 g (1,1 mg F), a criança ingere ~0,5 mg em UMA escovação (~1,0 mg em 2x/dia), '
                 'ultrapassando o limite seguro.',
  'wrongReasons': ['48% de 1,1 mg são ~0,5 mg por escovação, não 0,10 mg no dia todo.',
                   'A janela crítica para fluorose nos incisivos permanentes é justamente dos 15 aos 30 meses.',
                   '0,5 mg por escovação não equivale a 5 mg/kg nem à DCL (32–64 mg/kg).',
                   None]},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'ranked',
  'text': 'Em um programa escolar municipal para crianças de 8 anos com alto risco coletivo de cárie, a equipe compara '
          'bochecho semanal (NaF 0,2%) versus gel fluoretado coletivo com escova (1,23%). Analise as assertivas:\n'
          'I. No bochecho semanal para maiores de 7 anos, entrega-se 10 mL no copo para bochechar por 1 minuto.\n'
          'II. Na aplicação coletiva com escova, coloca-se quantidade de ervilha (0,6 g) e fricciona-se 30s por '
          'hemiarco.\n'
          'III. Após o gel com escova, orienta-se enxaguar vigorosamente a boca com água para evitar gosto residual.\n'
          'IV. Recomenda-se no máximo 6 crianças simultaneamente por supervisor na aplicação coletiva de gel.\n'
          'Estão CORRETAS apenas:',
  'options': ['I, II e IV.', 'I e III.', 'II e III.', 'I, III e IV.'],
  'answer': 0,
  'target': 'gel_espuma_apf',
  'hint': 'Após aplicação do gel fluoretado, deve-se cuspir vigorosamente e NÃO enxaguar a boca.',
  'explanation': 'I, II e IV estão corretas conforme os protocolos escolares dos slides. III está incorreta: após o '
                 'gel fluoretado deve-se cuspir vigorosamente e NÃO enxaguar a boca.',
  'wrongReasons': [None,
                   'III é incorreta pois não se deve enxaguar a boca após a aplicação de gel.',
                   'III é incorreta e I e IV estão corretas.',
                   'III é incorreta ao recomendar enxágue com água.']},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'ranked',
  'text': 'Uma escola infantil solicita fluorterapia profissional em massa para alunos de 4 anos e alunos de 9 anos. '
          'Considerando idade, segurança e eficácia, qual escolha de produto e restrição é adequada?',
  'options': ['Bochecho NaF 0,2% para os de 4 anos (copo 5 mL) e verniz apenas para os de 9 anos.',
              'Verniz 22.600 ppm para ambos ou para os de 4 anos; gel/bochecho apenas para >=6 anos.',
              'Gel fluoretado 1,23% com escova para os de 4 anos em grupos de 15 crianças por supervisor.',
              'Bochecho diário NaF 0,05% para os de 4 anos, pois crianças pequenas ingerem menos de 2%.'],
  'answer': 1,
  'target': 'verniz_fluoretado',
  'hint': 'Bochechos são contraindicados <6 anos (ingerem 10–20%); verniz é a única APF para <6 anos.',
  'explanation': 'Para menores de 6 anos (4 anos), o verniz fluoretado é a única APF indicada e bochechos são '
                 'contraindicados pela ANVISA (risco de ingestão de 10–20%). Gel ou bochecho podem ser usados apenas a '
                 'partir dos 6 anos em crianças que sabem expelir.',
  'wrongReasons': ['Bochechos são contraindicados para menores de 6 anos (5 mL é para 6–7 anos).',
                   None,
                   'Gel não deve ser usado em crianças de 4 anos que não expelem bem, e o máximo é 6 '
                   'crianças/supervisor.',
                   'Crianças de 3 a 5 anos ingerem 10% a 20% da solução de bochecho, não menos de 2%.']},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'ranked',
  'text': 'Uma criança de 2 anos pesando 12 kg (DPT = 60 mg F) ingeriu acidentalmente metade de um frasco de bochecho '
          'NaF 0,2% (910 ppm F = 0,91 mg/mL) contendo 100 mL (ou seja, ingeriu ~50 mL ≈ 45,5 mg F), ou ingeriu 5 mL de '
          'gel 1,23% (12,3 mg/mL ≈ 61,5 mg F). Qual das duas situações ultrapassou a DPT e quais sintomas indicam '
          'intoxicação aguda?',
  'options': ['Apenas os 50 mL de bochecho NaF 0,2% ultrapassaram; sintoma típico é mancha branca simétrica.',
              'Nenhuma das duas atingiu a DPT porque a DPT é de 32 mg F/kg (384 mg F para 12 kg).',
              '5 mL de gel 1,23% (~61,5 mg) excedem DPT (60 mg): dor, náusea, vômito e sialorreia.',
              'Ambas atingiram a Dose Certamente Letal (DCL), causando parada respiratória imediata sem vômitos.'],
  'answer': 2,
  'target': 'toxicidade_aguda',
  'hint': 'DPT = 5 mg/kg × 12 kg = 60 mg F. Compare 45,5 mg vs 61,5 mg e lembre dos sintomas agudos.',
  'explanation': 'Para 12 kg, a DPT é 60 mg F (5 mg/kg). Enquanto 50 mL de NaF 0,2% somam ~45,5 mg F (abaixo de 60 '
                 'mg), apenas 5 mL de gel 1,23% já fornecem ~61,5 mg F, ultrapassando a DPT e gerando dor abdominal, '
                 'náusea, vômito e sialorreia.',
  'wrongReasons': ['50 mL de NaF 0,2% somam ~45,5 mg (<60 mg), e mancha branca simétrica é fluorose crônica, não '
                   'aguda.',
                   '32 mg F/kg é o limite inferior da Dose Certamente Letal (DCL), não da DPT (5 mg/kg).',
                   None,
                   '61,5 mg para 12 kg (~5,1 mg/kg) está na DPT, muito distante da DCL (384–768 mg F).']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'ranked',
  'text': 'Um paciente adulto com retração gengival e sensibilidade radicular procura orientação sobre dentifrícios. '
          'Analisando composição e RDA nos slides, qual recomendação clínica está correta?',
  'options': ['Usar pasta clareadora de RDA >100 (20% do mercado) iniciando a escovação pela região cervical exposta.',
              'Trocar pasta fluoretada por bochecho de NaF 1,23% sem escovar para poupar a dentina de Mohs 7.',
              'Usar dentifrício experimental sem nenhum abrasivo, pois 100% dos usuários aprovam após 3 meses.',
              'Evitar RDA >100 (preferir <50), iniciar pela oclusal e usar dessensibilizante/verniz.'],
  'answer': 3,
  'target': 'abrasivos_rda',
  'hint': 'Dentina é 5–6x menos dura que o esmalte; iniciar pela oclusal dilui a pasta antes de chegar à cervical.',
  'explanation': 'Pacientes com exposição radicular devem evitar alta abrasividade (dentina é 5–6x menos dura que '
                 'esmalte), iniciar escovação pela face oclusal (maior risco de cárie e diluição salivar) e podem usar '
                 'agentes para sensibilidade (nitrato de potássio, arginina, estrôncio ou verniz).',
  'wrongReasons': ['RDA >100 e início direto na cervical aceleram o desgaste abrasivo da dentina exposta.',
                   'Não existe bochecho de NaF 1,23% e não se deve abandonar a desorganização mecânica do biofilme.',
                   'Sem abrasivo, 81% dos voluntários desistiram em 3 meses pelo manchamento da película adquirida.',
                   None]}]

STUDY_CARDS_P4 = [{'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Qual é a composição volumétrica do biofilme dental e como se divide sua matriz?',
  'a': 'É uma biomassa densa não calcificada composta por bactérias envoltas por matriz intercelular de '
       'polissacarídeos (75% do volume) e fluido do biofilme. A matriz orgânica tem glucanos e frutanos; a inorgânica '
       'tem Ca²⁺, PO₄³⁻, Na⁺, K⁺ e F⁻.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'O que é a camada de hidratação e como se forma a película adquirida do esmalte?',
  'a': 'Os grupos fosfato (PO₄³⁻) deixam a superfície do esmalte negativa, atraindo cátions salivares (Ca²⁺, Na⁺, K⁺) '
       'para formar a camada de hidratação. O Ca²⁺ atrai glicoproteínas salivares (mucina, IgAs), formando a película '
       'adquirida acelular — que não sai na escovação comum.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Quais são os 3 principais mecanismos de aderência bacteriana à película adquirida?',
  'a': '1) Interação específica entre adesinas das fímbrias/fibrilas e receptores glicoproteicos; 2) Ponte '
       'eletrostática mediada por íons Ca²⁺ (+) unindo bactéria (-) e película (-); 3) Ação de glucosiltransferases '
       'formando glucanos extracelulares.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Como evolui a proporção de estreptococos pioneiros versus Streptococcus mutans no biofilme?',
  'a': 'S. salivarius, S. oralis, S. mitis, S. sanguinis e S. gordonii somam 95% dos estreptococos iniciais (60–80% da '
       'microbiota inicial). S. mutans representa <=2% no início e sobe para 10–18% na placa cariogênica após ~2 dias '
       'de maturação e sacarose.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Qual a diferença entre Mutano, Dextrano, Levano (PEC) e Glicogênio (PIC)?',
  'a': 'PEC vêm apenas da sacarose: Mutano (GTF, alfa 1-3, insolúvel, estrutural, sem mutanase no biofilme), Dextrano '
       '(GTF, alfa 1-6, solúvel, reserva) e Levano (FTF, beta 2-6, solúvel, reserva). PIC (glicogênio) vêm de qualquer '
       'açúcar conversível em glicose.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Quando a desmineralização passa a ser considerada doença cárie clínica e onde ocorre?',
  'a': 'A troca DES-RE é fisiológica e onipresente; em nível subclínico não exige tratamento. A lesão visível de cárie '
       'ocorre somente em áreas de estagnação de biofilme: margem gengival, superfícies proximais e fóssulas/fissuras '
       'oclusais.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Qual a composição percentual do esmalte vs dentina e seus respectivos pHs críticos?',
  'a': 'Esmalte: 95% hidroxiapatita, 3% água, 2% orgânica (pH crítico = 5,5). Dentina: 75% HA, 5% água, 20% orgânica + '
       'túbulos e até 6% de carbonato, tornando-a mais solúvel (pH crítico ~ 6,3).'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Como o flúor atua entre pH 5,5 e 4,5 e o que acontece abaixo de pH 4,5?',
  'a': 'Entre pH 5,5 e 4,5, com flúor nos fluidos bucais, a HA se dissolve mas forma-se simultaneamente '
       'fluoridroxiapatita (FA, pH crítico = 4,5), reduzindo perda mineral. Abaixo de pH 4,5, tanto HA quanto FA se '
       'dissolvem.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'O flúor impede o acúmulo de biofilme ou tem efeito permanente após suspender o uso?',
  'a': 'Não! O flúor não evita placa nem fermentação de açúcares em ácidos; ele reduz a manifestação da doença por '
       'ação tópica constante na interface dente-biofilme. Se o uso cessar, o efeito protetor desaparece.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Qual a concentração mínima para formar CaF₂ e como o CaHPO₄ protege esse reservatório?',
  'a': 'Exige >=100 ppm F (água a 0,7 ppm não forma CaF₂). Após aplicado, Ca²⁺ e proteínas salivares formam camada '
       'protetora de CaHPO₄ sobre o CaF₂; quando o pH cai após açúcar, o CaHPO₄ dissolve e o CaF₂ libera F⁻.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Quais 6 fatores aumentam a formação de CaF₂ na superfície dentária?',
  'a': '1) Maior concentração de flúor; 2) MENOR pH do meio durante aplicação; 3) Maior tempo de aplicação; 4) Dentina '
       '(mais que esmalte); 5) Dente recém-erupcionado; 6) Dente com lesão de cárie.'},
 {'cat': 0,
  'theme': 'Cariologia e Ação do Flúor',
  'themeKey': 'cario',
  'q': 'Por que a aplicação profissional de flúor não supera a escovação diária com dentifrício fluoretado?',
  'a': 'Embora forme menos CaF₂ pontualmente, o dentifrício compensa pela alta frequência diária de exposição ao F⁻ '
       'aliada à desorganização mecânica regular do biofilme. A reserva do verniz dura de semanas até ~6 meses.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Quais foram os marcos de McKay (1911/1916), Bauxite (1931) e Dean (1942)?',
  'a': "McKay (1911) e Black (1916) associaram as 'Manchas do Colorado' à água subterrânea e menos cárie. Em 1931, "
       'Petrey (ALCOA) achou 13,7 ppm F em Bauxite. Em 1942, Dean (Estudo das 21 Cidades) definiu ~1,0 ppm F como dose '
       'ótima.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'O que acrescentaram Galagan & Vermillion (1957) e qual a tabela do CECOL/USP (2011) para o Brasil?',
  'a': 'Incluíram a temperatura média anual (0,7–1,2 ppm EUA). No Brasil (0,45–0,94 ppm): <26,3 ºC = 0,65–0,94 mg/L; '
       '26,3–32,5 ºC = 0,55–0,84 mg/L; >32,5 ºC = 0,45–0,74 mg/L.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': "O que significa 'concentração ótima' de flúor na água de abastecimento?",
  'a': 'Não significa ausência total de fluorose, mas sim a concentração que produz o melhor balanço benefício/risco: '
       'máxima redução de cárie com mínimo de fluorose (sem relevância de saúde pública).'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Onde e quando começou a fluoretação artificial nos EUA, Canadá e Brasil?',
  'a': 'EUA: Grand Rapids, Michigan (1945); Canadá: Brantford, Ontário (1946); Brasil: Baixo Guandu, Espírito Santo '
       '(1953). O Brasil tem o 2º maior sistema do mundo (~76% da população, >150 milhões).'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Como quem não bebe água da torneira ainda se beneficia da fluoretação pública (Lima et al., 2019)?',
  'a': 'Por meio dos alimentos cozidos com água fluoretada (como arroz e feijão), que aumentam a concentração de '
       'fluoreto na saliva e no fluido do biofilme durante as refeições.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Qual o impacto da água fluoretada antes e depois da difusão dos dentifrícios fluoretados no Brasil?',
  'a': 'Antes: redução de 50–60% na cárie, 80% menos extrações de 1º molares e 95% menos proximais ântero-superiores. '
       'Hoje no Brasil (Cruz & Narvai 2018; SB Brasil 2003): ainda reduz CPO-D em 32,3% a 33,3%, promovendo equidade.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Qual a relação entre porte populacional, CPO-D e custo-benefício da FAAP?',
  'a': 'No SB Brasil 2003, cidades >=100 mil hab tinham CPO-D 1,97 contra 3,43 em <5 mil hab (média Brasil 2,78). O '
       'custo anual cai de US$ 7,35 (<2 mil hab) para US$ 0,14 (520 mil hab), evitando US$ 174,40 por criança.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Diferencie Controle Operacional de Heterocontrole (Narvai, 1982).',
  'a': 'Controle operacional é feito pela própria empresa de saneamento dentro da ETA. Heterocontrole é a vigilância '
       'feita por instituição independente (saúde/universidade) em torneiras na ponta da rede (ex: UBSs).'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Quais resultados destacam-se nos estudos paranaenses de heterocontrole (Vigiagua/LACEN-PR)?',
  'a': 'Rede Vigiagua (12 laboratórios). Maringá (2010) teve 86% de adequação; 15ª RS 79,5% (2010) e 70% (2018); Ponta '
       'Grossa teve 2/3 fora do padrão (superdosagem); Cascavel/UNIOESTE (duplicata em 6 UBSs) teve 63,9% a 80,6% '
       'adequadas.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Quais órgãos podem ser acionados se a informação sobre flúor na água não for fornecida ao cidadão?',
  'a': 'Além da Secretaria de Saúde e da empresa de saneamento, podem ser acionados o Conselho Municipal de Saúde '
       '(controle social) e o Ministério Público.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'O que causa a fluorose dentária endêmica natural no Brasil e quais municípios são exemplos?',
  'a': 'Captação de águas subterrâneas (poços profundos) com excesso natural de F: Pereira Barreto/SP (2,5–17,5 ppm), '
       'Icém/SP (2,6–4,0 mg/L), Urussanga/SC (1,2–5,6 mg/L), Nova Venécia/ES (até 7,1 ppm), distritos de MG e CE.'},
 {'cat': 1,
  'theme': 'Fluoretação Coletiva e Vigilância',
  'themeKey': 'aguas',
  'q': 'Quem foi pioneiro na fluoretação do sal e o que mostrou o estudo das 4 cidades da Colômbia (1965–1972)?',
  'a': 'Pioneira: Suíça. Na Colômbia (7 anos), a redução de CPO-D foi 60% em San Pedro (água), 49,68% em Montebello '
       '(sal NaF), 48,37% em Armênia (sal CaF₂) e apenas 4% em Don Matías (controle).'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Quais são os marcos regulatórios e critérios de flúor solúvel (ANVISA / Cury / FDI) nos dentifrícios?',
  'a': '1989: 1ª regulamentação e fluoretação do líder (Kolynos, 50% mercado). Resolução ANVISA 79/2000: máx 1.500 ppm '
       'FT. Critérios técnicos: mín 1.000 ppm F solúvel em amostra fresca e >=800 ppm F solúvel após 2 anos.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Compare as duas principais formulações de dentifrícios no Brasil: MFP+CaCO₃ vs NaF+SiO₂.',
  'a': 'MFP (Na₂FPO₃) + CaCO₃ (90% no Brasil/SUS, 2–3x mais barato): depende de fosfatases salivares e pode degradar '
       'no calor/tempo. NaF + Sílica (SiO₂): F⁻ livre imediato e alta estabilidade, porém mais caro e incompatível com '
       'cálcio.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Quais são os componentes básicos de um dentifrício e seus percentuais?',
  'a': 'Abrasivos (20–50%), Umectantes/glicerina-sorbitol (20–40%), Água (20–35%), Detergentes/LSS (1–3%), '
       'Ligantes/CMC (1–2%), Flavorizantes (1–2%), Conservantes/parabenos (0,05–0,5%) e Terapêuticos (0,4–1,0%).'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'O que é RDA, qual a dureza da dentina comparada ao esmalte e por que começar a escovar pela oclusal?',
  'a': 'RDA mede abrasividade na dentina (<50 baixo = 31%; 50–100 médio = 49%; >100 alto = 20% do mercado). Dentina é '
       '5–6x menos dura que o esmalte (sílica chega a Mohs 7). Começar pela oclusal foca na área de cárie e dilui a '
       'pasta na saliva.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Qual a prescrição infantil ideal de dentifrício (concentração, quantidade, frequência e supervisão)?',
  'a': '1.000–1.500 ppm F >=2x/dia (até 15 min após refeições); 500 ppm é menos efetivo em lesões ativas. <2 anos: '
       'grão de arroz (~0,1–0,15 g); 2–4 anos: ervilha (~0,3 g); 5–7 anos: transversal no 1º molar; supervisão até ~8 '
       'anos.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Qual a janela crítica da fluorose nos incisivos e qual o limite seguro de Burt (1992)?',
  'a': 'Janela crítica dos incisivos permanentes: 15 a 30 meses (81% do F ingerido aos 1–3 anos vem da pasta; 2–3 anos '
       'ingerem ~48%). Limite de Burt: 0,05–0,07 mg F/kg/dia (~0,9 mg/dia em 15 kg; 1 g de 1.100 ppm gera ~0,5 '
       'mg/escovação).'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'O que é polarização da cárie e quais os principais indicadores de risco infantil?',
  'a': '75–80% das superfícies cariadas estão em 25% das crianças. Riscos: mancha branca, defeitos de esmalte, '
       'biofilme, baixa escolaridade materna, baixa renda, mamadeira >2 anos, amamentação noturna sem higiene, doces '
       '>2x/dia e remédios com sacarose.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Quais as concentrações, faixa etária e protocolo dos bochechos fluoretados?',
  'a': 'NaF 0,05% (225–230 ppm) diário ou NaF 0,2% (900 ppm) semanal/quinzenal (1 min; >=25/ano; copo 5 mL 6–7a, 10 mL '
       '>7a). Teto ANVISA 1.500 ppm; contraindicado <6 anos. Reduz ~27% (mais interproximal). Substituído no SUS nos '
       'anos 1990 pela escovação supervisionada.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Como se usa o gel/espuma fluoretado (12.300 ppm) em moldeira, escova coletiva e protocolo intensivo 4-2-1?',
  'a': 'Redução 19–37%, sem fluorose (2–4x/ano). Moldeira: 2,5 g gel / 1,5 g espuma (1 min reduz tempo/risco vs 4 '
       'min). Escova coletiva: 0,6 g ervilha, 30s/hemiarco (2 min), máx 6/supervisor, cuspir sem enxaguar. Intensivo: '
       '4 sem -> 2x mês 2 -> 1x mês 3.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Quais as indicações e protocolo do verniz fluoretado (22.600 ppm F / 2,26%)?',
  'a': 'Redução 38–46%; única APF indicada para <6 anos. Indicações: alto risco, manchas brancas ativas, '
       'hipersensibilidade, ortodontia, fissuras. Técnica: escovação, secagem + isolamento relativo, microbrush, '
       'contato com saliva, dieta macia e não escovar >=4h.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Quais são os valores de DPT, DST e DCL na toxicidade aguda do flúor e seus sintomas?',
  'a': 'DPT (Dose Provavelmente Tóxica) = 5 mg F/kg; DST (Dose Seguramente Tolerada) = 8–16 mg F/kg; DCL (Dose '
       'Certamente Letal) = 32–64 mg F/kg. Sintomas agudos: dor abdominal, náusea, vômito e sialorreia.'},
 {'cat': 2,
  'theme': 'Dentifrícios, APF e Toxicidade',
  'themeKey': 'topico',
  'q': 'Quais volumes de gel, verniz, dentifrício e bochecho atingem a DPT em criança de 10 kg (1 ano) vs 20 kg (5 '
       'anos)?',
  'a': '10 kg (DPT 50 mg) / 20 kg (DPT 100 mg): Verniz 22.600 ppm = 2 mL / 4 mL; Gel 12.300 ppm = 4 mL / 8 mL; Pasta '
       '1.000 ppm = 50 g / 100 g; Bochecho 0,2% = 55 mL / 110 mL; Bochecho 0,05% = 215 mL / 430 mL.'}]

