# -*- coding: utf-8 -*-
"""
35 questões padrão da Categoria 2 (Prova 4): Dentifrícios, Fluorterapia Tópica Profissional e Toxicidade
"""

QUESTIONS_P4_CAT2 = [{'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Por que a escovação com dentifrícios fluoretados é considerada o meio mais racional de utilização do flúor '
          'na prevenção da cárie dentária?',
  'options': ['Porque possui concentração acima de 22.600 ppm F suficiente para uma única aplicação anual.',
              'Porque substitui completamente a necessidade de água fluoretada e redução do consumo de açúcar.',
              'Porque associa a desorganização mecânica do biofilme ao aumento frequente de flúor na boca.',
              'Porque impede permanentemente a adesão da película adquirida de glicoproteínas ao esmalte.'],
  'answer': 2,
  'target': 'dentifricio_mecanismo',
  'hint': 'Combina efeito mecânico da escova com entrega química diária de íons flúor.',
  'explanation': 'O dentifrício fluoretado é o meio mais racional porque alia a remoção mecânica diária do biofilme '
                 'dental à elevação da concentração de flúor na cavidade bucal sempre que os dentes são escovados.',
  'wrongReasons': ['Dentifrícios convencionais têm 1.000 a 1.500 ppm F (22.600 ppm é o verniz) e exigem uso diário.',
                   'Não substitui a redução na frequência de açúcar nem anula o papel coletivo da água fluoretada em '
                   'países desiguais.',
                   None,
                   'A película adquirida forma-se constantemente e tem papel protetor fisiológico.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Segundo os critérios técnicos da FDI e de Jaime Cury para regulamentação de dentifrícios fluoretados no '
          'Brasil, quais teores devem ser exigidos do fabricante?',
  'options': ['Máximo de 500 ppm FT, mínimo de 400 ppm F solúvel fresco e 200 ppm após 2 anos.',
              'Máximo de 1.000 ppm FT, mínimo de 800 ppm F solúvel fresco e 500 ppm após 1 ano.',
              'Máximo de 2.500 ppm FT, mínimo de 1.500 ppm F solúvel fresco e 1.000 ppm após 5 anos.',
              'Máximo de 1.500 ppm FT, mínimo de 1.000 ppm F solúvel fresco e 800 ppm após 2 anos.'],
  'answer': 3,
  'target': 'dentifricio_mecanismo',
  'hint': 'ANVISA fixa teto em 1.500 ppm F e eficácia clínica exige mínimo de 1.000 ppm solúvel na amostra fresca.',
  'explanation': 'A proposta técnica exige máximo de 1.500 ppm de fluoreto total (FT), pelo menos 1.000 ppm de '
                 'fluoreto solúvel (FST) em amostra recém-fabricada e manutenção de ao menos 800 ppm de F solúvel após '
                 '2 anos.',
  'wrongReasons': ['Concentrações de 500 ppm são menos efetivas no controle de lesões ativas de cárie.',
                   '1.000 ppm é o piso mínimo de flúor solúvel na amostra fresca, não o máximo permitido.',
                   'A Resolução ANVISA 79/2000 fixa o teto comercial comum em 1.500 ppm F, não 2.500 ppm.',
                   None]},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Em que ano ocorreu a primeira regulamentação sobre dentifrício fluoretado no Brasil, coincidindo com a '
          'fluoretação do produto líder de mercado (Kolynos, 50% das vendas)?',
  'options': ['Em 1989, após período com apenas 25% do mercado fluoretado.',
              'Em 1974, durante a aprovação da Lei Federal de fluoretação das águas.',
              'Em 1953, junto com o início da fluoretação das águas em Baixo Guandu.',
              'Em 2004, com o lançamento nacional da política Brasil Sorridente.'],
  'answer': 0,
  'target': 'dentifricio_mecanismo',
  'hint': 'Até 1988 apenas um quarto dos cremes dentais no Brasil continha flúor.',
  'explanation': 'Até 1988, somente 25% dos dentifrícios no Brasil eram fluoretados. Em 1989 surgiu a primeira '
                 'regulamentação nacional e a Kolynos (responsável por 50% das vendas) passou a conter flúor, marcando '
                 'a transição epidemiológica.',
  'wrongReasons': [None,
                   'Em 1974 apenas cerca de um quarto ou menos dos dentifrícios no país era fluoretado.',
                   '1953 foi o início da fluoretação das águas no Brasil (Baixo Guandu/ES).',
                   'A Resolução ANVISA 79 é de 2000 e o Brasil Sorridente de 2004, posteriores ao marco de 1989.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Qual combinação de sal de flúor e agente abrasivo está presente em cerca de 90% dos dentifrícios '
          'comercializados no Brasil e distribuídos pelo SUS?',
  'options': ['Fluoreto de sódio (NaF) combinado com carbonato de cálcio (CaCO₃).',
              'Monofluorfosfato de sódio (Na₂FPO₃ / MFP) com carbonato de cálcio (CaCO₃).',
              'Fluoreto estanhoso (SnF₂) combinado com sílica hidratada (SiO₂).',
              'Fluoreto de amina (F-Am) combinado com pirofosfato de cálcio.'],
  'answer': 1,
  'target': 'mfp_vs_naf',
  'hint': 'Essa dupla custa de 2 a 3 vezes menos que as formulações com sílica hidratada.',
  'explanation': 'Cerca de 90% da população brasileira usa dentifrícios com monofluorfosfato de sódio (Na₂FPO₃) e '
                 'carbonato de cálcio (CaCO₃), pois o MFP é compatível com o CaCO₃ (abrasivo barato) e custa 2 a 3 '
                 'vezes menos que fórmulas com sílica.',
  'wrongReasons': ['NaF é quimicamente incompatível com CaCO₃ pois o íon livre reage imediatamente formando CaF₂ '
                   'insolúvel no tubo.',
                   None,
                   'Fórmulas com sílica hidratada e outros sais custam 2 a 3 vezes mais e representam menor parcela do '
                   'mercado.',
                   'Fluoreto de amina não compõe os 90% populares distribuídos pelo SUS no Brasil.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Por que não se pode formular um dentifrício utilizando Fluoreto de Sódio (NaF) associado ao Carbonato de '
          'Cálcio (CaCO₃) como abrasivo?',
  'options': ['Porque o NaF sofre degradação térmica imediata abaixo de 10 ºC na presença de carbonato.',
              'Porque o NaF bloqueia as fosfatases salivares impedindo a limpeza mecânica do abrasivo.',
              'Flúor livre do NaF reage com cálcio formando CaF₂ insolúvel e inativo.',
              'Porque a mistura eleva a dureza do carbonato acima de 7 na escala de Mohs.'],
  'answer': 2,
  'target': 'mfp_vs_naf',
  'hint': 'O NaF já disponibiliza íon F⁻ livre em solução aquosa dentro da pasta.',
  'explanation': 'Como o NaF dissocia-se liberando F⁻ livre, na presença de cálcio (CaCO₃) ocorre reação imediata '
                 'dentro do tubo formando fluoreto de cálcio (CaF₂) insolúvel e inativo. Por isso o NaF exige sílica '
                 'hidratada (SiO₂).',
  'wrongReasons': ['O problema é a precipitação química com o cálcio, não degradação pelo frio.',
                   'Quem depende de fosfatases salivares é o MFP (Na₂FPO₃), não o NaF.',
                   None,
                   'A dureza Mohs até 7 refere-se à sílica hidratada, não ao carbonato de cálcio misturado com NaF.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Sobre a biodisponibilidade do flúor durante a escovação com dentifrício à base de Monofluorfosfato de Sódio '
          '(MFP / Na₂FPO₃), é correto afirmar que:',
  'options': ['O composto não libera flúor na cavidade bucal, agindo apenas por abrasão física do esmalte.',
              'O íon flúor encontra-se totalmente livre e ionizado antes mesmo do contato com a saliva.',
              'O MFP possui estabilidade infinita mesmo sob altas temperaturas tropicais sem perder flúor solúvel.',
              'O flúor está ligado covalentemente ao fosfato e é liberado na boca por enzimas salivares (fosfatases).'],
  'answer': 3,
  'target': 'mfp_vs_naf',
  'hint': 'Sua disponibilidade imediata é ligeiramente mais lenta que a do NaF justamente por depender de hidrólise '
          'enzimática.',
  'explanation': 'No MFP, o flúor está ligado covalentemente ao fosfato e precisa ser hidrolisado por fosfatases '
                 'salivares na boca. Além disso, calor ou armazenamento prolongado podem romper a ligação dentro do '
                 'tubo, reagindo com o cálcio.',
  'wrongReasons': ['O MFP libera íon flúor ativo na cavidade bucal pela ação de fosfatases.',
                   'A liberação imediata de íon livre caracteriza o NaF, não o MFP.',
                   'O armazenamento prolongado em altas temperaturas rompe a ligação do MFP com o fosfato, reduzindo o '
                   'flúor ativo.',
                   None]},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Na composição básica de um dentifrício comercial, quais grupos de componentes ocupam as maiores proporções '
          'percentuais (20% a 50% e 20% a 40%)?',
  'options': ['Abrasivos (20–50%) e umectantes (20–40%).',
              'Detergentes (20–50%) e conservantes (20–40%).',
              'Flavorizantes (20–50%) e ligantes/espessantes (20–40%).',
              'Agentes terapêuticos (20–50%) e corantes (20–40%).'],
  'answer': 0,
  'target': 'abrasivos_rda',
  'hint': 'Um grupo limpa e pole a superfície dental; o outro impede que a pasta endureça e resseque.',
  'explanation': 'Os abrasivos constituem 20% a 50% (limpeza e polimento) e os umectantes (glicerina, sorbitol) '
                 'representam 20% a 40% (evitam que o creme dental seque), além de 20% a 35% de água.',
  'wrongReasons': [None,
                   'Detergentes ocupam apenas 1–3% e conservantes cerca de 0,05–0,5%.',
                   'Flavorizantes (1–2%) e ligantes como carboximetilcelulose (1–2%) são componentes minoritários.',
                   'Agentes preventivo-terapêuticos ficam entre 0,4–1,0% na formulação básica.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Em um estudo clínico em que voluntários escovaram os dentes com dentifrícios experimentais sem nenhum '
          'agente abrasivo, 81% desistiram em 3 meses. Qual foi o motivo relatado?',
  'options': ['Sensibilidade dentinária aguda causada pela acidez da glicerina pura.',
              'Manchamento dos dentes pela pigmentação da película adquirida.',
              'Ressecamento completo da pasta dentro da embalagem antes de 30 dias.',
              'Ulcerações gengivais provocadas pelo excesso de lauril sulfato de sódio.'],
  'answer': 1,
  'target': 'abrasivos_rda',
  'hint': 'A película adquirida não sai na escovação sem abrasivos e acumula pigmentos da dieta.',
  'explanation': 'Sem abrasivo, os pigmentos se acumulam na película adquirida (que se embrenha entre os prismas). '
                 'Após 3 meses, 81% desistiram alegando dentes manchados, comprovando que abrasivos são indispensáveis '
                 'para limpeza e estética.',
  'wrongReasons': ['Não houve relato de sensibilidade por glicerina; a queixa foi estética por manchamento.',
                   None,
                   'Quem evita ressecamento da pasta no tubo são os umectantes, não os abrasivos.',
                   'A desistência de 81% ocorreu especificamente pelo manchamento dentário pela falta de polimento.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Sobre a dureza dos abrasivos, a abrasividade em relação à dentina (RDA) e os cuidados em pacientes com '
          'exposição radicular, assinale a alternativa correta:',
  'options': ['A dentina é 5 a 6 vezes mais dura que o esmalte, tolerando bem dentifrícios com RDA > 100.',
              'No mercado brasileiro, 80% dos dentifrícios têm RDA alto (>100) para máximo clareamento.',
              'A sílica hidratada chega a dureza Mohs 7 (acima do esmalte, ~5), exigindo cautela na dentina.',
              'Iniciar a escovação pela face vestibular dos incisivos dilui o abrasivo e protege a oclusal.'],
  'answer': 2,
  'target': 'abrasivos_rda',
  'hint': 'Pacientes com exposição radicular devem evitar alta abrasividade porque a dentina desgasta muito mais '
          'fácil.',
  'explanation': 'O esmalte tem dureza Mohs ~5 e alguns abrasivos como sílica chegam a 7. Como a dentina é 5 a 6 vezes '
                 'menos dura que o esmalte, pacientes com exposição radicular devem evitar pastas muito abrasivas (RDA '
                 '>100 = 20% do mercado; <50 = 31%; 50–100 = 49%).',
  'wrongReasons': ['A dentina é 5 a 6 vezes MENOS dura que o esmalte, sofrendo desgaste rápido com RDA alto.',
                   'Apenas 20% dos 100 dentifrícios brasileiros avaliados tinham RDA >100 (49% médio, 31% baixo).',
                   None,
                   'A recomendação clínica é iniciar pela superfície OCLUSAL (maior risco de cárie), permitindo '
                   'diluição salivar antes das áreas cervicais.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Nos dentifrícios comerciais, qual é respectivamente a função dos detergentes (como lauril sulfato de sódio, '
          '1–3%) e dos aglutinantes/ligantes (como carboximetilcelulose, ~2%)?',
  'options': ['Detergentes evitam ressecamento; aglutinantes conferem sabor mentolado.',
              'Detergentes polimerizam glucanos; aglutinantes clareiam manchas intrínsecas.',
              'Detergentes inibem fungos no tubo; aglutinantes removem cálculos subgengivais.',
              'Detergentes reduzem tensão superficial; aglutinantes evitam separação sólido-líquido.'],
  'answer': 3,
  'target': 'abrasivos_rda',
  'hint': 'Pense na espuma/umectação superficial versus a estabilidade homogênea da pasta no tubo.',
  'explanation': 'Detergentes (1–3%) diminuem a tensão superficial facilitando a limpeza; já os '
                 'aglutinantes/espessantes (~1–2%, ex: carboximetilcelulose) evitam a separação entre os componentes '
                 'sólidos e líquidos da pasta.',
  'wrongReasons': ['Evitar ressecamento é função dos umectantes; dar sabor cabe aos flavorizantes e edulcorantes.',
                   'Nenhum desses excipientes polimeriza glucanos ou clareia manchas intrínsecas.',
                   'Evitar proliferação de microrganismos e fungos é papel dos conservantes (parabenos, benzoatos).',
                   None]},
 {'cat': 2,
  'sub': 'dentifricios_clinica',
  'pool': 'all',
  'text': 'Considerando as evidências sobre eficácia anticárie e risco de fluorose, qual recomendação de concentração '
          'e quantidade de dentifrício se aplica a crianças menores de 2 anos?',
  'options': ['Dentifrício 1.000–1.500 ppm F na dose de um grão de arroz (~0,1–0,15 g).',
              'Dentifrício de 500 ppm F na quantidade equivalente a um grão de ervilha (0,3 g).',
              'Dentifrício sem flúor (0 ppm) aplicado em toda a extensão da escova (1,0 g).',
              'Dentifrício de 2.500 ppm F aplicado apenas uma vez por semana antes de dormir.'],
  'answer': 0,
  'target': 'prescricao_infantil',
  'hint': 'Controla-se a QUANTIDADE na escova (grão de arroz), mantendo a concentração eficaz (1.000–1.500 ppm) '
          '2x/dia.',
  'explanation': 'Recomenda-se dentifrício com 1.000 a 1.500 ppm F para todas as idades, pelo menos 2x/dia. Para '
                 'crianças menores de 2 anos, limita-se a quantidade ao equivalente a um grão de arroz cru (~0,1–0,15 '
                 'g).',
  'wrongReasons': [None,
                   'Pastas de 500 ppm mostraram-se menos efetivas em crianças com lesões ativas (Lima et al.).',
                   'Não se deve generalizar pasta sem flúor para todas as crianças, pois perde a proteção anticárie.',
                   'Concentração de 2.500 ppm não é recomendada rotineiramente para menores de 2 anos.']},
 {'cat': 2,
  'sub': 'dentifricios_clinica',
  'pool': 'all',
  'text': 'O estudo clínico randomizado de Lima et al. avaliou dentifrícios de baixa concentração de flúor (500 ppm F) '
          'em crianças com atividade de cárie. Qual foi a principal conclusão prática?',
  'options': ['Pastas de 500 ppm eliminam todo risco de fluorose mesmo quando a criança engole o tubo.',
              'Pastas de 500 ppm foram menos efetivas que as de 1.100 ppm F no controle das lesões ativas.',
              'Pastas de 500 ppm superaram as de 1.100 ppm na paralisação de manchas brancas cavitadas.',
              'Pastas de 500 ppm liberam mais flúor salivar devido à ausência de carbonato de cálcio.'],
  'answer': 1,
  'target': 'prescricao_infantil',
  'hint': 'Além de menos eficaz em lesões ativas, se a quantidade não for controlada a dose de flúor ingerida continua '
          'excessiva.',
  'explanation': 'Lima et al. mostraram que dentifrícios com 500 ppm F foram menos efetivos que os de 1.100 ppm F no '
                 'controle da progressão de cárie em crianças com lesões ativas — e sem controle de quantidade também '
                 'expõem a excesso de flúor.',
  'wrongReasons': ['Se a quantidade colocada na escova não for controlada, mesmo com 500 ppm F a dose ingerida pode '
                   'ser excessiva.',
                   None,
                   'O desempenho de 500 ppm foi inferior ao de 1.100 ppm em crianças com atividade de cárie.',
                   'A efetividade inferior decorre da menor concentração biodisponível (<1.000 ppm), não de ausência '
                   'de carbonato.']},
 {'cat': 2,
  'sub': 'dentifricios_clinica',
  'pool': 'all',
  'text': 'Em crianças de 5 a 7 anos de idade, qual técnica e ênfase clínica são recomendadas pelos slides durante a '
          'escovação com dentifrício fluoretado?',
  'options': ['Aplicação longitudinal completa (1 g) na escova sem necessidade de supervisão adulta.',
              'Uso exclusivo de bochechos diários de NaF 0,2% em substituição à escova nessa faixa etária.',
              'Técnica transversal enfatizando a superfície oclusal do primeiro molar permanente em erupção.',
              'Escovação apenas nas faces vestibulares anteriores evitando atingir os molares decíduos.'],
  'answer': 2,
  'target': 'prescricao_infantil',
  'hint': 'O primeiro molar permanente irrompe atrás do 2º molar decíduo em infraoclusão nessa idade.',
  'explanation': 'Entre 5 e 7 anos deve-se dar ênfase à escovação da superfície mastigatória do primeiro molar '
                 'permanente (que aparece atrás do último decíduo) usando a técnica transversal, mantendo supervisão '
                 'dos cuidadores até cerca de 8 anos.',
  'wrongReasons': ['Até os 7-8 anos a criança ainda não tem coordenação motora plena, necessitando supervisão e dose '
                   'controlada.',
                   'Bochechos jamais substituem a escovação mecânica com dentifrício fluoretado.',
                   None,
                   'Os molares em erupção acumulam biofilme em fissuras e exigem escovação específica.']},
 {'cat': 2,
  'sub': 'dentifricios_clinica',
  'pool': 'all',
  'text': 'Qual é a faixa etária considerada mais crítica para o desenvolvimento de fluorose dentária nos incisivos '
          'permanentes e qual fração da ingestão diária de flúor em crianças brasileiras de 1–3 anos provém do '
          'dentifrício?',
  'options': ['6 a 8 anos; cerca de 15% vem do dentifrício.',
              '9 a 12 anos; cerca de 48% vem de bochechos escolares.',
              '0 a 6 meses; cerca de 95% vem do leite materno.',
              '15 a 30 meses; cerca de 81% vem do dentifrício.'],
  'answer': 3,
  'target': 'prescricao_infantil',
  'hint': 'Evans & Stamm (1991) e Buzalaf et al. (2007): período de transição para maturação do esmalte dos incisivos.',
  'explanation': 'A janela crítica para fluorose nos incisivos permanentes ocorre entre 15 e 30 meses (fase de '
                 'maturação do esmalte). Estudo brasileiro (Buzalaf et al., 2007) mostrou que 81% da ingestão diária '
                 'de flúor em crianças de 1 a 3 anos vem do dentifrício.',
  'wrongReasons': ['Aos 6–8 anos as coroas dos incisivos permanentes já estão mineralizadas e em erupção.',
                   'Aos 9–12 anos a calcificação dos incisivos já encerrou há anos.',
                   'O pico crítico para os incisivos é entre 15 e 30 meses, e o leite materno tem baixíssimo flúor.',
                   None]},
 {'cat': 2,
  'sub': 'dentifricios_clinica',
  'pool': 'all',
  'text': 'De acordo com Burt (1992), qual é o limite máximo diário seguro de ingestão de flúor para evitar fluorose '
          'esteticamente relevante, e quanto uma criança de 2–3 anos ingere por escovação quando usa 1 g de pasta de '
          '1.100 ppm?',
  'options': ['Limite de 0,05 a 0,07 mg F/kg/dia; ingere cerca de 48% (0,5 mg por escovação).',
              'Limite de 0,5 a 0,7 mg F/kg/dia; ingere cerca de 5% (0,05 mg por escovação).',
              'Limite de 5,0 mg F/kg/dia; ingere cerca de 81% (0,9 mg por escovação).',
              'Limite de 0,15 mg F/kg/dia; ingere cerca de 10% (0,1 mg por escovação).'],
  'answer': 0,
  'target': 'prescricao_infantil',
  'hint': 'Em uma criança de 15 kg, o limite diário é ~0,9 mg; colocando 1 g longitudinal na escova, metade de um '
          'único dia já vai em uma escovação.',
  'explanation': 'O limite de risco crônico de Burt (1992) é de 0,05 a 0,07 mg F/kg/dia (0,9 mg/dia para 15 kg). Como '
                 'crianças de 2–3 anos ingerem ~48% do dentifrício, 1 g de pasta 1.100 ppm (1,1 mg F) resulta em ~0,5 '
                 'mg ingerido em uma única escovação.',
  'wrongReasons': [None,
                   '0,5 mg F/kg seria 10 vezes acima do limite de Burt (que é 0,05–0,07 mg F/kg/dia).',
                   '5,0 mg F/kg é a Dose Provavelmente Tóxica (DPT) aguda, não o limite crônico de fluorose.',
                   '10% é a ingestão máxima de bochecho em crianças >=6 anos, não de dentifrício em crianças de 2–3 '
                   'anos.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': "O fenômeno epidemiológico da 'polarização da cárie' orienta o uso eficiente da fluorterapia profissional. "
          'Quais percentuais ilustram essa distribuição concentrada?',
  'options': ['Cerca de 25% das superfícies cariadas concentram-se em 80% das crianças.',
              'Cerca de 75% a 80% das superfícies cariadas concentram-se em 25% das crianças.',
              'Exatamente 50% das lesões ocorrem em 50% da população escolar urbana.',
              'Apenas 5% das lesões ocorrem em crianças de baixa renda ou zona rural.'],
  'answer': 1,
  'target': 'fatores_risco_carie',
  'hint': 'Uma minoria de sujeitos concentra a grande maioria da carga de doença.',
  'explanation': 'Os slides mostram que cerca de 75% a 80% das superfícies dentárias cariadas concentram-se em apenas '
                 '25% das crianças. Apesar disso, a polarização não justifica interromper medidas populacionais '
                 'universais como escovação supervisionada.',
  'wrongReasons': ['Inverte a lógica da polarização: poucos indivíduos acumulam a maior parte das lesões.',
                   None,
                   'Distribuição 50/50 representaria ausência de polarização.',
                   'Na verdade, menor renda familiar e menor escolaridade materna associam-se a maior ocorrência de '
                   'cárie precoce.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Dentre os componentes ambientais e biológicos estudados como fatores de risco para a cárie precoce na '
          'infância, qual fator familiar apresenta uma das associações mais significativas com ocorrência e '
          'severidade?',
  'options': ['A preferência por escovas de cerdas extra-macias em comparação às macias.',
              'O número de irmãos mais novos nascidos no mesmo semestre.',
              'O nível de escolaridade dos principais cuidadores, especialmente da mãe.',
              'O consumo exclusivo de água fluoretada na faixa de 0,65 ppm F.'],
  'answer': 2,
  'target': 'fatores_risco_carie',
  'hint': 'Combine esse dado ambiental com renda familiar e acesso precoce não motivado por dor.',
  'explanation': 'O nível de escolaridade dos principais cuidadores — especialmente da mãe — representa um dos fatores '
                 'ambientais mais significativos associados à ocorrência e severidade da cárie precoce, ao lado de '
                 'menor renda e acesso tardio.',
  'wrongReasons': ['Escovas macias são recomendadas e não constituem fator de risco de cárie.',
                   'Esse não é apontado como o principal fator ambiental determinante nos slides.',
                   None,
                   'Água fluoretada a 0,65 ppm é fator protetor, não de risco.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Por que algumas doenças crônicas infantis e medicamentos de uso contínuo (como fármacos para TDAH, '
          'anti-histamínicos, broncodilatadores e expectorantes) elevam o risco de cárie?',
  'options': ['Porque eliminam os estreptococos pioneiros deixando apenas S. salivarius na saliva.',
              'Porque contêm mais de 1.500 ppm de flúor inativando a película adquirida.',
              'Porque aumentam o pH salivar acima de 9,0 precipitando cálculo sobre as fóssulas.',
              'Reduzem o fluxo salivar e frequentemente contêm sacarose como excipiente.'],
  'answer': 3,
  'target': 'fatores_risco_carie',
  'hint': 'Observe nos slides a lista de excipientes de xarope infantil (sacarose) e o efeito sobre a saliva.',
  'explanation': 'Fármacos para TDAH, anti-histamínicos, expectorantes e broncodilatadores podem diminuir o fluxo '
                 'salivar (reduzindo a proteção natural), e xaropes pediátricos frequentemente contêm sacarose usada à '
                 'noite sem higiene posterior.',
  'wrongReasons': ['Essas medicações não eliminam seletivamente estreptococos pioneiros para proteger ou prejudicar.',
                   'Esses fármacos não contêm 1.500 ppm de flúor.',
                   'A diminuição do fluxo salivar reduz a capacidade tampão, facilitando quedas de pH, não '
                   'alcalinização.',
                   None]},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Em termos comportamentais, quais práticas alimentares e de higiene destacam-se nos slides como fortes '
          'fatores de risco para cárie precoce severa em crianças?',
  'options': ['Uso de mamadeira por mais de 2 anos, amamentação noturna sem higiene e doces >2x/dia.',
              'Amamentação exclusiva até 6 meses e escovação supervisionada até os 8 anos.',
              'Introdução tardia do açúcar após os 3 anos e consumo de frutas inteiras nas refeições.',
              'Escovação logo após as principais refeições com dentifrício de 1.100 ppm F.'],
  'answer': 0,
  'target': 'fatores_risco_carie',
  'hint': 'Combine os achados de Kato et al. (2015), Ozen et al. (2016) e Nunes et al. (2014).',
  'explanation': 'Casos mais severos associam-se a mamadeira por >2 anos, amamentação noturna em livre demanda sem '
                 'higienização posterior, consumo de doces entre refeições acima de 2x/dia e ausência de supervisão '
                 'antes dos 8 anos.',
  'wrongReasons': [None,
                   'Supervisão até os 8 anos e dieta equilibrada são fatores protetores, não de risco.',
                   'A introdução tardia de açúcar reduz o risco de cárie precoce.',
                   'Escovar após as refeições com 1.100 ppm é medida preventiva eficaz.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Quais são as duas soluções recomendadas para bochechos fluoretados conforme sua periodicidade (diária vs '
          'semanal/quinzenal)?',
  'options': ['NaF 0,2% (230 ppm F) diário; NaF 0,05% (900 ppm F) semanal ou quinzenal.',
              'NaF 0,05% (225–230 ppm F) diário; NaF 0,2% (900 ppm F) semanal ou quinzenal.',
              'NaF 1,23% (1.500 ppm F) diário; NaF 2,26% (12.300 ppm F) semanal.',
              'NaF 0,5% (500 ppm F) diário; NaF 5,0% (22.600 ppm F) mensal.'],
  'answer': 1,
  'target': 'bochechos_fluoretados',
  'hint': 'Baixa potência (0,05%) = diário; alta potência (0,2%) = semanal ou quinzenal.',
  'explanation': 'As soluções preconizadas são fluoreto de sódio (NaF) a 0,05% (225–230 ppm F, baixa potência) para '
                 'bochechos diários e NaF a 0,2% (900 ppm F, alta potência) para bochechos semanais ou quinzenais.',
  'wrongReasons': ['As concentrações percentuais e em ppm estão trocadas entre diário e semanal.',
                   None,
                   '1,23% (12.300 ppm) é gel profissional e 2,26% (22.600 ppm) é verniz, ambos impróprios para '
                   'bochecho.',
                   'O limite máximo permitido pela ANVISA para enxaguatórios bucais é 1.500 ppm F.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Segundo a norma da ANVISA (2021) para enxaguatórios bucais fluoretados no Brasil, qual é o limite máximo de '
          'flúor e para qual faixa etária o uso NÃO é recomendado?',
  'options': ['Limite de 500 ppm F; não recomendado para menores de 2 anos.',
              'Limite de 2.260 ppm F; não recomendado para menores de 12 anos.',
              'Limite de 1.500 ppm F; não recomendado para menores de 6 anos.',
              'Limite de 900 ppm F; não recomendado para maiores de 60 anos.'],
  'answer': 2,
  'target': 'bochechos_fluoretados',
  'hint': 'Crianças de 3 a 5 anos ingerem 10% a 20% da solução, enquanto a partir dos 6 anos ingerem no máximo 10%.',
  'explanation': 'A ANVISA determina o teto de 1.500 ppm F para enxaguatórios bucais e sua não recomendação para '
                 'crianças menores de 6 anos devido ao risco de deglutição e intoxicação aguda e/ou crônica.',
  'wrongReasons': ['O limite regulatório para enxaguatórios é 1.500 ppm F, e a restrição estende-se até menores de 6 '
                   'anos.',
                   '2.260 ppm ultrapassa o teto de 1.500 ppm da ANVISA.',
                   None,
                   'Não há contraindicação etária para idosos, mas sim para menores de 6 anos pelo reflexo de '
                   'deglutição.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Nos programas coletivos em escolares com bochechos semanais de NaF 0,2%, qual é o protocolo operacional '
          'correto quanto à duração, frequência anual mínima e volume no copo descartável?',
  'options': ['Duração de 30 segundos, mínimo de 10 vezes/ano, copo com 20 mL para todas as idades.',
              'Duração de 2 minutos, mínimo de 50 vezes/ano, exigindo aplicação exclusiva por cirurgião-dentista.',
              'Duração de 4 minutos, máximo de 4 vezes/ano, copo com 15 mL para menores de 6 anos.',
              'Duração de 1 minuto, mínimo de 25 vezes/ano, copo com 5 mL (6–7 anos) ou 10 mL (>7 anos).'],
  'answer': 3,
  'target': 'bochechos_fluoretados',
  'hint': 'Além disso, não exige profissional especializado (apenas capacitado) e pode usar técnica do copo ou da '
          'almotolia.',
  'explanation': 'O protocolo semanal coletivo exige duração de 1 minuto, mínimo de 25 aplicações/ano, e na técnica do '
                 'copo usa 5 mL (6 e 7 anos) ou 10 mL (>7 anos). Crianças >=6 anos ingerem no máximo 10% da solução.',
  'wrongReasons': ['O mínimo anual é de 25 aplicações de 1 minuto (não 10 de 30s) e o volume é 5 ou 10 mL.',
                   'Não requer profissional especializado para aplicação, apenas pessoal capacitado.',
                   'É contraindicado para menores de 6 anos e não dura 4 minutos.',
                   None]},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Sobre a efetividade dos enxaguatórios fluoretados e sua evolução histórica nas políticas públicas '
          'brasileiras do SUS nos anos 1990, assinale a alternativa correta:',
  'options': ['Reduzem ~27% (mais interproximal); substituídos nos anos 1990 por escovação no SUS.',
              'Reduzem 85% das cáries oclusais e permanecem até hoje como único método escolar do SUS.',
              'Foram banidos pela ANVISA porque o bochecho semanal mostrou efetividade 50% inferior ao diário.',
              'Possuem redução idêntica de 5% em todas as faces dentárias, sem destaque nas faces proximais.'],
  'answer': 0,
  'target': 'bochechos_fluoretados',
  'hint': 'Revisão de 37 ensaios clínicos (15.813 crianças) apontou 27% de redução; Frazão (2022) descreveu a '
          'transição no SUS.',
  'explanation': 'Bochechos reduzem em média 27% das superfícies cariadas/perdidas/obturadas, com maior impacto nas '
                 'interproximais. Nos anos 1990, programas do SUS substituíram gradualmente bochechos pela escovação '
                 'supervisionada com dentifrício fluoretado.',
  'wrongReasons': [None,
                   'Não reduzem 85% das oclusais e foram substituídos nos anos 1990 pela escovação supervisionada.',
                   'O bochecho semanal tem efetividade próxima ao diário (sem diferença significativa), sendo mais '
                   'seguro e prático.',
                   'As superfícies interproximais têm justamente a maior redução relativa com o uso de bochechos.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Sobre o gel e a espuma fluoretados (1,23% — 12.300 ppm F), qual é a redução de cárie observada em revisões '
          'sistemáticas (Marinho et al., 2003) e por que não geram risco de fluorose dentária?',
  'options': ['Redução de 70% a 80%; não geram fluorose porque não são absorvidos pelo trato gastrointestinal.',
              'Redução de 19% a 37%; não geram fluorose porque a frequência de exposição é baixa (2–4x/ano).',
              'Redução de 5% a 10%; não geram fluorose porque possuem pH neutro acima de 7,5.',
              'Redução de 38% a 46%; não geram fluorose porque são indicados apenas para adultos acima de 18 anos.'],
  'answer': 1,
  'target': 'gel_espuma_apf',
  'hint': 'Embora a concentração seja altíssima (12.300 ppm), o número de exposições no ano é pequeno.',
  'explanation': 'Revisão sistemática (Marinho et al., 2003) aponta redução de 19% a 37% no uso individual de gel '
                 'fluoretado (2–4x/ano em programas coletivos). Não há risco de fluorose crônica porque, apesar da '
                 'alta concentração, a frequência é baixa.',
  'wrongReasons': ['Se ingerido em excesso, o gel pode causar toxicidade aguda (DPT), logo há absorção '
                   'gastrointestinal caso deglutido.',
                   None,
                   'A redução é de 19% a 37% e o gel acidulado (FFA) tem pH ácido para formar mais CaF₂.',
                   '38% a 46% corresponde ao verniz fluoretado, e o gel é amplamente usado em escolares.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Na aplicação profissional em moldeiras, qual é a quantidade recomendada de gel e de espuma, e qual a '
          'vantagem dos géis de 1 minuto em relação aos géis de 4 minutos?',
  'options': ['0,5 g de gel / 0,5 g de espuma; gel de 1 min elimina a necessidade de sugar ou cuspir.',
              '5,0 g de gel / 5,0 g de espuma; gel de 1 min forma o triplo de fluorapatita permanente.',
              '2,5 g de gel / 1,5 g de espuma; gel de 1 min reduz tempo na cadeira e risco de intoxicação.',
              '10,0 g de gel / 4,0 g de espuma; gel de 1 min pode ser deglutido com segurança em bebês.'],
  'answer': 2,
  'target': 'gel_espuma_apf',
  'hint': 'Peixoto & Silva (1992): menos tempo de cadeira facilita programas públicos e diminui ingestão.',
  'explanation': 'Na moldeira indica-se ~2,5 g de gel e ~1,5 g de espuma (na escova ~0,6 g). O gel de 1 minuto reduz o '
                 'tempo de cadeira e o risco de intoxicação por deglutição em relação ao de 4 minutos.',
  'wrongReasons': ['Mesmo com o gel de 1 minuto, o paciente precisa cuspir vigorosamente (e usar sugador em '
                   'consultório).',
                   '5,0 g por moldeira excede muito a dose indicada e eleva risco de ingestão.',
                   None,
                   'Géis não devem ser usados em bebês ou crianças que não sabem cuspir.']},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Na estratégia de fluorterapia intensiva com gel para reversão de risco de cárie, qual esquema sequencial de '
          'frequência é preconizado nos três primeiros meses?',
  'options': ['1 semana no 1º mês, 2 semanas no 2º mês e 4 semanas consecutivas no 3º mês.',
              'Uma aplicação trimestral única combinada com bochecho diário de NaF 1,23%.',
              'Aplicação diária durante 15 dias seguidos, repetida semestralmente sem redução.',
              '4 semanas consecutivas no 1º mês, reduzindo para 2 vezes no 2º mês e 1 vez no 3º mês.'],
  'answer': 3,
  'target': 'gel_espuma_apf',
  'hint': 'Começa intensivo (4 semanas seguidas) e vai espaçando conforme o controle do risco (4 -> 2 -> 1).',
  'explanation': 'Na fluorterapia intensiva para reversão de risco, recomenda-se aplicar durante 4 semanas '
                 'consecutivas, reduzindo gradativamente para 2 vezes no mês seguinte e 1 vez no terceiro mês '
                 '(flexibilizando conforme reclassificação).',
  'wrongReasons': ['A sequência está invertida: o protocolo vai reduzindo gradualmente a frequência, não aumentando.',
                   'Não existe bochecho diário a 1,23% (essa é a concentração do gel profissional).',
                   'Não se faz gel profissional de 12.300 ppm diariamente por 15 dias.',
                   None]},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Sobre a técnica de aplicação coletiva de gel fluoretado com escova dentária em escolares, qual procedimento '
          'operacional está correto?',
  'options': ['Só quem sabe cuspir: ervilha (0,6 g), 2 min total, sem enxaguar, máx 6/supervisor.',
              'Aplicar em crianças de 2 a 4 anos, enxaguar com bastante água após 1 minuto e reunir 20 alunos por '
              'supervisor.',
              'Colocar gel em toda a extensão das cerdas (2,5 g), escovar por 4 minutos e orientar deglutição da '
              'espuma residual.',
              'Realizar a aplicação antes da escovação de higiene, permitindo que crianças de 3 anos bochechem '
              'depois.'],
  'answer': 0,
  'target': 'gel_espuma_apf',
  'hint': '30 segundos em cada um dos 4 hemiarcos totalizam 2 minutos de exposição, sem enxágue final.',
  'explanation': 'Em ações coletivas com escova, só se aplica em quem consegue expelir tudo; coloca-se um grão de '
                 'ervilha (~0,6 g), fricciona-se 30s por hemiarco (2 min total), cospe-se vigorosamente sem enxaguar, '
                 'com no máximo 6 crianças por supervisor.',
  'wrongReasons': [None,
                   'Crianças de 2–4 anos não têm controle seguro para cuspir gel de 12.300 ppm e nunca se enxágua após '
                   'o procedimento.',
                   '2,5 g é a quantidade para moldeiras (não escova) e jamais se orienta deglutição de gel.',
                   'Deve-se apenas cuspir vigorosamente sem bochechar/enxaguar, e não aplicar gel em crianças de 3 '
                   'anos.']},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'all',
  'text': 'Qual a concentração padrão de flúor na grande maioria dos vernizes fluoretados e qual redução de cárie em '
          'dentes permanentes tem sido relatada em metanálises?',
  'options': ['12.300 ppm F (1,23%); redução de 19% a 37%.',
              '22.600 ppm F (2,26%); redução de 38% a 46%.',
              '1.500 ppm F (0,15%); redução de 27%.',
              '9.000 ppm F (0,90%); redução de 60%.'],
  'answer': 1,
  'target': 'verniz_fluoretado',
  'hint': 'É o produto tópico profissional de maior concentração (2,26% de NaF = 5% NaF total).',
  'explanation': 'A grande maioria dos vernizes contém 22.600 ppm F (2,26% de flúor), promovendo grande formação de '
                 'CaF₂ e alcançando redução de cárie de 38% a 46% em dentes permanentes segundo metanálises.',
  'wrongReasons': ['12.300 ppm F (1,23%) e 19% a 37% de redução referem-se ao gel fluoretado.',
                   None,
                   '1.500 ppm é o teto de dentifrícios/enxaguatórios e 27% é a redução média dos bochechos.',
                   'Esses valores não correspondem aos vernizes fluoretados.']},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'all',
  'text': 'Por que o verniz fluoretado é a ÚNICA forma de aplicação tópica profissional de flúor recomendada para '
          'crianças menores de 6 anos com risco de cárie?',
  'options': ['Porque possui menos flúor que o dentifrício infantil de 500 ppm.',
              'Porque não forma reservatórios de CaF₂, sendo eliminado pela saliva em 5 minutos.',
              'Sua alta adesividade dispensa moldeiras e minimiza deglutição e toxicidade.',
              'Porque exige anestesia tópica prévia impossível de aplicar em crianças maiores.'],
  'answer': 2,
  'target': 'verniz_fluoretado',
  'hint': 'Dispensa moldeira, adere apenas às áreas de risco e usa volume mínimo (~0,5 mL).',
  'explanation': 'O verniz é a única APF indicada para menores de 6 anos porque dispensa moldeiras (conforto e '
                 'aceitação), adere às áreas de maior risco e utiliza volume reduzido (~0,5 mL), minimizando '
                 'deglutição e risco de toxicidade.',
  'wrongReasons': ['Pelo contrário, o verniz tem 22.600 ppm F — mas o volume aplicado e sua adesividade controlam a '
                   'ingestão.',
                   'O verniz forma grande reservatório de CaF₂ que permanece ativo de semanas a até 6 meses.',
                   None,
                   'A aplicação do verniz é indolor, rápida e não envolve anestesia.']},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'all',
  'text': 'Além da Odontopediatria e de pacientes com alto risco de cárie ou xerostomia, quais são indicações clínicas '
          'específicas dos vernizes fluoretados citadas nos slides?',
  'options': ['Apenas prevenção em pacientes adultos com baixo risco e ausência total de biofilme.',
              'Tratamento endodôntico de necrose pulpar, remoção de cálculo subgengival e clareamento interno.',
              'Cimentação definitiva de coroas metálicas e substituição de restaurações extensas de amálgama.',
              'Manchas brancas ativas, hipersensibilidade, ortodontia e fissuras profundas.'],
  'answer': 3,
  'target': 'verniz_fluoretado',
  'hint': 'Atua obliterando túbulos dentinários, paralisando manchas brancas e protegendo ao redor de bráquetes.',
  'explanation': 'Os vernizes são indicados para alto risco, xerostomia, menores de 6 anos, manchas brancas ativas '
                 '(paralisação), hipersensibilidade dentinária (obliteração tubular), usuários de ortodontia (ao redor '
                 'de bráquetes/bandas) e fissuras profundas.',
  'wrongReasons': ['Pacientes de baixo risco não têm indicação de fluorterapia profissional intensiva.',
                   'Verniz não trata necrose pulpar nem remove cálculo subgengival.',
                   'Verniz fluoretado é agente preventivo/terapêutico superficial, não material cimentante nem '
                   'restaurador.',
                   None]},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'all',
  'text': 'No protocolo técnico de aplicação do verniz fluoretado (Curitiba, 2006) e orientações pós-aplicação, quais '
          'cuidados devem ser seguidos?',
  'options': ['Secar, isolar, aplicar microbrush, umedecer com saliva e não escovar por >=4 h.',
              'Aplicar sobre dente úmido de saliva, escovar vigorosamente em 30 min e oferecer alimentos crocantes.',
              'Usar moldeira dupla por 4 minutos, enxaguar com água abundante e restringir líquidos por 24 horas.',
              'Aplicar sempre em jejum pela manhã e proibir alimentação sólida durante os próximos 3 dias.'],
  'answer': 0,
  'target': 'verniz_fluoretado',
  'hint': 'Deve ser feito preferencialmente após as refeições, com dieta macia nas horas seguintes.',
  'explanation': 'Após escovação supervisionada, seca-se e isola-se com gaze/algodão, aplica-se com microbrush e '
                 'pede-se ao paciente para fechar a boca (a saliva fixa a película) antes de remover o isolamento. '
                 'Recomenda-se dieta macia e não escovar por pelo menos 4 horas.',
  'wrongReasons': [None,
                   'Os dentes devem estar secos e isolados na aplicação, e não se deve escovar nem comer alimentos '
                   'duros por >=4 horas.',
                   'Verniz não usa moldeira e não requer restrição de líquidos por 24h.',
                   'Recomenda-se aplicar preferencialmente logo após refeições, e a restrição é de apenas ~4 horas '
                   '(dieta macia).']},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'all',
  'text': 'Sobre a toxicidade aguda do flúor, quais são os valores corretos para Dose Provavelmente Tóxica (DPT), Dose '
          'Seguramente Tolerada (DST) e Dose Certamente Letal (DCL)?',
  'options': ['DPT: 0,05 mg F/kg; DST: 1 a 2 mg F/kg; DCL: 5 mg F/kg.',
              'DPT: 5 mg F/kg; DST: 8 a 16 mg F/kg; DCL: 32 a 64 mg F/kg.',
              'DPT: 10 mg F/kg; DST: 20 a 30 mg F/kg; DCL: 100 mg F/kg.',
              'DPT: 1 mg F/kg; DST: 32 a 64 mg F/kg; DCL: 120 mg F/kg.'],
  'answer': 1,
  'target': 'toxicidade_aguda',
  'hint': 'DPT = 5 mg/kg é o ponto em que surgem dor abdominal, náusea, vômito e sialorreia.',
  'explanation': 'Os parâmetros clássicos de toxicidade aguda são: Dose Provavelmente Tóxica (DPT) = 5 mg F/kg; Dose '
                 'Seguramente Tolerada (DST) = 8 a 16 mg F/kg; e Dose Certamente Letal (DCL) = 32 a 64 mg F/kg.',
  'wrongReasons': ['0,05 mg F/kg corresponde ao limite crônico de Burt para fluorose, e 5 mg F/kg é a DPT, não a DCL.',
                   None,
                   'Valores superestimados em relação aos parâmetros toxicológicos clássicos dos slides.',
                   '32 a 64 mg F/kg corresponde à Dose Certamente Letal (DCL), não à DST.']},
 {'cat': 2,
  'sub': 'verniz_toxicidade',
  'pool': 'all',
  'text': 'Considerando a tabela de toxicidade aguda para uma criança de 1 ano pesando 10 kg, qual volume de gel '
          'profissional (1,23% — 12.300 ppm) e de verniz fluoretado (22.600 ppm) já atinge a DPT (50 mg F)?',
  'options': ['50 mL de gel ou 100 mL de verniz.',
              '25 mL de gel ou 15 mL de verniz.',
              '4 mL de gel ou 2 mL de verniz.',
              '215 mL de gel ou 55 mL de verniz.'],
  'answer': 2,
  'target': 'toxicidade_aguda',
  'hint': 'Para 10 kg (DPT = 50 mg F), note quão pequeno é o volume em produtos de altíssima concentração.',
  'explanation': 'Em uma criança de 10 kg (1 ano), a DPT (5 mg/kg = 50 mg F) é atingida com apenas 4 mL de gel a '
                 '12.300 ppm (e 8 mL para 20 kg) ou apenas 2 mL de verniz a 22.600 ppm (4 mL para 20 kg), exigindo '
                 'rigor técnico.',
  'wrongReasons': ['50 g refere-se ao dentifrício de 1.000 ppm para atingir DPT em criança de 10 kg (100 g para 20 '
                   'kg).',
                   'Volumes muito acima da DPT real para 10 kg em veículos de 12.300 e 22.600 ppm.',
                   None,
                   '215 mL e 55 mL correspondem respectivamente aos bochechos de NaF 0,05% e NaF 0,2% para criança de '
                   '10 kg.']},
 {'cat': 2,
  'sub': 'dentifricios_formulacao',
  'pool': 'all',
  'text': 'Nos estudos históricos de transição epidemiológica da cárie no Brasil conduzidos por Jaime Cury a partir de '
          '1989 (comparando Piracicaba e Iracemápolis), por que o uso disseminado de dentifrícios fluoretados ganhou '
          'destaque?',
  'options': ['Porque a escovação sem flúor em Iracemápolis superou o efeito da água fluoretada de Piracicaba.',
              'Porque apenas Piracicaba recebeu dentifrícios fluoretados enquanto Iracemápolis usou sal com flúor.',
              'Porque o declínio da cárie no período decorreu exclusivamente do aumento de restaurações em '
              'consultório.',
              'Iracemápolis, mesmo sem água fluoretada, reduziu cárie após os cremes fluoretados.'],
  'answer': 3,
  'target': 'dentifricio_mecanismo',
  'hint': 'Piracicaba tinha água fluoretada desde 1970 e Iracemápolis não tinha água fluoretada.',
  'explanation': 'O clássico estudo de Piracicaba (com água fluoretada desde 1970) e Iracemápolis (sem água '
                 'fluoretada) mostrou o impacto dos dentifrícios fluoretados a partir de 1989 na redução da cárie — em '
                 'consonância com Nadanovsky & Sheiham (1995), que mostraram maior peso do flúor/higiene/dieta que dos '
                 'serviços curativos.',
  'wrongReasons': ['A escovação com dentifrício fluoretado foi o fator-chave, não escovação sem flúor.',
                   'Os dentifrícios fluoretados passaram a dominar o mercado nacional como um todo em 1989, e não '
                   'houve fluoretação do sal.',
                   'Nadanovsky & Sheiham (1995) demonstraram que fatores preventivos (como dentifrício com flúor) '
                   'pesaram muito mais que tratamentos odontológicos.',
                   None]},
 {'cat': 2,
  'sub': 'risco_bochechos_gel',
  'pool': 'all',
  'text': 'Em relação às estratégias combinadas de fluorterapia segundo o risco de cárie (último slide de fluoretos '
          'tópicos), qual conduta clínica é mais adequada para pacientes com risco moderado e fissuras profundas?',
  'options': ['Associar fluorterapia tópica (faces lisas) com selantes em fóssulas e fissuras.',
              'Aplicar exclusivamente bochechos diários, pois eles têm máxima eficácia dentro de fissuras oclusais.',
              'Substituir qualquer método tópico por comprimidos sistêmicos diários de fluoreto de sódio.',
              'Prescrever apenas dentifrício sem abrasivos e sem flúor para não manchar os sulcos oclusais.'],
  'answer': 0,
  'target': 'gel_espuma_apf',
  'hint': 'O flúor protege melhor faces lisas/proximais; fissuras retentivas beneficiam-se de barreira mecânica.',
  'explanation': 'Não existe método único ideal para todos. Como as aplicações tópicas de flúor são geralmente mais '
                 'eficazes nas superfícies lisas, pacientes com risco moderado devem receber fluorterapia associada a '
                 'selantes nas superfícies com fissuras.',
  'wrongReasons': [None,
                   'Os bochechos mostram maior redução percentual em superfícies interproximais/lisas, não em fissuras '
                   'profundas.',
                   'Formas sistêmicas medicamentosas como comprimidos são contraindicadas.',
                   'Dentifrício sem flúor e sem abrasivo remove a proteção anticárie e causa manchamento.']}]

