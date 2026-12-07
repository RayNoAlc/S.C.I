# -*- coding: utf-8 -*-
"""
inject_p4.py
Injeta de forma segura e idempotente todos os dados e integrações da Prova 4 em index.html e sw.js.
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

import build_p4_dataset
import questions_p4_cat0
import questions_p4_cat1
import questions_p4_cat2
import p4_cards_and_hard

all_questions = (
    questions_p4_cat0.QUESTIONS_P4_CAT0 +
    questions_p4_cat1.QUESTIONS_P4_CAT1 +
    questions_p4_cat2.QUESTIONS_P4_CAT2
)

cat_names_js = f"const CAT_NAMES_P4 = {json.dumps(build_p4_dataset.CAT_NAMES_P4, ensure_ascii=False)};"
subtopics_js = f"const SUBTOPICS_P4 = {json.dumps(build_p4_dataset.SUBTOPICS_P4, ensure_ascii=False, indent=2)};"
questions_js = f"const QUESTIONS_P4 = {json.dumps(all_questions, ensure_ascii=False, indent=2)};"
hard_questions_js = f"const HARD_QUESTIONS_P4 = {json.dumps(p4_cards_and_hard.HARD_QUESTIONS_P4, ensure_ascii=False, indent=2)};"
study_cards_js = f"const STUDY_CARDS_P4 = {json.dumps(p4_cards_and_hard.STUDY_CARDS_P4, ensure_ascii=False, indent=2)};"
map_themes_js = f"const MAP_THEMES_P4 = {json.dumps(build_p4_dataset.MAP_THEMES_P4, ensure_ascii=False, indent=2)};"
map_concepts_js = f"const MAP_CONCEPTS_P4 = {json.dumps(build_p4_dataset.MAP_CONCEPTS_P4, ensure_ascii=False, indent=2)};"

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

if 'CAT_NAMES_P4' in content:
    raise RuntimeError("CAT_NAMES_P4 already present in index.html; aborting to avoid duplication.")

def insert_after(text, anchor, insertion):
    idx = text.find(anchor)
    if idx == -1:
        raise RuntimeError(f"Anchor not found: {anchor[:80]}")
    end_idx = idx + len(anchor)
    return text[:end_idx] + insertion + text[end_idx:]

def replace_exact(text, old, new):
    if old not in text:
        raise RuntimeError(f"Target not found: {old[:80]}")
    return text.replace(old, new, 1)

# 1. Responsive mobile polish for 4 prova buttons
content = replace_exact(
    content,
    "@media(max-width:480px){.prova-switcher{order:3;width:100%;justify-content:center;margin-top:4px}}",
    "@media(max-width:480px){.prova-switcher{order:3;width:100%;justify-content:center;margin-top:4px;flex-wrap:wrap}.prova-btn{padding:5px 9px;font-size:11px}}"
)

# 2. Inject *_P4 constants after *_P3 constants
for name, js_block, sep in [
    ('CAT_NAMES_P3', cat_names_js, '\n'),
    ('SUBTOPICS_P3', subtopics_js, '\n\n'),
    ('QUESTIONS_P3', questions_js, '\n\n'),
    ('HARD_QUESTIONS_P3', hard_questions_js, '\n\n'),
    ('STUDY_CARDS_P3', study_cards_js, '\n\n'),
    ('MAP_THEMES_P3', map_themes_js, '\n\n'),
    ('MAP_CONCEPTS_P3', map_concepts_js, '\n\n'),
]:
    m = re.search(rf'const {name}\s*=\s*\[[\s\S]*?\];', content) if name == 'CAT_NAMES_P3' else re.search(rf'const {name}\s*=\s*\[[\s\S]*?\n\];', content)
    if not m:
        raise RuntimeError(f"{name} block not found in index.html")
    content = insert_after(content, m.group(0), sep + js_block)

# 3. Register p4 in PROVAS
p3_provas_anchor = "resumoUrl:'./resumo_prova3.html', pdfUrl:'./conteudos da prova 3/A Epidemiologia em saúde bucal - planejamento e organização 2023.pdf'\n  }"
p4_entry = """,
  p4: {
    id:'p4', label:'Prova 4', shortLabel:'P4', icon:'<i class="ph ph-book-bookmark"></i>', ready:true,
    pillLabels:['Cariologia & Flúor','Flúor Coletivo & Água','Dentifrícios & APF'],
    catNames:CAT_NAMES_P4, subtopics:SUBTOPICS_P4, questions:QUESTIONS_P4, hardQuestions:HARD_QUESTIONS_P4,
    studyCards:STUDY_CARDS_P4, mapThemes:MAP_THEMES_P4, mapConcepts:MAP_CONCEPTS_P4,
    resumoUrl:'./resumo_prova4.html', pdfUrl:'./conteudos da prova 4/cariologia 2025.pdf'
  }"""
content = insert_after(content, p3_provas_anchor, p4_entry)

# 4. Add mat-prova-4 inside #material-content right before <!-- Viewer modal for slides/pdfs -->
mat_anchor = "    </div>\n    <!-- Viewer modal for slides/pdfs -->"
mat4_html = """      <div class="material-prova" id="mat-prova-4">
        <div class="material-prova-hdr" onclick="_toggleMatProva(4)" role="button" aria-expanded="false">
          <span class="material-prova-icon"><i class="ph ph-clipboard-text"></i></span>
          <span class="material-prova-title">Prova 4</span>
          <span class="material-prova-badge" id="mat-badge-4">6 itens</span>
          <span class="material-prova-arrow" id="mat-arrow-4">›</span>
        </div>
        <div class="material-prova-body" id="mat-body-4" style="display:none">
          <div class="material-item" onclick="_openMaterial('resumo','./resumo_prova4.html','<i class=\\'ph ph-pencil-simple\\'></i> Resumo Completo — Prova 4')">
            <div class="material-item-icon"><i class="ph ph-pencil-simple"></i></div>
            <div class="material-item-body">
              <div class="material-item-title">Resumo Completo — Prova 4</div>
              <div class="material-item-sub">Cariologia · Mecanismo do Flúor · Água &amp; Heterocontrole · Dentifrícios &amp; APF</div>
            </div>
            <div class="material-item-type" style="color:#3dd68c">RESUMO</div>
          </div>
          <div class="material-item" onclick="_openMaterial('pdf','./conteudos da prova 4/cariologia 2025.pdf','Slides — Cariologia e Biofilme')">
            <div class="material-item-icon"><i class="ph ph-chart-bar"></i></div>
            <div class="material-item-body">
              <div class="material-item-title">Cariologia e Biofilme Dentário — Prof. André</div>
              <div class="material-item-sub">36 slides · Película adquirida, sucessão microbiana, mutano/levano, DES-RE</div>
            </div>
            <div class="material-item-type" style="color:#f5a623">PDF</div>
          </div>
          <div class="material-item" onclick="_openMaterial('pdf','./conteudos da prova 4/mecanismo de ação do fluor 2026.pdf','Slides — Mecanismo de Ação do Flúor')">
            <div class="material-item-icon"><i class="ph ph-chart-bar"></i></div>
            <div class="material-item-body">
              <div class="material-item-title">Mecanismo de Ação dos Fluoretos — Prof. André</div>
              <div class="material-item-sub">34 slides · Hidroxiapatita biológica, pH crítico 5,5/6,3/4,5, reservatório CaF₂</div>
            </div>
            <div class="material-item-type" style="color:#f5a623">PDF</div>
          </div>
          <div class="material-item" onclick="_openMaterial('pdf','./conteudos da prova 4/fluoretos em odontologia _ metodo sistemico 2026.pdf','Slides — Fluoretos: Método Sistêmico e Uso Coletivo')">
            <div class="material-item-icon"><i class="ph ph-chart-bar"></i></div>
            <div class="material-item-body">
              <div class="material-item-title">Fluoretos: Método Sistêmico e Uso Coletivo — Prof. André</div>
              <div class="material-item-sub">54 slides · História, 21 Cidades, FAAP no Brasil, heterocontrole, sal</div>
            </div>
            <div class="material-item-type" style="color:#f5a623">PDF</div>
          </div>
          <div class="material-item" onclick="_openMaterial('pdf','./conteudos da prova 4/fluoretos em odontologia _ metodo_ topico_dentifrícios 2024.pdf','Slides — Dentifrícios Fluoretados')">
            <div class="material-item-icon"><i class="ph ph-chart-bar"></i></div>
            <div class="material-item-body">
              <div class="material-item-title">Dentifrícios Fluoretados — Prof. André</div>
              <div class="material-item-sub">32 slides · MFP x NaF, abrasivos/RDA, componentes, prescrição infantil</div>
            </div>
            <div class="material-item-type" style="color:#f5a623">PDF</div>
          </div>
          <div class="material-item" onclick="_openMaterial('pdf','./conteudos da prova 4/fluoretos em odontologia _ metodo topico bochecho gel verniz 2025.pdf','Slides — Bochecho, Gel e Verniz')">
            <div class="material-item-icon"><i class="ph ph-chart-bar"></i></div>
            <div class="material-item-body">
              <div class="material-item-title">Fluorterapia Tópica (Bochecho, Gel e Verniz) e Toxicidade</div>
              <div class="material-item-sub">41 slides · Fatores de risco, NaF 0,05%/0,2%, gel, verniz 22.600 ppm, DPT/DST/DCL</div>
            </div>
            <div class="material-item-type" style="color:#f5a623">PDF</div>
          </div>
        </div>
      </div>
"""
content = replace_exact(content, mat_anchor, mat4_html + mat_anchor)

# 5. Auto-sync material accordion to active prova in setProva() and material-screen navigation
content = replace_exact(
    content,
    "    if(document.getElementById('setup-screen')?.classList.contains('active')){",
    "    if(document.getElementById('material-screen')?.classList.contains('active')&&typeof _syncMatProvaAccordion==='function')_syncMatProvaAccordion();\n    if(document.getElementById('setup-screen')?.classList.contains('active')){"
)
content = replace_exact(
    content,
    "    if(id==='study-screen'){setTimeout(updateSRQueueBanner,250);}",
    "    if(id==='study-screen'){setTimeout(updateSRQueueBanner,250);}\n    if(id==='material-screen'&&typeof _syncMatProvaAccordion==='function'){_syncMatProvaAccordion();}"
)
content = insert_after(
    content,
    "function _toggleMatProva(n){\n  const body=document.getElementById('mat-body-'+n);\n  const arrow=document.getElementById('mat-arrow-'+n);\n  const hdr=document.querySelector(`#mat-prova-${n} .material-prova-hdr`);\n  if(!body)return;\n  const open=body.style.display!=='none';\n  body.style.display=open?'none':'';\n  if(arrow)arrow.innerHTML =open?'›':'▾';\n  if(hdr)hdr.setAttribute('aria-expanded',String(!open));\n}",
    """

function _syncMatProvaAccordion(){
  const activeNum=parseInt(String(currentProva||'p1').replace('p',''),10)||1;
  [1,2,3,4].forEach(n=>{
    const body=document.getElementById('mat-body-'+n);
    const arrow=document.getElementById('mat-arrow-'+n);
    const hdr=document.querySelector(`#mat-prova-${n} .material-prova-hdr`);
    if(!body)return;
    const isOpen=(n===activeNum);
    body.style.display=isOpen?'':'none';
    if(arrow)arrow.innerHTML=isOpen?'▾':'›';
    if(hdr)hdr.setAttribute('aria-expanded',String(isOpen));
  });
}"""
)

# 6. Update _encodeDuelId and _decodeDuelId to support p1, p2, p3, p4 (2 bits: 0..3)
content = replace_exact(
    content,
    "const provaBits  = config.prova==='p3'?2:(config.prova==='p2'?1:0);",
    "const provaBits  = config.prova==='p4'?3:(config.prova==='p3'?2:(config.prova==='p2'?1:0));"
)
content = replace_exact(
    content,
    "const prova     = provaVal===2 ? 'p3' : (provaVal===1 ? 'p2' : 'p1');",
    "const prova     = provaVal===3 ? 'p4' : (provaVal===2 ? 'p3' : (provaVal===1 ? 'p2' : 'p1'));"
)

# 7. Update Tutor IA system prompt and _getTutorTopicMap
focus_p4_code = """
  const focusP4=`- Cariologia e Biofilme Dental: matriz intercelular (75% polissacarídeos), carga negativa do esmalte (PO4 3-) e camada de hidratação (Ca2+, Na+, K+), película adquirida acelular (glicoproteínas/mucina, não sai na escovação comum), adesinas/pontes de Ca2+, colonizadores pioneiros (S. salivarius, S. oralis, S. mitis, S. sanguinis, S. gordonii = 95% iniciais), S. mutans (<=2% inicial -> 10-18% cariogênico), placa em repouso (acético/fórmico) vs sacarose (ácido lático, ~2 dias de maturação), acidogênicos e acidúricos (S. mutans, S. sobrinus, Lactobacillus), PEC apenas da sacarose (mutano alfa 1-3 insolúvel via GTF sem mutanase no biofilme, dextrano alfa 1-6 via GTF, levano beta 2-6 via FTF) vs PIC (glicogênio de qualquer açúcar), DES-RE fisiológico vs lesão em áreas de estagnação (margem gengival, proximais, fóssulas/fissuras).
- Mecanismo de Ação do Flúor: composição em peso (esmalte 95% HA/3% água/2% orgânica; dentina 75% HA/5% água/20% orgânica e 6% carbonato), pH crítico (esmalte 5,5; dentina ~6,3; fluoridroxiapatita 4,5), faixa pH 5,5-4,5 com flúor (dissolve HA e precipita FA) e <4,5 (dissolve HA e FA), ação tópica constante sem impedir biofilme ou ácidos, reservatórios de CaF2 exigem >=100 ppm F (água 0,7 ppm não forma CaF2), revestimento por CaHPO4 salivar, 6 fatores que aumentam CaF2 (maior [F], menor pH, maior tempo, dentina > esmalte, recém-erupcionado, lesão de cárie), duração do verniz (semanas a 6 meses).
- Fluoretação das Águas, Heterocontrole e Métodos Coletivos: histórico (McKay 1911/1916, Bauxite 1931 13,7 ppm, Dean 21 Cidades 1942 ~1,0 ppm, Galagan & Vermillion 1957 temperatura), marcos artificiais (Grand Rapids 1945, Brantford 1946, Baixo Guandu/ES 1953), Brasil 2º maior do mundo (~76%, >150 mi, lei nacional), consenso CECOL 2011 (0,45-0,94 mg/L; <26,3ºC = 0,65-0,94; 26,3-32,5ºC = 0,55-0,84; >32,5ºC = 0,45-0,74), alimentos cozidos (arroz/feijão, Lima et al. 2019), efetividade no Brasil (32,3-33,3% redução CPO-D, equidade, economia US$ 174,40/criança), Controle Operacional (ETA) vs Heterocontrole (Narvai 1982, ponta da rede/UBSs, Vigiagua/LACEN-PR, Maringá 86%, Ponta Grossa, Cascavel/UNIOESTE), fluorose endêmica natural (Pereira Barreto até 17,5 ppm), fluoretação do sal (Suíça pioneira, Colômbia 1965-72).
- Dentifrícios, Fluorterapia Tópica e Toxicidade: marco 1989 e ANVISA 79/2000 (teto 1.500 ppm FT, mín 1.000 ppm solúvel fresco e 800 ppm após 2 anos), MFP+CaCO3 (90% Brasil/SUS, 2-3x mais barato, fosfatases) vs NaF+SiO2 (íon livre imediato, incompatível com Ca), componentes (abrasivo 20-50%, umectante 20-40%, água 20-35%, detergente 1-3%, ligante 1-2%), RDA (<50 31%, 50-100 49%, >100 20%, dentina 5-6x menos dura que esmalte), prescrição infantil (1.000-1.500 ppm >=2x/dia; <2a grão de arroz ~0,1-0,15 g; 2-4a ervilha ~0,3 g; 5-7a transversal no 1º molar; supervisão <=8a; 500 ppm menos efetivo em cárie ativa; janela crítica 15-30 meses; 81% ingestão de pasta 1-3a; limite de Burt 0,05-0,07 mg F/kg/dia), polarização (75-80% lesões em 25% crianças), bochechos (NaF 0,05% diário e 0,2% semanal, >=6 anos, copo 5/10 mL, ~27% redução), gel/espuma 1,23% 12.300 ppm (19-37% redução, moldeira 2,5g/1,5g, escova 0,6g 2 min máx 6/supervisor sem enxaguar, protocolo 4-2-1), verniz 22.600 ppm (38-46%, única APF <6 anos, >=4h sem escovar), toxicidade aguda (DPT 5 mg/kg, DST 8-16 mg/kg, DCL 32-64 mg/kg; em 10 kg = 4 mL gel ou 2 mL verniz).
(este é o conteúdo da Prova 4, atualmente selecionada pelo aluno)`;"""

content = insert_after(
    content,
    "(este é o conteúdo da Prova 3, atualmente selecionada pelo aluno)`;",
    focus_p4_code
)
content = replace_exact(
    content,
    "return base+(currentProva==='p1'?focusP1:(currentProva==='p2'?focusP2:focusP3))+rules;",
    "return base+(currentProva==='p1'?focusP1:(currentProva==='p2'?focusP2:(currentProva==='p3'?focusP3:focusP4)))+rules;"
)

topic_p4 = """  if(currentProva==='p4'){
    return {
      'biofilme|película|hidratação|adesina|estreptococ|mutans|pioneiro':'Biofilme e Película Adquirida',
      'mutano|dextrano|levano|glucano|frutano|sacarose|pic|glicogênio|lático':'Metabolismo e Polissacarídeos',
      'ph crítico|5,5|6,3|4,5|desmineraliz|remineraliz|hidroxiapatita|fluoridroxiapatita|dentina':'DES-RE e pH Crítico',
      'caf2|fluoreto de cálcio|cahpo4|100 ppm|reservatório':'Reservatório de CaF2',
      'mckay|bauxite|21 cidades|dean|galagan|vermillion|baixo guandu|cecol|temperatura':'História e Fluoretação das Águas',
      'heterocontrole|operacional|vigiagua|lacen|maringá|cascavel|ponta grossa|sal|colômbia|pereira barreto':'Heterocontrole e Sal Fluoretado',
      'dentifrício|mfp|monofluorfosfato|sílica|carbonato|abrasivo|rda|arroz|ervilha|burt':'Dentifrícios e Risco Infantil',
      'bochecho|enxaguatório|gel|espuma|verniz|22\\.600|12\\.300|polarização|dpt|dst|dcl|toxicidade':'Fluorterapia Tópica e Toxicidade',
    };
  }
  """
content = replace_exact(
    content,
    "function _getTutorTopicMap(){\n  if(currentProva==='p3'){",
    "function _getTutorTopicMap(){\n" + topic_p4 + "if(currentProva==='p3'){"
)

# 8. Update QA Multi-Prova tests to cover P1, P2, P3, and P4
qa_registry_old = """    const ok = PROVAS && PROVAS.p1 && PROVAS.p2 && PROVAS.p3
      && Array.isArray(PROVAS.p1.questions) && PROVAS.p1.questions.length>0
      && Array.isArray(PROVAS.p2.questions) && PROVAS.p2.questions.length>0
      && Array.isArray(PROVAS.p3.questions) && PROVAS.p3.questions.length>0
      && PROVAS.p2.ready===true && PROVAS.p3.ready===true;
    if(ok){_qaPass('prova_registry');_qaLog(`<i class="ph ph-check-circle"></i> PROVAS OK — p1: ${PROVAS.p1.questions.length}q · p2: ${PROVAS.p2.questions.length}q · p3: ${PROVAS.p3.questions.length}q`,'success');}
    else _qaFail('prova_registry','estrutura inesperada em PROVAS (verifique p1/p2/p3/ready)');"""
qa_registry_new = """    const ok = PROVAS && PROVAS.p1 && PROVAS.p2 && PROVAS.p3 && PROVAS.p4
      && Array.isArray(PROVAS.p1.questions) && PROVAS.p1.questions.length>0
      && Array.isArray(PROVAS.p2.questions) && PROVAS.p2.questions.length>0
      && Array.isArray(PROVAS.p3.questions) && PROVAS.p3.questions.length>0
      && Array.isArray(PROVAS.p4.questions) && PROVAS.p4.questions.length>0
      && PROVAS.p2.ready===true && PROVAS.p3.ready===true && PROVAS.p4.ready===true;
    if(ok){_qaPass('prova_registry');_qaLog(`<i class="ph ph-check-circle"></i> PROVAS OK — p1: ${PROVAS.p1.questions.length}q · p2: ${PROVAS.p2.questions.length}q · p3: ${PROVAS.p3.questions.length}q · p4: ${PROVAS.p4.questions.length}q`,'success');}
    else _qaFail('prova_registry','estrutura inesperada em PROVAS (verifique p1/p2/p3/p4/ready)');"""
content = replace_exact(content, qa_registry_old, qa_registry_new)

content = replace_exact(
    content,
    "if(typeof PROVAS!=='undefined'&&PROVAS.p1&&PROVAS.p2&&PROVAS.p3&&PROVAS.p2.ready&&PROVAS.p3.ready)_qaPass('prova_registry');",
    "if(typeof PROVAS!=='undefined'&&PROVAS.p1&&PROVAS.p2&&PROVAS.p3&&PROVAS.p4&&PROVAS.p2.ready&&PROVAS.p3.ready&&PROVAS.p4.ready)_qaPass('prova_registry');"
)

qa_tutor_old = """    setProva('p1',{force:true});
    const p1Prompt=getTutorSystemPrompt();
    setProva('p2',{force:true});
    const p2Prompt=getTutorSystemPrompt();
    const ok = p1Prompt!==p2Prompt && /SUS/.test(p1Prompt) && /Atenção Básica/.test(p2Prompt);"""
qa_tutor_new = """    setProva('p1',{force:true});
    const p1Prompt=getTutorSystemPrompt();
    setProva('p2',{force:true});
    const p2Prompt=getTutorSystemPrompt();
    setProva('p3',{force:true});
    const p3Prompt=getTutorSystemPrompt();
    setProva('p4',{force:true});
    const p4Prompt=getTutorSystemPrompt();
    const ok = p1Prompt!==p2Prompt && p3Prompt!==p4Prompt && /SUS/.test(p1Prompt) && /Atenção Básica/.test(p2Prompt) && /ICDNT/.test(p3Prompt) && /Cariologia/.test(p4Prompt);"""
content = replace_exact(content, qa_tutor_old, qa_tutor_new)

qa_duel_old = """    const cfg={themes:[0,1,2],count:10,timePerQ:30,difficulty:'normal',lives:false,speedScore:true,streak:true,secondTry:true,seed:54321,prova:'p2'};
    const id=_encodeDuelId(cfg);
    const dec=_decodeDuelId(id);
    const newOk = !!dec && dec.prova==='p2' && id.length===15 && dec.count===10 && dec.seed===54321;"""
qa_duel_new = """    const cfg={themes:[0,1,2],count:10,timePerQ:30,difficulty:'normal',lives:false,speedScore:true,streak:true,secondTry:true,seed:54321,prova:'p2'};
    const id=_encodeDuelId(cfg);
    const dec=_decodeDuelId(id);
    const id3=_encodeDuelId({...cfg,prova:'p3'});
    const dec3=_decodeDuelId(id3);
    const id4=_encodeDuelId({...cfg,prova:'p4'});
    const dec4=_decodeDuelId(id4);
    const newOk = !!dec && dec.prova==='p2' && id.length===15 && !!dec3 && dec3.prova==='p3' && id3.length===15 && !!dec4 && dec4.prova==='p4' && id4.length===15 && dec.count===10 && dec.seed===54321;"""
content = replace_exact(content, qa_duel_old, qa_duel_new)

qa_mat_old = """    const body=document.getElementById('mat-body-2');
    const html=body?body.innerHTML:'';
    const hasPdf=html.includes('prova2sci.pdf');
    const hasResumo=html.includes('resumo_prova2.html');
    if(hasPdf&&hasResumo){_qaPass('prova_material');_qaLog('<i class="ph ph-books"></i> Materiais da Prova 2 presentes na tela','success');}
    else _qaFail('prova_material',`pdf=${hasPdf} resumo=${hasResumo}`);"""
qa_mat_new = """    const h2=(document.getElementById('mat-body-2')||{}).innerHTML||'';
    const h3=(document.getElementById('mat-body-3')||{}).innerHTML||'';
    const h4=(document.getElementById('mat-body-4')||{}).innerHTML||'';
    const hasP2=h2.includes('prova2sci.pdf')&&h2.includes('resumo_prova2.html');
    const hasP3=h3.includes('resumo_prova3.html');
    const hasP4=h4.includes('cariologia 2025.pdf')&&h4.includes('resumo_prova4.html');
    if(hasP2&&hasP3&&hasP4){_qaPass('prova_material');_qaLog('<i class="ph ph-books"></i> Materiais P2/P3/P4 presentes na tela','success');}
    else _qaFail('prova_material',`p2=${hasP2} p3=${hasP3} p4=${hasP4}`);"""
content = replace_exact(content, qa_mat_old, qa_mat_new)

qa_integrity_old = """    const ids=new Set(MAP_CONCEPTS_P2.map(c=>c.id));
    let brokenLinks=0;
    MAP_CONCEPTS_P2.forEach(c=>{
      (c.connects||[]).forEach(ref=>{if(!ids.has(ref))brokenLinks++;});
      (c.crossConnects||[]).forEach(ref=>{if(!ids.has(ref))brokenLinks++;});
    });
    const targets=[...QUESTIONS_P2,...HARD_QUESTIONS_P2].map(q=>q.target).filter(Boolean);
    const brokenTargets=targets.filter(t=>!ids.has(t)).length;
    if(brokenLinks===0&&brokenTargets===0){_qaPass('prova_data_integrity');_qaLog('<i class="ph ph-link"></i> Nenhuma referência quebrada em conceitos/questões da Prova 2','success');}
    else _qaFail('prova_data_integrity',`${brokenLinks} conexões e ${brokenTargets} targets quebrados`);"""
qa_integrity_new = """    let brokenLinks=0, brokenTargets=0;
    [[MAP_CONCEPTS_P2,QUESTIONS_P2,HARD_QUESTIONS_P2],[MAP_CONCEPTS_P3,QUESTIONS_P3,HARD_QUESTIONS_P3],[MAP_CONCEPTS_P4,QUESTIONS_P4,HARD_QUESTIONS_P4]].forEach(([mc,qs,hq])=>{
      const ids=new Set(mc.map(c=>c.id));
      mc.forEach(c=>{
        (c.connects||[]).forEach(ref=>{if(!ids.has(ref))brokenLinks++;});
        (c.crossConnects||[]).forEach(ref=>{if(!ids.has(ref))brokenLinks++;});
      });
      [...qs,...hq].map(q=>q.target).filter(Boolean).forEach(t=>{if(!ids.has(t))brokenTargets++;});
    });
    if(brokenLinks===0&&brokenTargets===0){_qaPass('prova_data_integrity');_qaLog('<i class="ph ph-link"></i> Nenhuma referência quebrada em conceitos/questões (P2/P3/P4)','success');}
    else _qaFail('prova_data_integrity',`${brokenLinks} conexões e ${brokenTargets} targets quebrados`);"""
content = replace_exact(content, qa_integrity_old, qa_integrity_new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

with open('sw.js', 'r', encoding='utf-8') as f:
    sw_txt = f.read()
sw_new = re.sub(r"const CACHE_NAME = 'sci-sw-v[^']+';", "const CACHE_NAME = 'sci-sw-v3.7.0';", sw_txt, count=1)
if sw_new == sw_txt:
    raise RuntimeError("CACHE_NAME pattern not found in sw.js")
with open('sw.js', 'w', encoding='utf-8') as f:
    f.write(sw_new)

print("SUCCESS: index.html and sw.js updated cleanly with Prova 4!")
