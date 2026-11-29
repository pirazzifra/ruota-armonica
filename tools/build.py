import sys
s=open('/mnt/user-data/outputs/ruota-armonica.html').read()
head='''<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<title>Ruota Armonica</title>'''
assert s.count('<title>Ruota Armonica</title>')==1
s=s.replace('<title>Ruota Armonica</title>',head)
reg='''<script>if('serviceWorker' in navigator&&window.isSecureContext&&location.protocol!=='file:')navigator.serviceWorker.register('sw.js').catch(()=>{});</script>
</body>'''
assert s.count('</body>')==1
s=s.replace('</body>',reg)
open('index.html','w').write(s);print('index.html',len(s))
