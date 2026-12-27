import json,re
# (artistas "artista;música"), (cantigas e canções tradicionais)
MU={
'en':('Adele;Someone Like You|The Beatles;Hey Jude|Ed Sheeran;Perfect|Queen;Bohemian Rhapsody','Twinkle Twinkle Little Star|Old MacDonald Had a Farm|Row Row Row Your Boat|Happy Birthday to You'),
'es':('Shakira;Antología|Juanes;A Dios le pido|Julio Iglesias;Me olvidé de vivir|Mercedes Sosa;Gracias a la vida','La cucaracha|Cielito lindo|Los pollitos dicen|De colores'),
'fr':('Édith Piaf;La vie en rose|Charles Aznavour;La bohème|Stromae;Papaoutai|Zaz;Je veux','Frère Jacques|Au clair de la lune|Sur le pont d\'Avignon|Alouette'),
'it':('Laura Pausini;La solitudine|Eros Ramazzotti;Più bella cosa|Andrea Bocelli;Con te partirò|Domenico Modugno;Nel blu dipinto di blu','Fra Martino campanaro|Nella vecchia fattoria|Santa Lucia|Funiculì funiculà'),
'de':('Nena;99 Luftballons|Herbert Grönemeyer;Männer|Peter Fox;Haus am See|Namika;Lieblingsmensch','Alle meine Entchen|Hänschen klein|O Tannenbaum|Bruder Jakob'),
'tr':('Tarkan;Şımarık|Sezen Aksu;Hadi Bakalım|Barış Manço;Gülpembe|Sertab Erener;Everyway That I Can','Üsküdar\'a gider iken|Daha dün annemizin|Mini mini bir kuş|Küçük kurbağa'),
'pl':('Czesław Niemen;Dziwny jest ten świat|Maryla Rodowicz;Małgośka|Dawid Podsiadło;Małomiasteczkowy|Sanah;Szampan','Sto lat|Wlazł kotek na płotek|Szła dzieweczka|Panie Janie'),
'ru':('Кино;Группа крови|Алла Пугачёва;Миллион алых роз|Виктор Цой;Звезда по имени Солнце|Земфира;Искала','Катюша|Калинка|В лесу родилась ёлочка|Подмосковные вечера'),
'uk':('Океан Ельзи;Обійми|Джамала;1944|Kalush Orchestra;Stefania|ДахаБраха;Sho z-pod duba','Ой у лузі червона калина|Щедрик|Ніч яка місячна|Два півники'),
'el':('Νάνα Μούσχουρη;Το φεγγάρι είναι κόκκινο|Γιώργος Νταλάρας;Να ’τανε το ’21|Έλενα Παπαρίζου;My Number One|Άννα Βίσση;Δώδεκα','Φεγγαράκι μου λαμπρό|Samiotissa Σαμιώτισσα|Του μικρού βοριά|Ζορμπάς συρτάκι'),
'ar':('Fairouz;نسم علينا الهوى|Umm Kulthum;إنت عمري|Amr Diab;نور العين|Nancy Ajram;آه ونص','طلع البدر علينا|ماما زمانها جاية|البلبل|يا طيبة'),
'he':('Ofra Haza;Im Nin\'alu|Arik Einstein;עוף גוזל|Idan Raichel;בואי|Netta;Toy','הבה נגילה|היום יום הולדת|יונתן הקטן|דוד מלך ישראל'),
'hi':('Lata Mangeshkar;Lag Ja Gale|Kishore Kumar;Mere Sapno Ki Rani|Arijit Singh;Tum Hi Ho|A. R. Rahman;Jai Ho','लकड़ी की काठी|मछली जल की रानी है|चंदा मामा दूर के|नानी तेरी मोरनी'),
'ja':('坂本九;上を向いて歩こう|宇多田ヒカル;First Love|米津玄師;Lemon|YOASOBI;夜に駆ける','さくらさくら|ふるさと|きらきら星|ぞうさん'),
'ko':('BTS;Spring Day|IU;밤편지|BLACKPINK;How You Like That|PSY;Gangnam Style','아리랑|곰 세 마리|나비야|산토끼'),
'zh':('邓丽君;月亮代表我的心|周杰伦;告白气球|王菲;红豆|邓紫棋;光年之外','茉莉花|两只老虎|小星星|世上只有妈妈好'),
'af':('Kurt Darren;Kaptein|Karen Zoid;Afrikaners is plesierig|Spoegwolf;Sweef|Steve Hofmeyr;Pampoen','Sarie Marais|Jan Pierewiet|Suikerbossie|Siembamba'),
'ht':('Emeline Michel;A.K.I.K.O.|Wyclef Jean;Sak Pasé|Boukman Eksperyans;Ke\'m Pa Sote|BélO;Lakou Trankil','Dodo titit|Haïti chérie|Ti zwazo|Fèy o'),
}
assert len(MU)==18
# saúde: 20 módulos × 6 aulas (matriz do inglês médico, reaproveitável)
MOD=[('Fundamentos da comunicação clínica','Apresentação profissional|Anamnese: abertura|Perguntas abertas e fechadas|Escuta e reformulação|Linguagem leiga x técnica|Simulação de consulta'),
('Anatomia e semiologia','Sistemas do corpo|Sinais e sintomas|Caracterizar a dor|Sinais vitais|Exame físico: comandos ao paciente|Simulação de avaliação'),
('Documentação clínica','Admissão|Evolução|SOAP|Prescrição e abreviaturas|Relatório de alta|Revisão de registros'),
('Passagem de caso e equipe','SBAR|Passagem de plantão|Interconsulta por telefone|Ordens verbais em alça fechada|Reunião multiprofissional|Simulação de passagem'),
('Farmacologia e segurança','Classes de medicamentos|Doses, vias e unidades|Alergias e reações|Orientação ao paciente|Erros de medicação|Metas de segurança'),
('Urgência e emergência','Triagem|XABCDE|Parada cardiorrespiratória|Trauma|AVC e síndrome coronariana|Simulação pré-hospitalar'),
('Terapia intensiva','Monitorização|Ventilação mecânica|Hemodinâmica|Sedação e analgesia|Sepse|Visita da UTI'),
('Centro cirúrgico','Consentimento|Checklist cirúrgico|Instrumentais|Anestesia|Pós-operatório|Simulação de sala'),
('Clínica médica','Cardiologia|Pneumologia|Endocrinologia|Nefrologia|Gastroenterologia|Infectologia'),
('Saúde da mulher e da criança','Pré-natal|Parto|Puerpério e amamentação|Neonatologia|Puericultura|Emergências pediátricas'),
('Saúde mental','Exame do estado mental|Entrevista acolhedora|Crise e risco|Transtornos comuns|Dependência química|Simulação'),
('Saúde pública e promoção','Vigilância|Vacinação|Doenças crônicas|Educação em saúde|Atenção primária|Campanhas'),
('Comunicação difícil e ética','Más notícias|Cuidados paliativos|Sigilo|Consentimento e autonomia|Competência cultural|Conflitos'),
('Saúde baseada em evidências','Pergunta PICO|Bases de dados|Ler um artigo|Níveis de evidência|Estatística básica|Clube de revista'),
('Inglês e idioma acadêmico','Resumo científico|Artigo IMRaD|Referências|Apresentação oral|Pôster|Perguntas e debate'),
('Sistemas de saúde','Organização do sistema local|Registro profissional|Direitos do paciente|Seguros e financiamento|Carreira|Entrevista de emprego'),
('Liderança e gestão','Dimensionamento|Feedback|Gestão de crise|Indicadores de qualidade|Auditoria|Reuniões'),
('Tecnologia em saúde','Prontuário eletrônico|Telessaúde|Equipamentos|Dados e privacidade|Inteligência artificial|Inovação'),
('Preparação para o exame profissional','Formato da prova|Compreensão auditiva|Leitura|Escrita: carta de encaminhamento|Fala: role-play|Simulado'),
('Projeto final','Caso clínico completo|Registro escrito|Passagem de caso|Apresentação|Debate com banca|Plano de continuidade')]
assert len(MOD)==20 and all(len(m[1].split('|'))==6 for m in MOD)
EX={'en':'OET (Occupational English Test), com versões para Enfermagem e Medicina','de':'telc Deutsch B2·C1 Medizin (e B1·B2 Pflege, para enfermagem)','fr':'Diplôme de français professionnel santé (CCI Paris)','he':'Exame de hebraico para médicos, do Ministério da Educação de Israel'}
js='''/*EXTRA*/
const MUSICA=%s,SAUDE=%s,EXSAUDE=%s;
const lc=()=>{const c=String(course.meta.code||'').toLowerCase().split('-')[0];return {iw:'he',cmn:'zh'}[c]||c};
const spot=q=>h('a',{href:'https://open.spotify.com/search/'+encodeURIComponent(q),target:'_blank',rel:'noopener',style:'color:var(--b)'},'▶ Spotify');
function musicas(){const m=MUSICA[lc()];if(!m)return h('p',{},'Sem lista para este idioma.');const st=prog.mus||(prog.mus={}),lv=course.level;
 const dica=lv==='MI'?'Procure ouvir as letras e sílabas que já conhece.':['A1','A2'].includes(lv)?'Anote 3 palavras que entender e repita o refrão.':['B1','B2'].includes(lv)?'Ouça sem letra, resuma o tema e depois confira.':'Analise expressões, gírias, registro e referências culturais.';
 const item=(q,t)=>h('div',{class:'card'},h('p',{},h('b',{},t),' ',spot(q)),h('textarea',{rows:2,placeholder:'Palavras novas que ouvi',onchange:e=>{st[q]=e.target.value;save('pg_'+course.id,prog)}},st[q]||''));
 return h('div',{},h('h2',{},'🎵 Músicas e cantigas'),h('p',{},'1. Ouça só o som. 2. Ouça acompanhando a letra, quando o Spotify mostrar. 3. Cante o refrão. '+dica),h('h3',{},'Artistas'),m[0].map(([a,s])=>item(a+' '+s,a+' · '+s)),h('h3',{},'Cantigas e canções tradicionais'),m[1].map(s=>item(s,s)))}
function saude(){const p=prog.saude||(prog.saude={area:'Enfermagem',foco:'Urgência e emergência',h:4,feito:{}}),grava=()=>{save('pg_'+course.id,prog);render()};
 const sel=(k,o)=>h('select',{onchange:e=>{p[k]=k==='h'?+e.target.value:e.target.value;grava()}},o.map(v=>h('option',{value:v,selected:String(p[k])===String(v)},v)));
 const focos=SAUDE.map(x=>x[0]).slice(5,13),i=SAUDE.findIndex(x=>x[0]===p.foco),ord=[...SAUDE.keys()].filter(k=>k<5);[i,...[...SAUDE.keys()].filter(k=>k>=5&&k<18&&k!==i),18,19].forEach(k=>ord.push(k));
 const sem=Math.ceil(120*1.5/p.h),ex=EXSAUDE[lc()],n=Object.values(p.feito).filter(Boolean).length;
 return h('div',{},h('h2',{},'🩺 Roteiro técnico em saúde (pós-C2)'),h('p',{},'20 módulos × 6 aulas = 120 aulas. Recomendado depois do C2; você já pode planejar.'),
  h('p',{},'Profissão: ',sel('area',['Enfermagem','Medicina'])),h('p',{},'Foco: ',sel('foco',focos)),h('p',{},'Horas por semana: ',sel('h',[2,4,6,10,15])),
  h('div',{class:'card'},h('p',{},h('b',{},p.area+' · '+course.lang)),h('p',{},'Cerca de '+sem+' semanas (1h30 por aula, estimativa). Feitas: '+n+' de 120.'),h('p',{},'Exame profissional: '+(ex||'não confirmei um exame de saúde para este idioma; consulte o conselho profissional do país')+'.')),
  ord.map((k,j)=>{const [t,a]=SAUDE[k];return sec('Módulo '+(j+1)+' · '+t,'',h('p',{class:'mut'},p.area==='Medicina'?'Na visão médica: raciocínio diagnóstico e conduta.':'Na visão da enfermagem: avaliação, cuidado e registro.'),a.map((x,z)=>{const key=k+'_'+z;return h('label',{style:'display:block'},h('input',{type:'checkbox',style:'width:auto',checked:!!p.feito[key],onchange:e=>{p.feito[key]=e.target.checked;save('pg_'+course.id,prog)}}),' '+x)}))}))}
/*FIM EXTRA*/
'''%(json.dumps({c:[[x.split(';') for x in a.split('|')],b.split('|')] for c,(a,b) in MU.items()},ensure_ascii=False),json.dumps([[t,a.split('|')] for t,a in MOD],ensure_ascii=False),json.dumps(EX,ensure_ascii=False))
W='/home/claude/w/'; s=open(W+'index.html').read()
s=re.sub(r'/\*EXTRA\*/.*?/\*FIM EXTRA\*/\n','',s,flags=re.S).replace('/*FIM META*/\n','/*FIM META*/\n'+js,1)
s=s.replace('const c=course.meta.code,all=ALFA[c]','const c=lc(),all=ALFA[c]').replace('CULT[course.meta.code]','CULT[lc()]').replace('facet(course.meta.code,n)','facet(lc(),n)').replace('META[course.meta.code]','META[lc()]').replace("facet(course&&course.meta.code,n)","facet(course&&lc(),n)").replace('META[course&&course.meta.code]','META[course&&lc()]')
def sub(a,b):
    global s
    if b in s: return
    assert s.count(a)==1,a; s=s.replace(a,b)
sub("['hoje','Hoje'],","['hoje','Hoje'],['musicas','🎵 Músicas'],['saude','🩺 Saúde'],")
sub("{alfa:alfabetizar,","{alfa:alfabetizar,musicas,saude,")
open(W+'index.html','w').write(s)
a='/home/claude/apk/build_html.py'; t=open(a).read(); open(a,'w').write(t.replace('{alfa:alfabetizar,novo,','{alfa:alfabetizar,musicas,saude,novo,').replace('{alfa:alfabetizar,novo:APK','{alfa:alfabetizar,musicas,saude,novo:APK'))
json.dump({'musicas':MU,'saude':MOD},open('extra.json','w'),ensure_ascii=False)
m='/home/claude/m/Matriz_Didatica_Idiomas_do_Mundo.xlsx'
import openpyxl
from openpyxl.styles import Font
wb=openpyxl.load_workbook(m)
for n in ('Saúde pós-C2','Músicas'):
    if n in wb.sheetnames: del wb[n]
ws=wb.create_sheet('Saúde pós-C2'); ws.append(['Módulo','Título','Aula','Tema'])
for i,(t,a) in enumerate(MOD):
    for j,x in enumerate(a.split('|')): ws.append([i+1,t,i*6+j+1,x])
w2=wb.create_sheet('Músicas'); w2.append(['Idioma','Tipo','Artista','Música'])
for c,(a,b) in MU.items():
    for x in a.split('|'): w2.append([c,'artista',*x.split(';')])
    for x in b.split('|'): w2.append([c,'tradicional','',x])
for sh,wd in ((ws,(8,40,8,40)),(w2,(8,14,26,36))):
    for x in sh[1]: x.font=Font(bold=True)
    for k,v in zip('ABCD',wd): sh.column_dimensions[k].width=v
    sh.freeze_panes='A2'
wb.save(m); print('matriz',wb.sheetnames)
