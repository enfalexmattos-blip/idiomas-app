# 3 canções novas (domínio público/tradicionais) por idioma, para MI-3, MI-4 e MI-5
import json,re,urllib.parse
N={}
def s(c,t,i,l,w,n='Canção tradicional; há variantes.'):
    u='https://open.spotify.com/track/'+i if not i.startswith('s:') else 'https://open.spotify.com/search/'+urllib.parse.quote(i[2:])
    lines=[x.split('|') for x in l.strip().split('\n')]
    assert all(len(x)==3 and all(x) for x in lines),(c,t)
    N.setdefault(c,[]).append(({'t':t,'u':u,'exact':not i.startswith('s:'),'n':n,'l':lines},w))

s('en','Mary Had a Little Lamb','s:Mary Had a Little Lamb nursery rhyme',"""
Mary had a little lamb,|méri réd a lítol lém,|Maria tinha um cordeirinho,
Its fleece was white as snow;|its flis uóz uáit és snôu;|sua lã era branca como a neve;
And everywhere that Mary went,|énd évri-uér dét méri uént,|e aonde quer que Maria fosse,
The lamb was sure to go.|dâ lém uóz xúr tu gôu.|o cordeiro ia junto.""",'Traz um nome próprio curto, MARY, para soletrar.','Sarah Josepha Hale, 1830. Primeira estrofe.')
s('en','London Bridge Is Falling Down','6NUROIqGH7i1wE056BtoWH',"""
London Bridge is falling down,|lândon bridj iz fólin dáun,|A Ponte de Londres está caindo,
Falling down, falling down.|fólin dáun, fólin dáun.|caindo, caindo.
London Bridge is falling down,|lândon bridj iz fólin dáun,|A Ponte de Londres está caindo,
My fair lady.|mái fér lêidi.|minha bela dama.""",'Repete muito os mesmos sons; bom para treinar ritmo.')
s('en','Old MacDonald Had a Farm','7Aq3YV6jwjUfqbg56h1MCW',"""
Old MacDonald had a farm,|ôuld makdónald réd a farm,|O velho MacDonald tinha uma fazenda,
E-I-E-I-O.|i-ái-i-ái-ôu.|I-A-I-A-Ô.
And on his farm he had a cow,|énd on riz farm ri réd a cáu,|E na fazenda ele tinha uma vaca,
E-I-E-I-O.|i-ái-i-ái-ôu.|I-A-I-A-Ô.""",'O refrão é feito só de nomes de vogais em inglês: E, I, O.')

s('es','Arroz con leche','1MhSfRgxOI70cUSHGtT84p',"""
Arroz con leche, me quiero casar|arrôs con lêtche, me quiêro cassár|Arroz-doce, quero me casar
con una señorita de San Nicolás,|con úna senhoríta de san nicolás,|com uma senhorita de São Nicolau,
que sepa coser, que sepa bordar,|que sêpa cossér, que sêpa bordár,|que saiba costurar, que saiba bordar,
que sepa abrir la puerta para ir a jugar.|que sêpa abrír la puêrta pára ir a rrugár.|que saiba abrir a porta para ir brincar.""",'Tem Ñ, RR e J para observar.')
s('es','De colores','5C1gJagEK7ZEqnU0r2YFql',"""
De colores, de colores|de colôres, de colôres|De cores, de cores
se visten los campos en la primavera.|se bísten los cámpos en la primavêra.|vestem-se os campos na primavera.
De colores, de colores|de colôres, de colôres|De cores, de cores
son los pajaritos que vienen de afuera.|son los parrarítos que biênen de afuêra.|são os passarinhos que vêm de fora.""",'Vocabulário claro de cores e natureza.')
s('es','Que llueva, que llueva','1vhpseWhx3uGX1imQjQwXr',"""
Que llueva, que llueva,|que iuêba, que iuêba,|Que chova, que chova,
la virgen de la cueva,|la vírrren de la cuêba,|a virgem da gruta,
los pajaritos cantan,|los parrarítos cántan,|os passarinhos cantam,
las nubes se levantan.|las núbes se lebántan.|as nuvens se levantam.""",'Ótima para o som do LL em "llueva".')

s('fr',"Sur le pont d'Avignon",'45NEK2zhIv1PIGOqWNEHJT',"""
Sur le pont d'Avignon,|sür lê põ davinhõ,|Sobre a ponte de Avignon,
On y danse, on y danse,|on i dãns, on i dãns,|lá se dança, lá se dança,
Sur le pont d'Avignon,|sür lê põ davinhõ,|sobre a ponte de Avignon,
On y danse tous en rond.|on i dãns tus ã rõ.|lá se dança todos em roda.""",'Traz sons nasais (pont, danse, rond).')
s('fr','Il était un petit navire','5AFisPhFBhXbM97dvKoTvl',"""
Il était un petit navire,|il etê ãn pêtí navír,|Era uma vez um naviozinho,
Il était un petit navire,|il etê ãn pêtí navír,|era uma vez um naviozinho,
Qui n'avait ja-ja-jamais navigué.|qui navê já-já-jamé naviguê.|que nun-nun-nunca tinha navegado.""",'Repete a sílaba "ja", boa para o som do J francês.')
s('fr','À la claire fontaine','4lMxjhKtNvpOmQHw9kbDek',"""
À la claire fontaine,|a la clér fontén,|Na fonte de águas claras,
M'en allant promener,|mãn alã promenê,|indo passear,
J'ai trouvé l'eau si belle|jê truvê lô si bél|achei a água tão bela
Que je m'y suis baigné.|quê jê mi süí benhê.|que nela me banhei.""",'Tem acento grave e a grafia "eau", que soa "ô".')

s('it','La bella lavanderina','5yYyL7Ur096qxB5YhEkBx7',"""
La bella lavanderina|la bélla lavanderína|A bela lavadeirinha
che lava i fazzoletti|ke láva i fatsolétti|que lava os lenços
per i poveretti|per i poverétti|para os pobrezinhos
della città.|délla tchittá.|da cidade.""",'Cheia de consoantes duplas (bella, fazzoletti, città).')
s('it','Oh che bel castello','0xv16VHOyc6XkFzBpe7d2T',"""
Oh che bel castello,|ô ke bel castéllo,|Oh, que belo castelo,
marcondirondirondello,|marcondirondirondéllo,|marcondirondirondelo,
oh che bel castello,|ô ke bel castéllo,|oh, que belo castelo,
marcondirondirondà.|marcondirondirondá.|marcondirondirondá.""",'Mostra o "che" com som de "ke".')
s('it','Funiculì, funiculà','s:Funiculì funiculà',"""
Jammo, jammo, 'ncoppa, jammo ja',|iámmo, iámmo, ncóppa, iámmo iá,|Vamos, vamos, para cima, vamos já,
funiculì, funiculà!|funiculí, funiculá!|funiculì, funiculà!""",'Canção em napolitano, para ouvir uma variedade regional.','Peppino Turco e Luigi Denza, 1880. Refrão, em napolitano (não é italiano padrão).')

s('de','Der Mond ist aufgegangen','1AJ9Yp2PbNFtxvWSlScW3M',"""
Der Mond ist aufgegangen,|der mont ist áufguegánguen,|A lua já nasceu,
die goldnen Sternlein prangen|di góldnen chtérnlain prángen|as estrelinhas douradas brilham
am Himmel hell und klar.|am rímel rel unt klar.|no céu, claras e límpidas.""",'Palavras longas para separar em sílabas.','Matthias Claudius, 1779. Início.')
s('de','Kuckuck, Kuckuck','2iUeEX8EA5nAttZCLBAndB',"""
Kuckuck, Kuckuck,|kúkuk, kúkuk,|Cuco, cuco,
ruft's aus dem Wald.|rufts aus dem valt.|chama da floresta.
Lasset uns singen,|lásset uns zínguen,|Vamos cantar,
tanzen und springen!|tántsen unt chprínguen!|dançar e pular!""",'Treina K, W com som de "v" e Z com som de "ts".','Hoffmann von Fallersleben, 1835. Primeira estrofe.')
s('de','Fuchs, du hast die Gans gestohlen','s:Fuchs du hast die Gans gestohlen',"""
Fuchs, du hast die Gans gestohlen,|fuks, du rast di gans guechtôlen,|Raposa, você roubou o ganso,
gib sie wieder her!|guip zi víder rer!|devolva-o!
Sonst wird dich der Jäger holen|zonst virt dich der iéguer rôlen|Senão o caçador vai te pegar
mit dem Schießgewehr.|mit dem chís-guevér.|com a espingarda.""",'Tem Ä, ß e o som "sch".','Ernst Anschütz, 1824. Início.')

s('tr','Portakalı soydum','6GIhcbHYfq7dPaoGsjZLNd',"""
Portakalı soydum,|portacalâ soidúm,|Descasquei a laranja,
başucuma koydum.|báchudjumá coidúm.|coloquei à minha cabeceira.
Ben bir yalan uydurdum,|ben bir ialán uidurdúm,|Inventei uma mentira,
duma duma dum!|dúma dúma dum!|duma duma dum!""",'Tem o I sem ponto, o Ş e o passado em -dum.','Parlenda (tekerleme) tradicional.')
s('tr','Ooo piti piti','1SIaxaZA0JEDtJNtjag8aQ',"""
O piti piti,|o piti piti,|O piti piti,
karamela sepeti,|caramelá sepetí,|cesta de caramelos,
terazi lastik,|terazí lastík,|balança, elástico,
jimnastik.|jimnastík.|ginástica.""",'Palavras parecidas com o português: karamela, lastik, jimnastik.','Parlenda de sorteio; há variantes.')
s('tr','Çanakkale türküsü','63HjudWV2j8ea5fwTM4xmt',"""
Çanakkale içinde vurdular beni,|tchanakkalê itchindê vurdulár bení,|Dentro de Çanakkale me atingiram,
ölmeden mezara koydular beni.|ölmedên mezará coidulár bení.|puseram-me no túmulo antes de morrer.
Of, gençliğim eyvah!|óf, guentchliim eivá!|Ai, ai da minha juventude!""",'Tem Ç, Ö e Ğ.','Canção popular sobre a batalha de 1915. Trecho.')

s('pl','Stary niedźwiedź mocno śpi','2Aj0J9bV9bYnQjQUus4UmB',"""
Stary niedźwiedź mocno śpi,|stári niédjvietch mótsno chpi,|O velho urso dorme profundamente,
My się go boimy,|mi chie go boími,|nós temos medo dele,
Na palcach chodzimy,|na páltsar rodjími,|andamos na ponta dos pés,
Jak się zbudzi, to nas zje!|iák chie zbúdji, to nas zié!|se ele acordar, nos come!""",'Reúne ŚP, DŹ, CH e Ę.')
s('pl','Siała baba mak','s:Siała baba mak piosenka dla dzieci',"""
Siała baba mak,|chiáua bába mak,|A velha semeava papoula,
Nie wiedziała jak,|nie viedjiáua iak,|não sabia como,
A dziad wiedział,|a djiat viédjiau,|o velho sabia,
Nie powiedział,|nie poviédjiau,|não contou,
A to było tak.|a to bíuo tak.|e foi assim.""",'Treina o Ł e a rima curta.','Parlenda tradicional.')
s('pl','Panie Janie','4pS2xLWyWvTxnf3nvxoSiK',"""
Panie Janie, Panie Janie,|pánie iánie, pánie iánie,|Senhor João, senhor João,
Rano wstań, rano wstań!|ráno fstanh, ráno fstanh!|levante cedo, levante cedo!
Wszystkie dzwony biją,|fchístkie dzvóni bíion,|Todos os sinos tocam,
Bim, bam, bom.|bim, bam, bom.|bim, bam, bom.""",'Melodia já conhecida (Frère Jacques), com vocativo "Panie".')

s('ru','Жили у бабуси','3IPh93MM5zDmcVoIt7C1v8',"""
Жили у бабуси|jíli u babússi|Viviam com a vovó
Два весёлых гуся:|dva vessiólykh gússia:|dois gansos alegres:
Один серый, другой белый,|adín siéryi, drugói biélyi,|um cinza, o outro branco,
Два весёлых гуся.|dva vessiólykh gússia.|dois gansos alegres.""",'Cores e o número dois: два, серый, белый.')
s('ru','Во саду ли, в огороде','s:Во саду ли в огороде народная песня',"""
Во саду ли, в огороде|va sadú li, v agaróde|No jardim, ou na horta,
Девица гуляла,|diévitsa gulíala,|passeava uma moça,
Она ростом невеличка,|aná róstam nievielítchka,|ela era baixinha,
Лицом круглоличка.|litsóm kruglalítchka.|de rosto redondinho.""",'Tem Ц, Ч e Г.','Canção folclórica. Início.')
s('ru','Как на тоненький ледок','0TyBVlBHpNjsKv0hCdwHpL',"""
Как на тоненький ледок|kak na tónienkii liedók|Sobre o gelo fininho
Выпал беленький снежок.|výpal biélienkii sniejók.|caiu a neve branquinha.""",'Diminutivos russos e a letra Ы.','Canção folclórica. Início.')

s('uk','Подоляночка','33HpO5N8m4dR8E5OCcID6h',"""
Десь тут була подоляночка,|dess tut bulá podolhánotchka,|Por aqui estava a mocinha de Podólia,
Десь тут була молодесенька.|dess tut bulá molodéssenhka.|por aqui estava a jovenzinha.
Тут вона стояла,|tut voná stoiála,|Aqui ela ficou de pé,
До землі припала.|do zemlí prypála.|ao chão se inclinou.""",'Tem o І ucraniano e diminutivos.','Canção de roda tradicional. Início.')
s('uk','Вийди, вийди, сонечко','1cPOBPCwLC6wS8Cc1Xl3Bx',"""
Вийди, вийди, сонечко,|výidy, výidy, sónetchko,|Saia, saia, solzinho,
На дідове полечко,|na dídove pólhetchko,|sobre o campinho do vovô,
На бабине зіллячко,|na bábyne zílhatchko,|sobre as ervas da vovó,
На наше подвір'ячко.|na náche podvíriatchko.|sobre o nosso quintalzinho.""",'Treina И e І, sons diferentes em ucraniano.')
s('uk','Ой ходить сон коло вікон','4nIWVOdSRFtogmORB0YzMD',"""
Ой ходить сон коло вікон,|oi khódyt son kólo víkon,|O sono anda junto às janelas,
А дрімота коло плота.|a drimóta kólo plóta.|e a sonolência junto à cerca.
Питається сон дрімоти:|pytáietsia son drimóty:|O sono pergunta à sonolência:
Де ми будем ночувати?|de my búdem notchuváty?|onde vamos passar a noite?""",'Traz uma pergunta com "Де" (onde).','Acalanto tradicional. Início.')

s('el','Περνά, περνά η μέλισσα','2sVqCW8qcLUok0gSwgVcqg',"""
Περνά, περνά η μέλισσα|perná, perná i mélissa|Passa, passa a abelha
με τα παιδιά της τα μικρά.|me ta pediá tis ta micrá.|com seus filhinhos pequenos.""",'Tem ΑΙ (som de "é") e o artigo "η".')
s('el','Ντίλι, ντίλι, το καντήλι','6tUBHY6gzt6H9oXpLSKOBA',"""
Ντίλι, ντίλι, ντίλι, το καντήλι,|díli, díli, díli, to candíli,|Dim, dim, dim, a lamparina,
που έφεγγε και κένταγε|pu éfengue ke kéndaie|que iluminava enquanto bordava
η κόρη το μαντήλι.|i kóri to mandíli.|a moça o lenço.""",'Mostra ΝΤ com som de "d" e ΓΓ com som de "ng".')
s('el','Αχ, κουνελάκι','2PU1KJ4NAHWrMMZugIUhsO',"""
Αχ, κουνελάκι, κουνελάκι,|akh, cuneláqui, cuneláqui,|Ah, coelhinho, coelhinho,
ξύλο που θα το φας,|ksílo pu tha to fas,|que surra você vai levar,
μέσα σε ξένο περιβολάκι|méssa se kséno perivoláqui|dentro do pomarzinho alheio
τρύπες γιατί τρυπάς;|trípes iatí tripás?|por que você faz buracos?""",'Tem Ξ, ΟΥ e a pergunta com ";".')

s('ar','يا طيرة طيري (Ya tayra tiri)','2iPKPtWKelJjz6VFFB1B9U',"""
يا طيرة طيري يا حمامة|iá táira tíri iá hamáma|Voa, passarinho, ó pomba,
وانزلي بدمر والهامة|uánzili bi-dúmmar uál-hâma|e pouse em Dummar e Al-Hama
هاتي لي من حبي علامة|háti li min hubbi 'aláma|traga-me um sinal do meu amor""",'O chamado "يا" (ó) aparece várias vezes.','Canção tradicional da Síria, em dialeto. Início.')
s('ar','يا مطرة رخي (Ya matara rakhi)','s:يا مطرة رخي رخي',"""
يا مطرة رخي رخي|iá mátara rúkhi rúkhi|Ó chuva, caia, caia
على قرعة بنت أختي|'ála qár'at bint úkhti|na cabeça da minha sobrinha""",'Treina as letras ر e خ.','Parlenda egípcia, em dialeto; a gravação pode variar.')
s('ar','وحوي يا وحوي (Wahawi ya wahawi)','0toJPbUxyCsMvUdSyfrCZp',"""
وحوي يا وحوي|uáhaui iá uáhaui|Uahaui, ó uahaui (brado de festa)
إياحا|iyáha|iyáha
وحوي يا وحوي|uáhaui iá uáhaui|Uahaui, ó uahaui
رمضان جانا|ramadán gána|o Ramadã chegou para nós""",'Canto das lanternas do Ramadã; repete و, ح e ي.','Canto tradicional egípcio; há variantes.')

s('he','דוד מלך ישראל (David melekh Yisrael)','5pdYfVK1VY7RMFaCE7XnjB',"""
דוד מלך ישראל|davíd mélekh israél|Davi, rei de Israel,
חי חי וקיים|khái khái vecaiám|vive, vive e permanece""",'Frase curta para ler ד, מ, ל e ך final.','Canto tradicional.')
s('he','הבאנו שלום עליכם (Hevenu shalom aleichem)','6IaIYlzODr3dt8FetyjDIY',"""
הבאנו שלום עליכם|hevênu shalôm aleikhém|Trouxemos a paz a vocês
הבאנו שלום שלום|hevênu shalôm shalôm|trouxemos paz, paz""",'Saudação שלום, com o ם final.','Canto tradicional.')
s('he','עושה שלום (Oseh shalom)','3jIUhXo2spzcyeg0A6TqGZ',"""
עושה שלום במרומיו|ossê shalôm bimromáv|Aquele que faz a paz nas alturas,
הוא יעשה שלום עלינו|hu iaassê shalôm alêinu|Ele fará a paz sobre nós
ועל כל ישראל|veál col israél|e sobre todo Israel
ואמרו אמן|veimrú amén|e digam: amém""",'Reforça שלום e apresenta הוא (ele).','Verso da liturgia judaica.')

s('hi','चंदा मामा दूर के','49jpiNxXzqTDCcP51otzLw',"""
चंदा मामा दूर के,|tchandá mámá dur ke,|O tio lua, lá longe,
पुए पकाएँ बूर के।|puê pakáen bur ke.|faz bolinhos doces.
आप खाएँ थाली में,|áp kháen tháli men,|Ele come num prato,
मुन्ने को दें प्याली में।|munnê ko den piáli men.|ao pequenino dá numa xícara.""",'Vocabulário de família: मामा (tio materno).','Cantiga tradicional.')
s('hi','आलू कचालू','71klV5N6vaXZJxKHbWGXSd',"""
आलू कचालू बेटा कहाँ गए थे,|álu katchálu bêta cahán gaê the,|Batatinha, filho, aonde você foi?
बैंगन की टोकरी में सो रहे थे।|béngan ki tôkri men so rahê the.|Estava dormindo na cesta de berinjelas.""",'Pergunta com कहाँ (onde) e nomes de legumes.','Cantiga tradicional. Início.')
s('hi','अक्कड़ बक्कड़','6d0c8YaNcWHnrWwlTgAOCz',"""
अक्कड़ बक्कड़ बम्बे बो,|ákkar bákkar bámbe bo,|Akkar bakkar bambe bo,
अस्सी नब्बे पूरे सौ,|ássi nábbe púre sau,|oitenta, noventa, cem completos,
सौ में लगा धागा,|sau men lagá dhága,|no cem prendeu-se uma linha,
चोर निकल के भागा।|tchor níkal ke bhága.|o ladrão saiu correndo.""",'Tem números: अस्सी, नब्बे, सौ.','Parlenda de sorteio; há variantes.')

s('ja','かごめかごめ (Kagome kagome)','2yL1lJTxNMf0cuPI9sxT37',"""
かごめかごめ|cagomê cagomê|Kagome, kagome
籠の中の鳥は|cagô no náca no tori uá|o pássaro dentro da gaiola
いついつ出やる|itsú itsú deiáru|quando, quando vai sair?""",'Ótima para ler hiragana da linha か.','Cantiga de roda tradicional. Início.')
s('ja','どんぐりころころ (Donguri korokoro)','5BBXKE9corjOd4GGNBtZ8I',"""
どんぐりころころ どんぶりこ|donguri coro coro, domburikô|A bolota rola, rola, e ploft!
お池にはまって さあ大変|oiquê ni hamátte, sáa taihen|caiu no lago, que problema!
どじょうが出て来て 今日は|dojôo ga dete kitê, coniti uá|o peixinho apareceu: "olá!"
坊ちゃん一緒に 遊びましょう|bôtchan íssho ni, assobimashôo|"menino, vamos brincar juntos?" """,'Sons repetidos e a saudação こんにちは.','Letra de Aoki Nagayoshi, cerca de 1921. Primeira estrofe.')
s('ja','もみじ (Momiji)','7DMCOyDktXYQXpCU8lun0N',"""
秋の夕日に 照る山もみじ|áki no iúhi ni, teru iama momiji|Bordos da montanha brilhando ao sol da tarde de outono,
濃いも薄いも 数ある中に|coi mo ussúi mo, kázu aru náca ni|entre tantos, de tons fortes e fracos,
松をいろどる 楓や蔦は|mátsu o irodoru, caede ia tsuta uá|os bordos e as heras que colorem os pinheiros""",'Mistura hiragana e kanji da natureza (秋, 山, 松).','Letra de Takano Tatsuyuki, 1911. Início.')

s('ko','두껍아 두껍아 (Dukkeoba)','s:두껍아 두껍아 헌집 줄게 동요',"""
두껍아 두껍아|tukkóba tukkóba|Sapo, sapo,
헌 집 줄게 새 집 다오|hón tchip tchulkê, sê tchip taô|dou a casa velha, dê-me uma nova""",'Opõe 헌 (velho) e 새 (novo).','Cantiga infantil tradicional.')
s('ko','달아 달아 밝은 달아 (Dara dara)','3MSzXbUR6f7b0YHeLF8owY',"""
달아 달아 밝은 달아|tará tará palgún tará|Lua, lua, lua clara,
이태백이 놀던 달아|itébegui noldón tará|lua onde o poeta Li Bai se divertia""",'Repete 달 (lua) e mostra a ligação entre sílabas.','Cantiga tradicional. Início.')
s('ko','밀양 아리랑 (Miryang Arirang)','1n6JsGwaR01oSLhUKqLm2G',"""
날 좀 보소 날 좀 보소|nal tchom posô, nal tchom posô|Olhe para mim, olhe para mim,
날 좀 보소|nal tchom posô|olhe para mim""",'Frase curta com o fim de frase regional -소.','Canção folclórica de Miryang. Início.')

s('zh','静夜思 (Jìng yè sī)','6Eu5yfgqSxbKMWzfQr8g7C',"""
床前明月光，|tchuáng tchién míng iuè guāng,|Diante da cama, o brilho da lua,
疑是地上霜。|í shì dì shàng shuāng.|parece geada no chão.
举头望明月，|jǚ tóu wàng míng iuè,|Ergo a cabeça e olho a lua,
低头思故乡。|dī tóu sī gù xiāng.|baixo a cabeça e penso na terra natal.""",'Poema curto, muito usado para treinar tons.','Poema de Li Bai, século VIII.')
s('zh','春晓 (Chūn xiǎo)','00EYYubmLhhp2Iq3Mf6K3m',"""
春眠不觉晓，|tchūn mién bù jué xiǎo,|No sono da primavera não percebo a aurora,
处处闻啼鸟。|tchù tchù wén tí niǎo.|por toda parte ouço o canto dos pássaros.
夜来风雨声，|iè lái fēng iǔ shēng,|À noite, o som de vento e chuva,
花落知多少。|huā luò zhī duō shǎo.|quantas flores terão caído?""",'Palavras de natureza e a expressão 多少 (quanto).','Poema de Meng Haoran, século VIII.')
s('zh','小老鼠上灯台 (Xiǎo lǎoshǔ)','37xmxRJuqHqMl3sKuSg2Bi',"""
小老鼠，上灯台，|xiǎo lǎo shǔ, shàng dēng tái,|O ratinho subiu no candeeiro,
偷油吃，下不来。|tōu ióu tchī, xià bù lái.|roubou óleo para comer e não consegue descer.""",'Contraste entre 上 (subir) e 下 (descer).','Cantiga infantil tradicional. Início.')

s('af','Bobbejaan klim die berg','6eKsFixkKCws4x1sYWmem7',"""
Bobbejaan klim die berg,|bóbeian klim di bérr(e)g,|O babuíno sobe a montanha,
so haastig en so lastig.|so hástirr en so lástirr.|tão apressado e tão levado.""",'Treina o G gutural e a vogal dupla "aa".','Canção popular. Início.')
s('af','Vat jou goed en trek, Ferreira','s:Vat jou goed en trek Ferreira',"""
Vat jou goed en trek, Ferreira,|fat iou rrut en trek, ferêira,|Pegue suas coisas e parta, Ferreira,
vat jou goed en trek.|fat iou rrut en trek.|pegue suas coisas e parta.""",'V soa como "f" e "oe" como "u".','Canção popular. Refrão.')
s('af','Wielie Walie','6VDBZg18ldBDfHnuwmt2dY',"""
Wielie, wielie, walie,|víli, víli, váli,|Uili, uili, uali,
die aap sit op die balie.|di ap sit op di báli.|o macaco senta no barril.
Tjoef, tjaf,|tchuf, tchaf,|Tchuf, tchaf,
val hy af.|fal rrei af.|ele cai.""",'W soa como "v" e há o som "tj".','Rima infantil tradicional.')

s('ht',"Panama'm tonbe",'6cVD0Kc8iRmUdIsYufwYNd',"""
Panama'm tonbe,|panamám tombê,|Meu chapéu caiu,
panama'm tonbe,|panamám tombê,|meu chapéu caiu,
sa ki dèyè ranmase'l pou mwen.|sa ki deié ramassél pu muên.|quem vem atrás, pegue-o para mim.""",'Traz "pou mwen" (para mim) e o possessivo "\'m".')
s('ht','Fèy o','0ysa27rZ3b8PENSdbRLRNa',"""
Fèy o,|féi ô,|Ó folhas,
sove lavi mwen nan men yo.|sôve laví muên nã men iô.|salvem minha vida das mãos deles.""",'Mostra "lavi mwen" (minha vida), com o possessivo depois do nome.','Canto tradicional do vodu haitiano. Início.')
s('ht','Frè Jak','s:Frè Jak chante kreyòl',"""
Frè Jak, Frè Jak,|fré jak, fré jak,|Irmão Jaques, irmão Jaques,
èske w ap dòmi?|éske uap dômi?|você está dormindo?
Klòch la ap sonnen,|klóch la ap sonên,|O sino está tocando,
ding, deng, dong.|ding, deng, dong.|dim, dem, dom.""",'Usa "ap" (ação em curso) e a pergunta com "èske".','Versão em crioulo de Frère Jacques.')

assert len(N)==18 and all(len(v)==3 for v in N.values())
D=json.load(open('/home/claude/c/cancoes.json'))
for c,v in N.items():
    D['trad'][c]=D['trad'][c][:3]+[x for x,w in v]
    titles=[x['t'] for x in D['trad'][c]]; assert len(set(titles))==6,(c,titles)
json.dump(D,open('/home/claude/c/cancoes.json','w'),ensure_ascii=False)
json.dump({c:[w for x,w in v] for c,v in N.items()},open('/home/claude/c/why2.json','w'),ensure_ascii=False)
p='/home/claude/w/index.html'; h=open(p).read()
h,n=re.subn(r'const CANCOES=\{.*?\};\n',lambda m:'const CANCOES=%s;\n'%json.dumps(D,ensure_ascii=False),h,count=1); assert n==1
open(p,'w').write(h)
print('ok',sum(len(v) for v in D['trad'].values()))
