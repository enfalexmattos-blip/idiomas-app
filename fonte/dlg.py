import json
W='/home/claude/w/lessons.json'; L=json.load(open(W))
# bom dia! | olá! como vai? | bem, obrigado | até logo
D='''en|Good morning!;Hello! How are you?;I'm fine, thank you.;Goodbye!
es|¡Buenos días!;¡Hola! ¿Qué tal?;Muy bien, gracias.;¡Adiós!
fr|Bonjour !;Salut ! Ça va ?;Ça va bien, merci.;Au revoir !
it|Buongiorno!;Ciao! Come va?;Bene, grazie.;Arrivederci!
de|Guten Morgen!;Hallo! Wie geht's?;Gut, danke.;Tschüss!
tr|Günaydın!;Merhaba! Nasılsın?;İyiyim, teşekkürler.;Hoşça kal!
pl|Dzień dobry!;Cześć! Jak się masz?;Dobrze, dziękuję.;Do widzenia!
ru|Здравствуйте!|zdrástvuitie;Привет! Как дела?|priviét! kak dielá?;Хорошо, спасибо.|kharachó, spassíba;До свидания!|da svidánia
uk|Добрий день!|dóbryi den;Привіт! Як справи?|pryvít! iak správy?;Добре, дякую.|dóbre, diákuiu;До побачення!|do pobátchennia
el|Καλημέρα!|kaliméra;Γεια σου! Τι κάνεις;|iá su! ti kánis?;Καλά, ευχαριστώ.|kalá, efkharistó;Αντίο!|adío
ar|صباح الخير!|sabah al-khair;مرحبا! كيف الحال؟|márhaban! kaifa al-hal?;بخير، شكرا.|bikháir, chúkran;مع السلامة!|maa as-salama
he|בוקר טוב!|bóker tov;שלום! מה שלומך?|shalóm! ma shlomkhá?;טוב, תודה.|tov, todá;להתראות!|lehitraót
hi|नमस्ते!|namasté;नमस्ते! आप कैसे हैं?|namasté! áp kaisé hain?;ठीक हूँ, धन्यवाद।|thik hun, dhaniavád;फिर मिलेंगे!|phir milengué
ja|おはようございます！|ohaiô gozaimás;こんにちは！お元気ですか。|konnitiuá! oguênki dess ká?;元気です。ありがとう。|guênki dess. arigatô;さようなら！|saiônara
ko|안녕하세요!|annióng rrasseio;안녕하세요! 잘 지내요?|annióng rrasseio! djal tchinéio?;네, 감사합니다.|né, kamsarrámnida;안녕히 가세요!|annióng-rri kasseio
zh|早上好！|zǎoshang hǎo;你好！你好吗？|nǐ hǎo! nǐ hǎo ma?;很好，谢谢。|hěn hǎo, xièxie;再见！|zàijiàn
af|Goeiemôre!;Hallo! Hoe gaan dit?;Goed, dankie.;Totsiens!
ht|Bonjou!;Bonjou! Kijan ou ye?;Mwen byen, mèsi.;Orevwa!'''
PT=['Bom dia!','Olá! Como vai?','Bem, obrigado.','Até logo!']
for row in D.split('\n'):
    c,rest=row.split('|',1); parts=rest.split(';')
    if c=='el': parts=[p for p in rest.replace('κάνεις;|','κάνεις\x00|').split(';')]; parts=[p.replace('\x00',';') for p in parts]
    assert len(parts)==4,(c,parts)
    th=L[c+'|A1|1']['th']; th['scene']='Duas pessoas se encontram pela manhã.'
    th['dialogue']=[{'who':'Ana' if i%2==0 else 'Leo','t':p.split('|')[0],'tr':(p.split('|')+[''])[1],'pt':PT[i]} for i,p in enumerate(parts)]
    th['rev']=4
json.dump(L,open(W,'w'),ensure_ascii=False,separators=(',',':'))
