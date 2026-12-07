import sys,re,os; sys.path.insert(0,os.path.dirname(__file__))
from strings_it import IT; from strings_altre import EN,FR,DE,ES
for D,t in [(IT,'Apri in Google Maps'),(EN,'Open in Google Maps'),(FR,'Ouvrir dans Google Maps'),(DE,'In Google Maps öffnen'),(ES,'Abrir en Google Maps')]: D['mapbtn']=t
IT['g10']='La finestra della camera con le tende bianche'

import urllib.parse as _u
_A={
'it':("Vi serve un'auto?","Per i nostri ospiti il noleggio auto e scooter con Mancini Rent, a Polignano a Mare: consegna gratuita direttamente al B&B.","Noleggia un'auto","Buongiorno, sono ospite del B&B Cà di Rò e vorrei noleggiare un'auto."),
'en':("Need a car?","Our guests can rent a car or scooter from Mancini Rent in Polignano a Mare, with free delivery right to the B&B.","Rent a car","Hello, I am a guest at Cà di Rò B&B and I would like to rent a car."),
'fr':("Besoin d'une voiture ?","Nos hôtes peuvent louer une voiture ou un scooter chez Mancini Rent à Polignano a Mare, avec livraison gratuite au B&B.","Louer une voiture","Bonjour, je séjourne au B&B Cà di Rò et je voudrais louer une voiture."),
'de':("Sie brauchen ein Auto?","Unsere Gäste mieten Auto oder Roller bei Mancini Rent in Polignano a Mare, mit kostenloser Lieferung direkt zum B&B.","Auto mieten","Guten Tag, ich bin Gast im B&B Cà di Rò und möchte ein Auto mieten."),
'es':("¿Necesitan un coche?","Nuestros huéspedes pueden alquilar coche o scooter con Mancini Rent en Polignano a Mare, con entrega gratuita en el B&B.","Alquilar un coche","Hola, soy huésped del B&B Cà di Rò y quisiera alquilar un coche."),
}
for _c,_D in [('it',IT),('en',EN),('fr',FR),('de',DE),('es',ES)]:
    h,pp,b,w=_A[_c]; _D.update(autoh=h,autop=pp,autobtn=b,autowa=_u.quote(w))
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
