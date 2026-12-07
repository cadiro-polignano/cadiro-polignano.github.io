import sys,re,os; sys.path.insert(0,os.path.dirname(__file__))
from strings_it import IT; from strings_altre import EN,FR,DE,ES
for D,t in [(IT,'Apri in Google Maps'),(EN,'Open in Google Maps'),(FR,'Ouvrir dans Google Maps'),(DE,'In Google Maps öffnen'),(ES,'Abrir en Google Maps')]: D['mapbtn']=t
IT['g10']='La finestra della camera con le tende bianche'
L=[('it','IT','',IT),('en','EN','en/',EN),('fr','FR','fr/',FR),('de','DE','de/',DE),('es','ES','es/',ES)]
T=open('template.html',encoding='utf-8').read()
keys=set(re.findall(r'\{\{(\w+)\}\}',T))-{'P','LANG','ALT','LINGUE'}
for code,lab,path,D in L:
    miss=keys-set(D); assert not miss,(code,miss)
    P='' if code=='it' else '../'
    alt='\n'.join(f'<link rel="alternate" hreflang="{c}" href="{(P+p) or "./"}">' if code=='it' else f'<link rel="alternate" hreflang="{c}" href="{P}{p}">' for c,_,p,_ in L)
    ling=" ".join(f'<a href="{(P+p) or "./"}" hreflang="{c}"'+(' class="attiva"' if c==code else "")+f'>{l}</a>' for c,l,p,_ in L)
    s=T.replace('{{P}}',P).replace('{{LANG}}',code).replace('{{ALT}}',alt).replace('{{LINGUE}}',ling)
    for k in keys: s=s.replace('{{'+k+'}}',D[k])
    assert '{{' not in s
    os.makedirs('site/'+path,exist_ok=True); open('site/'+path+'index.html','w',encoding='utf-8').write(s)
    print(code,'ok')
