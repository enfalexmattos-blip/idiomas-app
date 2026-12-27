import json,re
M={'en':['C2 Proficiency (CPE), de Cambridge','C2'],'es':['DELE C2, do Instituto Cervantes','C2'],'fr':['DALF C2','C2'],'it':['CILS Quattro C2 ou CELI 5','C2'],'de':['Goethe-Zertifikat C2 (Großes Deutsches Sprachdiplom)','C2'],
'tr':['TYS, do Instituto Yunus Emre. Os avisos recentes citam certificados B2 e C1; confirme na inscrição se há C2','C1 (C2 a confirmar)'],'pl':['Exame estatal de certificação de polonês como língua estrangeira','C2'],'ru':['TORFL (ТРКИ), 4º nível','C2'],
'uk':['Não há um exame internacional consolidado. A Universidade de Lviv aplica exame de ucraniano para estrangeiros; confirme o nível máximo com ela','a confirmar'],'el':['Certificado de Proficiência em Grego, do Centro da Língua Grega','C2'],
'ar':['CIMA, do Instituto do Mundo Árabe (Paris)','C2'],'he':['YAEL, usado no ingresso em universidades de Israel; não usa a escala A1–C2','avançado (fora do CEFR)'],'hi':['Não encontrei exame oficial na escala A1–C2; há certificados de institutos indianos','a confirmar'],
'ja':['JLPT N1, o nível mais alto. A referência oficial do JLPT vai só até C1','C1'],'ko':['TOPIK II, nível 6 (o mais alto)','nível 6'],'zh':['HSK 3.0, níveis 7–9 (avançado)','níveis 7–9'],
'af':['Exames de proficiência da Akademia (África do Sul); confirme o nível máximo','a confirmar'],'ht':['Não encontrei exame oficial C2. Há avaliações ACTFL (OPI e escrita)','a confirmar']}
js='''/*META*/
const META=%s;
function metaCard(){const m=META[course.meta.code];return m?sec('🎯 Sua meta: prova de proficiência','cultura',h('p',{},m[0]+'.'),h('p',{class:'mut'},'Nível mais alto certificável: '+m[1]+'. Caminho: MI → A1 → A2 → B1 → B2 → C1 → C2. Regras e datas mudam: confirme no site oficial antes de se inscrever.')):h('span')}
/*FIM META*/
'''%json.dumps(M,ensure_ascii=False)
W='/home/claude/w/'; s=open(W+'index.html').read()
s=re.sub(r'/\*META\*/.*?/\*FIM META\*/\n','',s,flags=re.S).replace('/*FIM ALFA*/\n','/*FIM ALFA*/\n'+js,1)
a="else el={alfa:alfabetizar,"
if 'el.prepend(metaCard())' not in s:
    i=s.index('\n',s.index(a)); line=s[s.index(a):i]; print(line)
    s=s[:i]+"\n  if(course&&view==='progresso')el.prepend(metaCard());"+s[i:]
if 'objetivo final' not in s:
    n=s.count("const th=await ai(base+"); assert n==1
    s=s.replace("const th=await ai(base+","const th=await ai(base+'O objetivo final do aluno é aprovação em prova de proficiência ('+((META[course&&course.meta.code]||[])[0]||'nível C2')+'). A partir do B1, inclua prática no formato da prova. '+",1)
open(W+'index.html','w').write(s)
json.dump(M,open('metas.json','w'),ensure_ascii=False)
