import json,re
W='/home/claude/w/'
s=re.sub(r"const DRIVE_FOLDER='[^']*';[^\n]*","const DRIVE_FOLDER='';",open(W+'index.html').read())
def rep(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
rep("if(OFF)document.body.classList.add('off');","const APK=!!(OFF&&OFF.apk);\nif(OFF&&!APK)document.body.classList.add('off');")
rep("if(k==='profile')return l?","if(APK&&k==='profile')return l||f;\n if(k==='profile')return l?")
rep("async function speak(t){if(!t)return;","async function speak(t){if(!t)return;\n if(window.AndroidTTS){AndroidTTS.speak(String(t),course.meta.code,course.mode==='Kids'?.8:.9);return}")
rep("if(OFF)throw new Error('Sem internet: esta parte não foi incluída no arquivo offline. Abra o app online, toque em Offline, prepare as próximas etapas e baixe de novo.');",
    "if(OFF)throw new Error('Este recurso usa inteligência artificial e só funciona no app online.');")
rep(".filter(x=>!(OFF&&['tema','tutor','matriz','off','novo'].includes(x[0])))",".filter(x=>!(OFF&&(APK?['tema','tutor','off']:['tema','tutor','matriz','off','novo']).includes(x[0])))")
rep("{alfa:alfabetizar,musicas,saude,novo,hoje,trilha,progresso,tema,tutor,matriz,revisar,off:offline}","{alfa:alfabetizar,musicas,saude,novo:APK?apkNovo:novo,hoje,trilha,progresso,tema,tutor,matriz:APK?apkMatriz:matriz,revisar,off:offline}")
rep("h('p',{},'Esta aula ainda não foi gerada.'),h('button',{onclick:()=>open(it)},'Gerar agora'))}","h('p',{},'Esta aula ainda não foi gerada.'),h('button',{onclick:()=>open(it)},'Gerar agora'));if(APK&&!(th&&ex))el=await apkLesson(it)}")
rep("else el=quiz?","else if(APK&&!(await load('qz_'+course.id+'_'+it.key)))el=await apkReview(it);\n  else el=quiz?")
rep("async function open(it){curItem=it;view='aula';quiz=null;","async function open(it){curItem=it;view='aula';quiz=null;\n if(APK){if(it.kind==='aula'&&!(await load('th2_'+course.id+'_'+it.n))){const p=await ready(it.n);if(p){await save('th2_'+course.id+'_'+it.n,p.th);await save('ex2_'+course.id+'_'+it.n,p.ex)}}if(it.kind!=='aula')quiz=await load('qz_'+course.id+'_'+it.key);return render()}")
rep("/* ---------- modo offline ---------- */", open('apk.js').read()+"\n/* ---------- modo offline ---------- */")
rep("if(APK){if(it.kind==='aula'&&!(await load('th2_'+course.id+'_'+it.n))){const p=await ready(it.n);if(p){","if(APK){if(it.kind==='aula'){const p=await ready(it.n);if(p&&JSON.stringify(p.th)!==JSON.stringify(await load('th2_'+course.id+'_'+it.n))){")
# dados
rows=[l for l in open('db.txt') if l.strip()]
store={}
for l in rows:
    d=json.JSONDecoder().raw_decode(l[l.index('{'):])[0]
    store[d['id']]=json.loads(d['data']['j'])
# idiomas retirados do app (27/12/2026)
FORA=re.compile(r'(hindi|afric|crioulo)',re.I)
store={k:v for k,v in store.items() if not FORA.search(k)}
for v in store.values():
    if isinstance(v,dict) and isinstance(v.get('courses'),list):
        v['courses']=[c for c in v['courses'] if not FORA.search(c.get('id',''))]
        if FORA.search(v.get('cur') or ''): v['cur']=v['courses'][0]['id'] if v['courses'] else None
from lessons import fix
for k,v in store.items():
    if k.startswith(('th2_','ex2_')): fix(k,v)
files={k:json.load(open(W+k+'.json')) for k in ('gr','en','units','lessons')}
open('assets/store.js','w').write('window.APKSTORE='+json.dumps(store,ensure_ascii=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029'))
data=json.dumps({'apk':True,'files':files},ensure_ascii=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
css=''.join(re.findall(r'<style>(.*?)</style>',s,re.S))
app=s.split('<script id="app">')[1].split('</script>')[0]
body='<header><b>SÉRIE IDIOMAS DO MUNDO</b><span id="sub"></span></header><div id="tabs" role="tablist"></div><nav id="nav"></nav><div id="tools"></div><main id="main"><p>Carregando…</p></main><div id="pop"></div>'
open('assets/index.html','w').write('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Idiomas do Mundo</title><style>'+css+'</style><style>body.show-pt main .dash{display:none}</style></head><body>'+body+'<script src="file:///android_asset/store.js"></script><script>window.OFFLINE='+data+';window.OFFLINE.store=window.APKSTORE||{}</script><script>'+open(W+'matrix.js').read()+'</script><script>'+app+'</script></body></html>')
print(len(store),sorted(k for k in store if k.startswith('co_')))
