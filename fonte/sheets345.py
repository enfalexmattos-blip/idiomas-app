import json,openpyxl
L=json.load(open('/home/claude/w/lessons.json'))
N=dict(zip('en es fr it de tr pl ru uk el ar he hi ja ko zh af ht'.split(),['Inglês','Espanhol','Francês','Italiano','Alemão','Turco','Polonês','Russo','Ucraniano','Grego','Árabe','Hebraico','Hindi','Japonês','Coreano','Mandarim','Africâner','Crioulo haitiano']))
C={v:k for k,v in N.items()}
terms=lambda th:'\n'.join('%s (%s) = %s'%(v['t'],v['tr'],v['pt']) for v in th['vocab'])
def matriz(p):
    wb=openpyxl.load_workbook(p); ws=wb['Matriz']; H={c.value:i for i,c in enumerate(ws[1])}; k=0
    for r in ws.iter_rows(min_row=2):
        if r[H['Nível']].value!='MI' or r[H['Nº da aula']].value not in ('MI-3','MI-4','MI-5'): continue
        th=L['%s|MI|%s'%(C[r[0].value],r[H['Nº da aula']].value[3:])]['th']; k+=1
        for col,val in (('Vocabulário','; '.join(v['t'] for v in th['vocab'])),('Situação','Aula elaborada'),('Auditoria de nível','Pendente'),('Modo de idade','Adulto'),('Atualizada em','26/12/2026')): r[H[col]].value=val
    assert k==54,k; wb.save(p)
def estrutura(p):
    wb=openpyxl.load_workbook(p); k=0
    for name,c in ((n[:31],c) for c,n in N.items()):
        ws=wb[name]; H={x.value:i for i,x in enumerate(ws[1])}
        for r in ws.iter_rows(min_row=2):
            if r[0].value=='MI' and r[1].value in (3,4,5):
                th=L['%s|MI|%d'%(c,r[1].value)]['th']; k+=1
                r[H['Termos (vocabulário)']].value=terms(th)
                r[H['Cultura / curiosidades']].value='\n'.join([x for x in [r[H['Cultura / curiosidades']].value] if x]+[th['blocks'][0]['text'],th['blocks'][-1]['text']])
                r[H['Status']].value='Elaborada'
    ix=wb['Índice']
    for r in ix.iter_rows(min_row=2):
        if r[0].value in C: r[2].value+=3; r[4].value+=3
    assert k==54,k; wb.save(p)
matriz('/home/claude/m/Matriz_Didatica_Idiomas_do_Mundo.xlsx')
o='/home/claude/rel/v3.7/'; estrutura(o+'Estrutura_APK_Idiomas_do_Mundo_v3.7.xlsx')
print('ok')
