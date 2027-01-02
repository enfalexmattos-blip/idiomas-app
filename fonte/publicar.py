# uso: python3 publicar.py  (depois de alterar o app ou as aulas)
import hashlib,json,os,re,shutil,subprocess
A='/home/claude/apk/'; W='/home/claude/w/'; R='/home/claude/idiomas-app/'
# nome do app acompanha a versão
vn=re.search(r'versionName="([^"]+)"',open(A+'AndroidManifest.xml').read()).group(1)
open(A+'res/values/strings.xml','w').write(f'<resources><string name="app_name">IDIOMAS DO MUNDO - versão {vn}</string></resources>\n')
x=open(W+'base.html').read(); open(W+'base.html','w').write(re.sub(r"const APPVER='[^']*'",f"const APPVER='{vn}'",x))
subprocess.run(['python3','build_html.py'],cwd=A,check=True)
def remendar(f):
    for q in ['patch53.py','patch54.py']:
        subprocess.run(['python3',A+q,f],check=True)
        if q=='patch53.py': t=open(f).read(); open(f,'w').write(re.sub(r"const APPVER='[^']*'",f"const APPVER='{vn}'",t))
remendar(A+'assets/index.html')
shutil.copy(W+'base.html',W+'index.html'); remendar(W+'index.html')
data=open(A+'assets/index.html','rb').read(); sha=hashlib.sha256(data).hexdigest()
try: old=json.load(open(R+'version.json'))
except Exception: old={'v':0,'sha256':''}
if sha!=old['sha256']:
    open(R+'app.html','wb').write(data); json.dump({'v':old['v']+1,'sha256':sha},open(R+'version.json','w'))
# o APK leva o mesmo número de conteúdo, para não carregar um conteúdo baixado mais antigo
open(A+'assets/version.txt','w').write(str(json.load(open(R+'version.json'))['v']))
os.makedirs(R+'fonte/java',exist_ok=True)
for f in ['gr.json','en.json','units.json','lessons.json','matrix.js']: shutil.copy(W+f,R+'fonte/'+f)
s=open(W+'base.html').read(); open(R+'fonte/base.html','w').write(re.sub(r"const DRIVE_FOLDER='[^']*';[^\n]*","const DRIVE_FOLDER='';",s))
for f in ['apk.js','build_html.py','build.sh','lessons.py','publicar.py','AndroidManifest.xml','patch53.py','patch54.py','mundo.json','urls54.json']: shutil.copy(A+f,R+'fonte/'+f)
for f in ['MainActivity.java','Updater.java']: shutil.copy(A+'src/br/idiomasdomundo/offline/'+f,R+'fonte/java/'+f)
print(json.load(open(R+'version.json')))
