# -*- coding: utf-8 -*-
"""
Dataset estrutural da Prova 4 para S.C.I:
- CAT_NAMES_P4 (3 categorias)
- SUBTOPICS_P4 (12 subtópicos)
- MAP_THEMES_P4 (3 temas do mapa conceitual)
- MAP_CONCEPTS_P4 (27 nós conceituais interconectados)
"""

CAT_NAMES_P4 = [
    "Cariologia, Biofilme e Mecanismo de Ação do Flúor",
    "Fluoretação das Águas, Heterocontrole e Métodos Coletivos",
    "Dentifrícios, Fluorterapia Tópica Profissional e Toxicidade"
]

SUBTOPICS_P4 = [
    {"cat": 0, "key": "biofilme_pelicula", "label": "Biofilme e Película Adquirida", "desc": "Camada de hidratação, película acelular, adesinas e colonizadores pioneiros"},
    {"cat": 0, "key": "metabolismo_sacarose", "label": "Metabolismo e Polissacarídeos", "desc": "Sucessão microbiana, ácido lático, mutano, dextrano, levano e PIC"},
    {"cat": 0, "key": "des_re_ph_critico", "label": "DES-RE, Esmalte, Dentina e pH Crítico", "desc": "Composição mineral, pH 5,5 / 6,3 / 4,5 e fluoridroxiapatita"},
    {"cat": 0, "key": "reservatorio_caf2", "label": "Reservatório de Fluoreto de Cálcio", "desc": "Limiar de 100 ppm F, CaHPO4 protetor e fatores de formação de CaF2"},
    {"cat": 1, "key": "historia_fluoretacao", "label": "História da Fluoretação e Dose Ótima", "desc": "McKay, Black, Bauxite, 21 Cidades de Dean, Galagan e Vermillion"},
    {"cat": 1, "key": "fluoretacao_aguas_brasil", "label": "Fluoretação das Águas no Brasil", "desc": "Baixo Guandu, CECOL, alimentos cozidos, efetividade e custo-benefício"},
    {"cat": 1, "key": "vigilancia_heterocontrole", "label": "Controle Operacional e Heterocontrole", "desc": "Vigilância independente na ponta da rede, Vigiagua, LACEN e estudos PR"},
    {"cat": 1, "key": "fluorose_endemica_sal", "label": "Fluorose Endêmica e Fluoretação do Sal", "desc": "Águas subterrâneas no Brasil, Suíça e Estudo das 4 Cidades da Colômbia"},
    {"cat": 2, "key": "dentifricios_formulacao", "label": "Dentifrícios: Formulação e Abrasivos", "desc": "MFP+CaCO3 vs NaF+SiO2, ANVISA/FDI, RDA e componentes básicos"},
    {"cat": 2, "key": "dentifricios_clinica", "label": "Dentifrícios na Prática e Risco Infantil", "desc": "Grão de arroz e ervilha, 1000-1500 ppm, janela 15-30m e limite de Burt"},
    {"cat": 2, "key": "risco_bochechos_gel", "label": "Fatores de Risco, Bochechos e Gel/Espuma", "desc": "Polarização da cárie, NaF 0,05%/0,2%, moldeira, escova e protocolo 4-2-1"},
    {"cat": 2, "key": "verniz_toxicidade", "label": "Verniz Fluoretado e Toxicidade Aguda", "desc": "22.600 ppm F, técnica coletiva, restrição de 4h e DPT/DST/DCL"}
]

MAP_THEMES_P4 = [
    {"key": "cario", "icon": "<i class=\"ph ph-flask\"></i>", "name": "Cariologia e Ação do Flúor", "fill": "#7c3aed", "bg": "rgba(124,58,237,0.14)", "border": "rgba(167,139,250,0.35)", "tc": "#c4b5fd", "catIdx": 0},
    {"key": "aguas", "icon": "<i class=\"ph ph-drop\"></i>", "name": "Fluoretação Coletiva e Vigilância", "fill": "#059669", "bg": "rgba(5,150,105,0.14)", "border": "rgba(52,211,153,0.35)", "tc": "#6ee7b7", "catIdx": 1},
    {"key": "topico", "icon": "<i class=\"ph ph-shield-plus\"></i>", "name": "Dentifrícios, APF e Toxicidade", "fill": "#0284c7", "bg": "rgba(2,132,199,0.14)", "border": "rgba(56,189,248,0.35)", "tc": "#7dd3fc", "catIdx": 2}
]

MAP_CONCEPTS_P4 = [
    # Tema 0: Cariologia e Ação do Flúor (9 nós)
    {"id": "biofilme_dental", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "Biofilme Dental", "desc": "Comunidade bacteriana aderida e envolta por matriz intercelular de polissacarídeos (75% do volume) e canais de fluido. Protege microrganismos contra antimicrobianos e concentra ácidos junto ao esmalte.", "connects": ["pelicula_adquirida", "colonizadores_pioneiros"], "crossConnects": ["dentifricio_mecanismo"]},
    {"id": "pelicula_adquirida", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "Película Adquirida e Hidratação", "desc": "Os grupos fosfato negativos do esmalte atraem Ca2+, Na+ e K+ (camada de hidratação), que atraem glicoproteínas salivares formando a película acelular. Não sai na escovação comum e lubrifica o esmalte.", "connects": ["biofilme_dental", "colonizadores_pioneiros"], "crossConnects": ["abrasivos_rda"]},
    {"id": "colonizadores_pioneiros", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "Sucessão Microbiana", "desc": "Estreptococos iniciais (S. sanguinis, S. oralis, S. mitis, S. salivarius, S. gordonii) somam 95% dos estreptococos iniciais; S. mutans começa com <=2% e sobe para 10-18% na placa cariogênica acidúrica.", "connects": ["biofilme_dental", "pec_mutano_levano"], "crossConnects": []},
    {"id": "pec_mutano_levano", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "Polissacarídeos (PEC e PIC)", "desc": "Exclusivamente da sacarose surgem glucanos (mutano alfa 1-3 insolúvel estrutural e dextrano alfa 1-6 solúvel) via GTF e frutanos (levano beta 2-6) via FTF. PIC (glicogênio) vem de qualquer açúcar.", "connects": ["colonizadores_pioneiros", "des_re_fisiologico"], "crossConnects": ["fatores_risco_carie"]},
    {"id": "des_re_fisiologico", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "DES-RE e Doença Cárie", "desc": "A troca mineral DES-RE é fisiológica e constante. Só há doença clínica quando o desequilíbrio em áreas de estagnação de biofilme (margem gengival, proximais, fossas/fissuras) gera lesão visível.", "connects": ["pec_mutano_levano", "esmalte_vs_dentina"], "crossConnects": ["fatores_risco_carie"]},
    {"id": "esmalte_vs_dentina", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "Esmalte vs Dentina", "desc": "Esmalte tem 95% hidroxiapatita, 3% água e 2% orgânica (pH crítico 5,5). Dentina tem 75% HA, 5% água, 20% orgânica, túbulos e até 6% de carbonato, elevando sua solubilidade (pH crítico ~6,3).", "connects": ["des_re_fisiologico", "ph_critico_fluor"], "crossConnects": ["abrasivos_rda"]},
    {"id": "ph_critico_fluor", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "pH Crítico e Fluoridroxiapatita", "desc": "Entre pH 5,5 e 4,5, o flúor nos fluidos bucais permite precipitação simultânea de fluoridroxiapatita (pH crítico 4,5) enquanto a HA se dissolve. Abaixo de pH 4,5, ambos os minerais se perdem.", "connects": ["esmalte_vs_dentina", "mecanismo_topico_fluor"], "crossConnects": []},
    {"id": "mecanismo_topico_fluor", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "Ação Tópica Constante do Flúor", "desc": "O íon flúor age localmente na interface dente-biofilme independente do veículo, reduzindo a desmineralização e ativando a remineralização. Não impede placa nem ácidos e exige frequência de uso.", "connects": ["ph_critico_fluor", "reservatorio_caf2"], "crossConnects": ["agua_alimentos_cozidos", "dentifricio_mecanismo"]},
    {"id": "reservatorio_caf2", "resumoUrl": "./resumo_prova4.html", "th": "cario", "name": "Reservatório de CaF2", "desc": "Veículos >=100 ppm F formam glóbulos de fluoreto de cálcio revestidos por CaHPO4 salivar, que se dissolve na queda de pH liberando F-. Aumenta com menor pH, maior [F], tempo, dentina e lesão ativa.", "connects": ["mecanismo_topico_fluor"], "crossConnects": ["gel_espuma_apf", "verniz_fluoretado"]},

    # Tema 1: Fluoretação Coletiva e Vigilância (9 nós)
    {"id": "historia_mckay_dean", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "McKay, Bauxite e 21 Cidades", "desc": "McKay (1911) e Black (1916) ligaram manchas dentárias à água e menos cárie; Petrey/ALCOA (1931) achou 13,7 ppm em Bauxite; Dean (1942) no Estudo das 21 Cidades definiu ~1,0 ppm como dose ótima.", "connects": ["galagan_cecol", "fluoretacao_artificial"], "crossConnects": []},
    {"id": "galagan_cecol", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Temperatura e Faixa CECOL", "desc": "Galagan & Vermillion (1957) incluíram a temperatura média anual na dosagem (0,7-1,2 ppm EUA). No Brasil, o consenso CECOL (2011) define 0,45 a 0,94 mg F/L conforme faixas térmicas (<26,3; 26,3-32,5; >32,5 ºC).", "connects": ["historia_mckay_dean", "concentracao_otima"], "crossConnects": ["heterocontrole_vigilancia"]},
    {"id": "concentracao_otima", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Conceito de Concentração Ótima", "desc": "Concentração ótima não significa ausência total de fluorose, mas o ponto de equilíbrio benefício/risco com máxima redução de cárie e mínimo grau de fluorose sem relevância de saúde pública.", "connects": ["galagan_cecol", "fluoretacao_artificial"], "crossConnects": ["fluorose_endemica_br"]},
    {"id": "fluoretacao_artificial", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Marcos da Fluoretação Artificial", "desc": "Iniciada em Grand Rapids/EUA (1945), Brantford/Canadá (1946) e Baixo Guandu/ES-Brasil (1953). O Brasil tem o 2º maior sistema do mundo (~76% da população, >150 milhões), obrigatório por lei nacional.", "connects": ["concentracao_otima", "agua_alimentos_cozidos", "efetividade_equidade"], "crossConnects": []},
    {"id": "agua_alimentos_cozidos", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Água Bebida e Alimentos Cozidos", "desc": "A fluoretação da água mantém F- constante na boca não só pela ingestão direta, mas também por alimentos cozidos (arroz e feijão — Lima et al. 2019). Se interrompida, o efeito protetor cessa.", "connects": ["fluoretacao_artificial", "efetividade_equidade"], "crossConnects": ["mecanismo_topico_fluor"]},
    {"id": "efetividade_equidade", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Efetividade, Equidade e Custo", "desc": "Mesmo com creme dental fluoretado, cidades brasileiras com água fluoretada têm 32,3% a 33,3% menor CPO-D, beneficiando mais áreas desiguais e evitando US$ 174,40 em tratamentos por criança.", "connects": ["fluoretacao_artificial", "heterocontrole_vigilancia"], "crossConnects": ["dentifricio_mecanismo"]},
    {"id": "heterocontrole_vigilancia", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Controle Operacional vs Heterocontrole", "desc": "Controle operacional é feito pela empresa de saneamento na ETA. Heterocontrole (Narvai, 1982) é a vigilância independente na ponta da rede (UBSs, Vigiagua/LACEN), evitando subdosagem e superdosagem.", "connects": ["efetividade_equidade", "fluorose_endemica_br"], "crossConnects": ["galagan_cecol"]},
    {"id": "fluorose_endemica_br", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Fluorose Endêmica no Brasil", "desc": "Poços subterrâneos com excesso natural de F causam fluorose endêmica, como Pereira Barreto/SP (até 17,5 ppm), Icém/SP, Urussanga/SC, Nova Venécia/ES, distritos de MG e Olho D'água/CE.", "connects": ["heterocontrole_vigilancia", "fluoretacao_sal"], "crossConnects": ["concentracao_otima"]},
    {"id": "fluoretacao_sal", "resumoUrl": "./resumo_prova4.html", "th": "aguas", "name": "Fluoretação do Sal", "desc": "Adotada pioneiramente pela Suíça e estudada na Colômbia (1965-1972): redução de CPO-D de 60% em San Pedro (água), 49,68% em Montebello (sal NaF) e 48,37% em Armênia (sal CaF2) contra 4% no controle.", "connects": ["fluorose_endemica_br"], "crossConnects": []},

    # Tema 2: Dentifrícios, APF e Toxicidade (9 nós)
    {"id": "dentifricio_mecanismo", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Dentifrício Fluoretado", "desc": "Meio mais racional de uso do flúor: alia remoção mecânica do biofilme à entrega frequente de F-. No Brasil, regulamentado em 1989; ANVISA limita a 1.500 ppm F (mín 1.000 fresco e 800 ppm após 2 anos).", "connects": ["mfp_vs_naf", "abrasivos_rda", "prescricao_infantil"], "crossConnects": ["biofilme_dental", "mecanismo_topico_fluor"]},
    {"id": "mfp_vs_naf", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "MFP+CaCO3 vs NaF+Sílica", "desc": "MFP (Na2FPO3) + CaCO3 é 2-3x mais barato (90% no Brasil/SUS), depende de fosfatases salivares e pode degradar no calor. NaF libera F- imediato e é estável com sílica, mas reage com cálcio.", "connects": ["dentifricio_mecanismo", "abrasivos_rda"], "crossConnects": []},
    {"id": "abrasivos_rda", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Componentes e Abrasividade (RDA)", "desc": "Abrasivos (20-50%), umectantes (20-40%), água (20-35%), detergentes (1-3%), ligantes (1-2%), flavorizantes (1-2%) e conservantes. Sílica chega a Mohs 7 (esmalte 5); dentina é 5-6x mais macia (cuidado com RDA >100).", "connects": ["dentifricio_mecanismo", "mfp_vs_naf"], "crossConnects": ["pelicula_adquirida", "esmalte_vs_dentina"]},
    {"id": "prescricao_infantil", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Prescrição Infantil e Dose de Burt", "desc": "Pasta 1.000-1.500 ppm 2x/dia: grão de arroz (~0,1-0,15 g) <2 anos; ervilha (~0,3 g) 2-4 anos; supervisão até 8 anos. Risco crítico nos incisivos: 15-30 meses; limite seguro de Burt 0,05-0,07 mg F/kg/dia.", "connects": ["dentifricio_mecanismo", "fatores_risco_carie"], "crossConnects": []},
    {"id": "fatores_risco_carie", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Polarização e Fatores de Risco", "desc": "75-80% das lesões concentram-se em 25% das crianças. Riscos incluem mancha branca ativa, defeitos de esmalte, mamadeira >2 anos, amamentação noturna sem higiene, doces >2x/dia e baixa escolaridade materna.", "connects": ["prescricao_infantil", "bochechos_fluoretados"], "crossConnects": ["des_re_fisiologico"]},
    {"id": "bochechos_fluoretados", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Bochechos Fluoretados", "desc": "NaF 0,05% (225-230 ppm) diário ou NaF 0,2% (900-910 ppm) semanal por 1 min (>=25x/ano, copo 5 mL 6-7a e 10 mL >7a). Contraindicado <6 anos; reduz cárie em ~27% (sobretudo interproximais).", "connects": ["fatores_risco_carie", "gel_espuma_apf"], "crossConnects": []},
    {"id": "gel_espuma_apf", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Gel e Espuma Fluoretados (APF)", "desc": "1,23% FFA (12.300 ppm F), redução de 19-37%, sem risco de fluorose pela baixa frequência. Moldeira (2,5 g gel / 1,5 g espuma) ou escova (0,6 g, 2 min, máx 6/supervisor). Intensivo: 4 sem -> 2x -> 1x.", "connects": ["bochechos_fluoretados", "verniz_fluoretado", "toxicidade_aguda"], "crossConnects": ["reservatorio_caf2"]},
    {"id": "verniz_fluoretado", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Verniz Fluoretado (22.600 ppm)", "desc": "2,26% NaF (22.600 ppm), redução de 38-46% em permanentes. Única APF indicada para <6 anos. Exige secagem, isolamento relativo, contato com saliva e dieta macia/sem escovar por >=4 horas.", "connects": ["gel_espuma_apf", "toxicidade_aguda"], "crossConnects": ["reservatorio_caf2"]},
    {"id": "toxicidade_aguda", "resumoUrl": "./resumo_prova4.html", "th": "topico", "name": "Toxicidade Aguda (DPT, DST, DCL)", "desc": "DPT = 5 mg F/kg (dor abdominal, náusea, vômito, sialorreia); DST = 8-16 mg F/kg; DCL = 32-64 mg F/kg. Em criança de 10 kg (1 ano), 4 mL de gel 12.300 ppm ou 2 mL de verniz 22.600 ppm já atingem a DPT.", "connects": ["gel_espuma_apf", "verniz_fluoretado"], "crossConnects": []}
]

if __name__ == "__main__":
    ids = {c["id"] for c in MAP_CONCEPTS_P4}
    broken = []
    for c in MAP_CONCEPTS_P4:
        for ref in c["connects"] + c["crossConnects"]:
            if ref not in ids:
                broken.append((c["id"], ref))
    print(f"Categories: {len(CAT_NAMES_P4)}, Subtopics: {len(SUBTOPICS_P4)}, Themes: {len(MAP_THEMES_P4)}, Concepts: {len(MAP_CONCEPTS_P4)}, Broken: {broken}")
