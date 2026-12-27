import json
S={}
def s(c,t,i,l,n=''):
    u='https://open.spotify.com/track/'+i if i and ':' not in i else 'https://open.spotify.com/search/'+__import__('urllib.parse').parse.quote(i[2:])
    lines=[x.split('|') for x in l.strip().split('\n')]
    assert all(len(x)==3 for x in lines),(c,t)
    S.setdefault(c,[]).append({'t':t,'u':u,'exact':':' not in i,'n':n,'l':lines})
# EN
s('en','Twinkle Twinkle Little Star','3N6kzbnfpTPB5J9NAGc1rU',"""
Twinkle, twinkle, little star,|tuínkol, tuínkol, lítol star,|Brilha, brilha, estrelinha,
How I wonder what you are!|háu ai uânder uót iú ar!|como me pergunto o que você é!
Up above the world so high,|âp abâv dâ uârld sou rái,|Lá no alto, acima do mundo,
Like a diamond in the sky.|láik a dáiamond in dâ scái.|como um diamante no céu.""",'Jane Taylor, 1806.')
s('en','Row, Row, Row Your Boat','4ofg4Jc82bXC8PdoMrglgg',"""
Row, row, row your boat|rôu, rôu, rôu iór bôut|Reme, reme, reme seu barco
Gently down the stream.|djéntli dáun dâ strim.|suavemente rio abaixo.
Merrily, merrily, merrily, merrily,|mérili, mérili, mérili, mérili,|Alegremente, alegremente,
Life is but a dream.|láif iz bât a drim.|a vida é apenas um sonho.""")
s('en','Amazing Grace','3GSGNbOP8vpo0OYjdCHAXN',"""
Amazing grace, how sweet the sound|amêizin grêis, háu suít dâ sáund|Graça maravilhosa, que som doce,
That saved a wretch like me!|dét sêivd a rétch láik mi!|que salvou um miserável como eu!
I once was lost, but now am found,|ái uâns uóz lóst, bât náu ém fáund,|Eu estava perdido, mas fui achado,
Was blind, but now I see.|uóz bláind, bât náu ái si.|era cego, mas agora vejo.""",'Hino de John Newton, 1779. Primeira estrofe.')
# ES
s('es','Cielito Lindo','2ZegqzAJMApnXJCsXaEuwO',"""
De la Sierra Morena,|de la siêrra morêna,|Da Serra Morena,
cielito lindo, vienen bajando|siêlíto líndo, biênen barrándo|meu céu lindo, vêm descendo
un par de ojitos negros,|um par de orrítos négros,|um par de olhinhos negros,
cielito lindo, de contrabando.|siêlíto líndo, de contrabándo.|meu céu lindo, de contrabando.
¡Ay, ay, ay, ay! Canta y no llores,|ái, ái, ái, ái! cánta i no iôres,|Ai, ai, ai, ai! Cante e não chore,
porque cantando se alegran,|pórque cantándo se alégran,|porque cantando se alegram,
cielito lindo, los corazones.|siêlíto líndo, los corassônes.|meu céu lindo, os corações.""",'Quirino Mendoza y Cortés, 1882. Primeira estrofe e refrão.')
s('es','Los pollitos dicen','6UNVWLpZzQpQTwZyVRtsED',"""
Los pollitos dicen: pío, pío, pío,|los poiítos dícen: pío, pío, pío,|Os pintinhos dizem: piu, piu, piu,
cuando tienen hambre, cuando tienen frío.|cuándo tiênen âmbre, cuándo tiênen frío.|quando têm fome, quando têm frio.
La gallina busca el maíz y el trigo,|la gaiína búsca el maís i el trígo,|A galinha busca o milho e o trigo,
les da la comida y les presta abrigo.|les da la comída i les présta abrígo.|dá-lhes comida e dá-lhes abrigo.
Bajo sus dos alas, acurrucaditos,|bárro sus dos álas, acurrucadítos,|Debaixo das duas asas, encolhidinhos,
hasta el otro día duermen los pollitos.|ásta el ôtro día duêrmen los poiítos.|até o outro dia dormem os pintinhos.""",'Cantiga chilena tradicional.')
s('es','La cucaracha','3rgPxzkWK65kjWtP8pkRGL',"""
La cucaracha, la cucaracha,|la cucarátcha, la cucarátcha,|A barata, a barata,
ya no puede caminar,|ia no puéde caminár,|já não consegue andar,
porque no tiene, porque le falta|pórque no tiêne, pórque le fálta|porque não tem, porque lhe falta
una pata para andar.|úna páta pára andár.|uma pata para andar.""",'Canção popular; há muitas versões. Refrão da versão infantil.')
# FR
s('fr','Frère Jacques','4vtLMw7V9b6BdaevH2i8PS',"""
Frère Jacques, Frère Jacques,|frér jác, frér jác,|Irmão Tiago, irmão Tiago,
Dormez-vous ? Dormez-vous ?|dormê vú? dormê vú?|Está dormindo? Está dormindo?
Sonnez les matines ! Sonnez les matines !|sonê lê matín! sonê lê matín!|Toque as matinas! Toque as matinas!
Din, din, don ! Din, din, don !|dãn, dãn, dõ! dãn, dãn, dõ!|Dim, dim, dom! Dim, dim, dom!""")
s('fr','Au clair de la lune','20kFxf0qQlQxLiInbl8VVv',"""
Au clair de la lune,|ô clér de la lün,|Ao luar,
Mon ami Pierrot,|mõn amí pierrô,|meu amigo Pierrô,
Prête-moi ta plume|prét muá ta plüm|empreste-me sua pena
Pour écrire un mot.|pur ecrír ãn mô.|para escrever um bilhete.
Ma chandelle est morte,|ma chandél é mórt,|Minha vela apagou,
Je n'ai plus de feu ;|je né plü de fê;|não tenho mais fogo;
Ouvre-moi ta porte,|úvr muá ta pórt,|abra-me a porta,
Pour l'amour de Dieu.|pur lamúr de diê.|pelo amor de Deus.""",'Primeira estrofe.')
s('fr','Alouette','0AebTfWLeSJwYvfaPouOsp',"""
Alouette, gentille alouette,|aluét, jantí aluét,|Cotovia, gentil cotovia,
Alouette, je te plumerai.|aluét, je te plümerré.|cotovia, vou te depenar.
Je te plumerai la tête,|je te plümerré la tét,|Vou depenar tua cabeça,
Je te plumerai la tête,|je te plümerré la tét,|vou depenar tua cabeça,
Et la tête ! Et la tête !|ê la tét! ê la tét!|E a cabeça! E a cabeça!
Alouette ! Alouette ! Ah !|aluét! aluét! á!|Cotovia! Cotovia! Ah!""",'Primeira estrofe; as seguintes trocam a parte do corpo (le bec, les yeux, le cou).')
# IT
s('it','Fra Martino campanaro','5XdaD3Mk2DDtERGQjad4zA',"""
Fra Martino, campanaro,|fra martíno, campanáro,|Frei Martinho, sineiro,
dormi tu? Dormi tu?|dórmi tu? dórmi tu?|você está dormindo?
Suona le campane! Suona le campane!|suôna le campáne! suôna le campáne!|Toque os sinos! Toque os sinos!
Din don dan, din don dan.|din don dan, din don dan.|Dim, dom, dão.""")
s('it','Giro giro tondo','0YMdUDBqY5PwCm2TeWr4wT',"""
Giro giro tondo,|djíro djíro tôndo,|Gira, gira em roda,
casca il mondo,|cáscа il môndo,|cai o mundo,
casca la terra,|cáscа la térra,|cai a terra,
tutti giù per terra!|tútti djú per térra!|todos para o chão!""")
s('it','Santa Lucia','s:Santa Lucia canzone italiana',"""
Sul mare luccica l'astro d'argento,|sul máre lútchica lástro dardjênto,|No mar brilha o astro de prata,
placida è l'onda, prospero è il vento.|plátchida é lônda, próspero é il vênto.|a onda é mansa, o vento é favorável.
Venite all'agile barchetta mia,|veníte aládjile barkêtta mía,|Venham ao meu ágil barquinho,
Santa Lucia! Santa Lucia!|sânta lutchía! sânta lutchía!|Santa Luzia! Santa Luzia!""",'Versão italiana de Enrico Cossovich, 1849. Primeira estrofe.')
# DE
s('de','Alle meine Entchen','5FEoxxUi8fR3hgEfKf9agl',"""
Alle meine Entchen|ále máine éntchen|Todos os meus patinhos
schwimmen auf dem See,|chvímen áuf dêm zê,|nadam no lago,
Köpfchen in das Wasser,|képfchen in das váser,|a cabecinha na água,
Schwänzchen in die Höh.|chvéntschen in di rê.|o rabinho para o alto.""")
s('de','Hänschen klein','7DZDBmCavTKt4NaHvxKFh2',"""
Hänschen klein ging allein|rénschen cláin guing aláin|O pequeno Joãozinho saiu sozinho
in die weite Welt hinein.|in di váite vélt rináin.|pelo vasto mundo afora.
Stock und Hut steht ihm gut,|chtók unt rút chtêt im gút,|Bengala e chapéu lhe caem bem,
ist gar wohlgemut.|ist gar vôlguemût.|ele está bem contente.
Aber Mutter weinet sehr,|áber múter váinet zêr,|Mas a mamãe chora muito,
hat ja nun kein Hänschen mehr.|rát iá nun cáin rénschen mêr.|agora não tem mais o Joãozinho.
"Wünsch dir Glück!", sagt ihr Blick,|vünch dir glük, zákt ir blik,|"Boa sorte!", diz o olhar dela,
"kehr nur bald zurück!"|kêr nur balt tsurük!|"volte logo!".""",'Primeira estrofe.')
s('de','O Tannenbaum','24zCWIsjWldVBMPOSYMEtJ',"""
O Tannenbaum, o Tannenbaum,|ô tánenbaum, ô tánenbaum,|Ó pinheiro, ó pinheiro,
wie treu sind deine Blätter!|vi trói zint dáine bléter!|como são fiéis as tuas folhas!
Du grünst nicht nur zur Sommerzeit,|du grünst nicht nur tsur zómertsait,|Não és verde só no verão,
nein auch im Winter, wenn es schneit.|náin áurr im vínter, vén es chnáit.|mas também no inverno, quando neva.""",'Ernst Anschütz, 1824. Primeira estrofe.')
# TR
s('tr','Üsküdar\'a gider iken (Kâtibim)','732iYupTIcbEbOJtNumZgG',"""
Üsküdar'a gider iken aldı da bir yağmur.|üskidará guidér ikén aldê da bir iaamúr.|Indo para Üsküdar, caiu uma chuva.
Kâtibimin setresi uzun, eteği çamur.|kiatibimín setressí uzún, eteí tchamúr.|O casaco do meu escrivão é longo, a barra tem lama.
Kâtip uykudan uyanmış, gözleri mahmur.|kiatíp uikudán uianmêsh, guêzlerí mahmúr.|O escrivão acordou agora, de olhos sonolentos.
Kâtip benim, ben kâtibin, el ne karışır?|kiatíp bením, ben kiatibín, el ne karêshêr?|Ele é meu e eu sou dele; que têm os outros com isso?""",'Türkü tradicional de Istambul. Primeira estrofe.')
s('tr','Yağ satarım, bal satarım','468tijwwdygx4kAO3Jjfpi',"""
Yağ satarım, bal satarım,|iaa satarêm, bal satarêm,|Vendo manteiga, vendo mel,
Ustam ölmüş, ben satarım.|ustám ôlmîsh, ben satarêm.|meu mestre morreu, eu vendo.
Ustamın kürkü sarıdır,|ustamên kürkü sarêdêr,|O casaco de pele do mestre é amarelo,
Satsam on beş liradır.|satsám on besh liradêr.|se eu vendesse, daria quinze liras.
Zambak zumbak, dön arkana iyi bak!|zambák zumbák, dên arkaná iií bak!|Zambak zumbak, vire e olhe bem para trás!""",'Cantiga de roda (brincadeira parecida com o lenço-atrás).')
s('tr','Komşu komşu, hu hu','0UbHwwlOS04i2LJMocMP4N',"""
Komşu, komşu! Hu, hu!|komshú, komshú! hu, hu!|Vizinho, vizinho! Ô de casa!
Oğlun geldi mi? Geldi.|oolún gueldí mi? gueldí.|Seu filho chegou? Chegou.
Ne getirdi? İnci boncuk.|ne guetirdí? indjí bondjúk.|O que trouxe? Pérolas e miçangas.
Kime kime? Sana bana.|kimé kimé? saná baná.|Para quem? Para você e para mim.""",'Tekerleme (parlenda); há variantes.')
# PL
s('pl','Wlazł kotek na płotek','1oHAapCqcv571VA00yuPSg',"""
Wlazł kotek na płotek i mruga,|vlazú kótek na puótek i mrúga,|O gatinho subiu na cerca e pisca,
Ładna to piosenka, niedługa.|uádna to piossénka, nhedúga.|é uma canção bonita, não é longa.
Niedługa, niekrótka, lecz w sam raz,|nhedúga, nhekrútka, letch f sam raz,|Nem longa nem curta, do tamanho certo,
Zaśpiewaj, koteczku, jeszcze raz.|zashpiévai, kotétchku, iéshtche raz.|cante, gatinho, mais uma vez.""")
s('pl','Sto lat','32cdWUdANSfNk4t4VZDIig',"""
Sto lat, sto lat,|sto lat, sto lat,|Cem anos, cem anos,
niech żyje, żyje nam!|nherr jíie, jíie nam!|que viva, viva para nós!
Sto lat, sto lat,|sto lat, sto lat,|Cem anos, cem anos,
niech żyje, żyje nam!|nherr jíie, jíie nam!|que viva, viva para nós!
Jeszcze raz, jeszcze raz,|iéshtche raz, iéshtche raz,|Mais uma vez, mais uma vez,
niech żyje, żyje nam!|nherr jíie, jíie nam!|que viva, viva para nós!""",'O "parabéns" polonês.')
s('pl','Szła dzieweczka do laseczka','5ifPTA37KArbODMAJJwd4G',"""
Szła dzieweczka do laseczka,|shuá djevétchka do lassétchka,|Uma mocinha ia ao bosque,
do zielonego,|do jelonégo,|ao bosque verde,
napotkała myśliweczka,|napotkáua mishlivétchka,|encontrou um caçador,
bardzo szwarnego.|bárdzo shfarnégo.|muito bem-apessoado.""",'Canção popular da Silésia. Primeira estrofe.')
# RU
s('ru','Во поле берёза стояла','3wBOCxO0X4iFDfTO4cuGDr',"""
Во поле берёза стояла,|va póle biriôza staiála,|No campo havia uma bétula,
Во поле кудрявая стояла.|va póle kudriávaia staiála.|no campo ela estava, frondosa.
Люли, люли, стояла,|liúli, liúli, staiála,|Liuli, liuli, ali estava,
Люли, люли, стояла.|liúli, liúli, staiála.|liuli, liuli, ali estava.""",'Canção folclórica. Primeira estrofe.')
s('ru','Калинка','1XL3FqgcbzRjhXyqdofnMH',"""
Калинка, калинка, калинка моя!|kalínka, kalínka, kalínka maiá!|Viburnozinho, meu viburnozinho!
В саду ягода малинка, малинка моя!|f sadú iágada malínka, malínka maiá!|No jardim há framboesa, minha framboesinha!""",'Ivan Lariónov, 1860. Refrão.')
s('ru','В лесу родилась ёлочка','35w6EKpbJj7fXgTwQUYV7a',"""
В лесу родилась ёлочка,|v lissú radilás iôlatchka,|Na floresta nasceu um pinheirinho,
В лесу она росла,|v lissú aná raslá,|na floresta ele cresceu,
Зимой и летом стройная,|zimói i liétam stróinaia,|no inverno e no verão, esbelto
Зелёная была.|ziliônaia bylá.|e verde era.""",'Letra de Raisa Kudachova, 1903. Primeira estrofe.')
# UK
s('uk','Щедрик','3gQLoiG1MQre2bgIhByOSc',"""
Щедрик, щедрик, щедрівочка,|shchédryk, shchédryk, shchedrívotchka,|Shchedryk, cantiga de ano novo,
Прилетіла ластівочка,|pryletíla lástivotchka,|chegou voando uma andorinha,
Стала собі щебетати,|stála sobí shchebetáty,|começou a chilrear,
Господаря викликати:|hospodária vyklykáty:|a chamar o dono da casa:
«Вийди, вийди, господарю,|výidy, výidy, hospodáriu,|"Saia, saia, dono da casa,
Подивися на кошару,|podyvýsia na kosháru,|olhe o curral,
Там овечки покотились,|tam ovétchky pokotýlys,|lá as ovelhas deram cria,
А ягнички народились».|a iahnýtchky narodýlys.|e nasceram cordeirinhos".""",'Canto tradicional de ano novo, conhecido pelo arranjo de Leontóvytch ("Carol of the Bells"). Primeira parte.')
s('uk','Два півники','2EV38STIgzktLHbUnhZFDI',"""
Два півники, два півники|dva pívnyky, dva pívnyky|Dois galinhos, dois galinhos
горох молотили,|horóh molotýly,|debulhavam ervilhas,
Дві курочки-чубарочки|dvi kúrotchky tchubárotchky|duas galinhas de topete
до млина носили.|do mlýna nossýly.|levavam ao moinho.""",'Cantiga infantil. Primeira estrofe.')
s('uk','Ніч яка місячна','2EKG4ZbjvyzQfHaXVODfLY',"""
Ніч яка місячна, зоряна, ясная,|nitch iaká míssiatchna, zóriana, iásnaia,|Que noite de luar, estrelada e clara,
Видно, хоч голки збирай;|vydnó, hotch hólky zbyrái;|tão clara que dá para catar agulhas;
Вийди, коханая, працею зморена,|výidy, kohánaia, prátseiu zmórena,|saia, amada, cansada do trabalho,
Хоч на хвилиночку в гай.|hotch na hvylýnotchku v hái.|nem que seja um instante, até o bosque.""",'Mykhailo Staryts\'kyi, século XIX. Primeira estrofe.')
# EL
s('el','Φεγγαράκι μου λαμπρό','6yrHhnGEA0nItOsClSsRRf',"""
Φεγγαράκι μου λαμπρό,|fengaráki mu lambró,|Minha luazinha brilhante,
φέγγε μου να περπατώ,|fénge mu na perpató,|ilumine-me para eu caminhar,
να πηγαίνω στο σχολειό,|na piiéno sto sholió,|para eu ir à escola,
να μαθαίνω γράμματα,|na mathéno grámata,|para aprender as letras,
γράμματα σπουδάματα,|grámata spudámata,|letras e estudos,
του Θεού τα πράματα.|tu Theú ta prámata.|as coisas de Deus.""")
s('el','Βρέχει, χιονίζει','6sHm5d7YjlBcaD0vrQG3Z6',"""
Βρέχει, χιονίζει,|vréhi, hionízi,|Chove, neva,
τα μάρμαρα ποτίζει,|ta mármara potízi,|molha os mármores,
κι ο γέρος πάει στον μύλο|ki o iéros pái ston mílo|e o velho vai ao moinho
για να κοιμίσει το σκύλο.|ia na kimíssi to skílo.|para pôr o cachorro para dormir.""",'Parlenda; há variantes, e a gravação pode trazer outra.')
s('el','Κούνια μπέλα','71txOjOqKTft4zAAKif64B',"""
Κούνια μπέλα,|kúnia béla,|Balanço bonito,
έσπασε η κουτέλα.|éspasse i kutéla.|a testa bateu e rachou.
Και που θα βρούμε|ke pu tha vrúme|E onde vamos achar
άλλη κοπέλα;|áli kopéla?|outra menina?""",'Parlenda do balanço; há variantes.')
# AR
s('ar','طلع البدر علينا (Tala\'a al-badru)','16O8SogL6Z9q4NZ8TmXeLk',"""
طلع البدر علينا|tálaa al-bádru aláina|A lua cheia surgiu sobre nós
من ثنيات الوداع|min saniiáti l-uadáa|das colinas de Uadá
وجب الشكر علينا|uádjaba sh-shúkru aláina|cabe-nos agradecer
ما دعا لله داع|má daá lilláhi dáa|enquanto alguém invocar a Deus""",'Cântico religioso islâmico tradicional.')
s('ar','لما بدا يتثنى (Lamma bada)','3BhgD8Kun1fXSW1KYTfnEO',"""
لما بدا يتثنى|lâmma báda iatassánna|Quando surgiu, gingando,
حبي جماله فتنا|híbbi djamálu fatánna|a beleza do meu amor nos encantou
أمر ما بلحظه أسرنا|ámr ma bi-láhza assárna|algo num olhar nos cativou
غصن ثنى حين مال|ghúsnun sána hína mál|um ramo que se curva ao inclinar""",'Muwashah andaluz tradicional. Refrões "amán" omitidos.')
s('ar','يلا تنام ريما (Yalla tnam Rima)','64nURlDtuuHFBraXc827lf',"""
يلا تنام ريما|iálla tnám ríma|Que a Rima durma
يلا يجيها النوم|iálla idjíha n-nôm|que o sono venha a ela
يلا تحب الصلاة|iálla thêbb es-salá|que ela ame a oração
يلا تحب الصوم|iálla thêbb es-sôm|que ela ame o jejum""",'Acalanto do Levante, em dialeto; a gravação de Fairuz pode variar.')
# HE
s('he','הבה נגילה (Hava Nagila)','5YeICzpstTR9Ygbe1sVlCg',"""
הבה נגילה ונשמחה|háva naguíla venismehá|Vamos nos alegrar e ficar felizes
הבה נרננה ונשמחה|háva neranená venismehá|vamos cantar e ficar felizes
עורו, עורו אחים|úru, úru ahím|despertem, despertem, irmãos
בלב שמח|belév saméah|com o coração alegre""",'Letra de 1918. Os versos se repetem.')
s('he','שלום עליכם (Shalom Aleichem)','0LbUHTnGtCQdMndMJVJtsN',"""
שלום עליכם|shalóm aleihém|A paz esteja convosco
מלאכי השרת|mal'ahêi ha-sharét|anjos servidores
מלאכי עליון|mal'ahêi elión|anjos do Altíssimo
ממלך מלכי המלכים|mi-mélech malchêi ha-melahím|do Rei dos reis
הקדוש ברוך הוא|ha-kadósh barúch hu|o Santo, bendito seja""",'Canto de sexta à noite. Primeira estrofe.')
s('he','התקווה (Hatikva)','5T5GlzzxyJxdNc2B0RcChw',"""
כל עוד בלבב פנימה|kol od balêváv penímah|Enquanto no fundo do coração
נפש יהודי הומייה|néfesh iehudí homiiáh|vibrar uma alma judaica
ולפאתי מזרח קדימה|ul-fa'atêi mizráh kadímah|e em direção ao oriente
עין לציון צופייה|áin le-tsión tsofiiáh|um olhar se voltar para Sião""",'Hino de Israel, poema de N. H. Imber, século XIX. Primeira metade.')
# HI
s('hi','मछली जल की रानी है','7EMPMhJh3DcsIfUJOGygVg',"""
मछली जल की रानी है,|mátchli djal ki râni hei,|O peixe é a rainha da água,
जीवन उसका पानी है।|djívan uská pâni hei.|a vida dele é a água.
हाथ लगाओ, डर जाएगी,|hath lagáo, dar djaêgui,|Se tocar, ele se assusta,
बाहर निकालो, मर जाएगी।|báhar nikálo, mar djaêgui.|se tirar para fora, ele morre.""",'Parlenda infantil.')
s('hi','रघुपति राघव राजा राम','3Mkbto98lrcv3rXHJLZODf',"""
रघुपति राघव राजा राम,|raghupáti rághav rádja ram,|Senhor dos Raghu, rei Rama,
पतित पावन सीता राम।|patít pávan síta ram.|Sita-Rama, que purifica os caídos.
सीता राम, सीता राम,|síta ram, síta ram,|Sita Rama, Sita Rama,
भज प्यारे तू सीताराम।|bhadj piáre tu sítaram.|cante, querido, Sitaram.""",'Bhajan devocional tradicional.')
s('hi','ॐ जय जगदीश हरे','4rvn5djkLdm5AT6b58pVS5',"""
ॐ जय जगदीश हरे,|om djai djagadísh háre,|Om, glória ao Senhor do universo,
स्वामी जय जगदीश हरे।|suámi djai djagadísh háre.|Mestre, glória ao Senhor do universo.
भक्त जनों के संकट,|bhakt djanô ke sánkat,|As aflições dos devotos,
क्षण में दूर करे।|kshan mein dur kare.|ele afasta num instante.""",'Aarti, cerca de 1870. Primeira estrofe.')
# JA
s('ja','さくらさくら (Sakura)','7iWk4yhqSazPXlvIwHLuUt',"""
さくら さくら|sakurá sakurá|Cerejeiras, cerejeiras,
弥生の空は|iaiói no sorá ua|no céu de março,
見渡す限り|miuatássu kaguíri|até onde a vista alcança,
霞か雲か|kassumí ka kúmo ka|é névoa ou são nuvens?
匂いぞ出ずる|nioí zo izúru|O perfume se espalha.
いざや いざや|izaiá izaiá|Vamos, vamos
見にゆかん|mi ni iukán|vê-las.""",'Canção tradicional.')
s('ja','ふるさと (Furusato)','1Rq8ys4mmlpto0t5HCMuXk',"""
兎追いし かの山|usági oíshi kano iamá|A montanha onde eu caçava coelhos,
小鮒釣りし かの川|kobuná tsuríshi kano kauá|o rio onde eu pescava carpinhas,
夢は今も めぐりて|iumê ua íma mo meguríte|os sonhos ainda voltam,
忘れがたき 故郷|uasuregatáki furussáto|inesquecível terra natal.""",'Canção escolar de 1914. Primeira estrofe.')
s('ja','うさぎとかめ (Usagi to kame)','147yEaYJ7YWiBzP2qMhmLj',"""
もしもし かめよ かめさんよ|môshi môshi kame io kame-san io|Alô, alô, tartaruga, dona tartaruga,
せかいのうちで おまえほど|sekái no utchí de omaê rodô|em todo o mundo, ninguém como você
あゆみの のろい ものはない|aiúmi no norói monô ua nai|anda tão devagar.
どうして そんなに のろいのか|dôshite sonnáni norói no ka|Por que é tão lenta?""",'Cantiga de 1901 (fábula da lebre e da tartaruga). Primeira estrofe.')
# KO
s('ko','아리랑 (Arirang)','7f0j7rCVhMONm3AomCA6Rb',"""
아리랑 아리랑 아라리요|arirang arirang arariô|Arirang, Arirang, arariyo
아리랑 고개로 넘어간다|arirang gogueró nomogandá|você atravessa o passo de Arirang
나를 버리고 가시는 님은|narúl borigô gashinún nimún|meu amor, que me deixa e vai,
십리도 못 가서 발병 난다|shimnidô mot gasô balpiông nandá|terá dor nos pés antes de dez li.""",'Canção folclórica.')
s('ko','도라지 타령 (Doraji)','1p9lyezYpWoxJstpbsS7JA',"""
도라지 도라지 백도라지|doradji doradji pekdoradji|Campânula, campânula, campânula branca,
심심산천에 백도라지|shimshim santchoné pekdoradji|campânula branca da montanha profunda.
한두 뿌리만 캐어도|handu pûrimán keodô|Basta colher uma ou duas raízes
대바구니로 반실만 되누나|debaguniró panshilmán tuenuná|para encher meio cesto de bambu.""",'Canção folclórica. Primeira estrofe.')
s('ko','새야 새야 파랑새야','1hu4pKw07adAHAAjCORyGZ',"""
새야 새야 파랑새야|seia seia paransseia|Passarinho, passarinho azul,
녹두밭에 앉지 마라|nokdu batê andji mará|não pouse no campo de feijão-mungo.
녹두꽃이 떨어지면|nokdu kotchí torodjimión|Se as flores do feijão caírem,
청포장수 울고 간다|tchongpo djangsú ulgô gandá|o vendedor de gelatina irá embora chorando.""",'Cantiga ligada à revolta camponesa de 1894.')
# ZH
s('zh','茉莉花 (Mò lì huā)','45qsIvb5ZdD2ov5q4ajRY3',"""
好一朵美丽的茉莉花|hao i duô méi li de mô li huá|Que bela flor de jasmim,
好一朵美丽的茉莉花|hao i duô méi li de mô li huá|que bela flor de jasmim,
芬芳美丽满枝桠|fên fáng méi li man djr iá|perfumada e bela, enche os galhos,
又香又白人人夸|iôu xiáng iôu bái rén rén kuá|cheirosa e branca, todos a elogiam.
让我来将你摘下|ráng uô lái djiáng ni djái xiá|Deixe-me colher você
送给别人家|sông guêi biê rén djiá|para dar a outra família.
茉莉花呀茉莉花|mô li huá ia mô li huá|Jasmim, ó jasmim.""",'Canção folclórica de Jiangsu.')
s('zh','两只老虎 (Liǎng zhī lǎohǔ)','1jkoZ6QBf75FqFhM0Pm96W',"""
两只老虎，两只老虎，|liang djr lao hu, liang djr lao hu,|Dois tigres, dois tigres,
跑得快，跑得快，|páo de kuái, páo de kuái,|correm depressa, correm depressa,
一只没有眼睛，一只没有尾巴，|i djr méi iou ien djing, i djr méi iou uêi ba,|um não tem olhos, o outro não tem rabo,
真奇怪，真奇怪。|djên tchí guái, djên tchí guái.|que esquisito, que esquisito.""",'Melodia de Frère Jacques; a letra tem variantes.')
s('zh','送别 (Sòng bié)','s:送别 李叔同 合唱',"""
长亭外，古道边，|tcháng tíng uái, gu dao biên,|Além do pavilhão, junto à velha estrada,
芳草碧连天。|fáng tsao bi lién tiên.|a relva verde se une ao céu.
晚风拂柳笛声残，|uan fêng fú liou dí shêng tsán,|O vento da tarde move os salgueiros, a flauta se apaga,
夕阳山外山。|xí iáng shan uái shan.|o sol poente além das montanhas.""",'Letra de Li Shutong, c. 1915. Primeira estrofe.')
# AF
s('af','Sarie Marais','5Ejhcw4Z9Kn1yq18JU24IH',"""
My Sarie Marais is so ver van my af,|mei sári marê is sou fér fan mei af,|Minha Sarie Marais está tão longe de mim,
maar ek hoop haar weer te sien.|mar ek hôp har vîr te sin.|mas espero vê-la de novo.
Sy het in die wyk van die Mooirivier gewoon,|sei ret in di veik fan di môi-rifír rrevôn,|Ela morava na região do rio Mooi,
nog voor die oorlog het begin.|nórr fôr di ôrlorr ret berrín.|antes de a guerra começar.
O bring my t'rug na die ou Transvaal,|ô bring mei trürr na di ôu transfál,|Ah, leve-me de volta ao velho Transvaal,
daar waar my Sarie woon.|dar var mei sári vôn.|onde mora a minha Sarie.""",'Canção popular do início do século XX.')
s('af','Jan Pierewiet','0Ubq4mMJnrt7KIYzRs8aQ5',"""
Jan Pierewiet, Jan Pierewiet,|ian pírevit, ian pírevit,|Jan Pierewiet, Jan Pierewiet,
Jan Pierewiet, staan stil!|ian pírevit, stan stil!|Jan Pierewiet, fique parado!
Goeiemôre, my vrou,|rrúie-môre, mei frôu,|Bom dia, minha mulher,
hier is 'n soentjie vir jou.|rir is en súnki fir iôu.|aqui está um beijinho para você.
Goeiemôre, my man,|rrúie-môre, mei man,|Bom dia, meu marido,
daar is koffie in die kan.|dar is kófi in di kan.|há café no bule.""",'Canção de dança tradicional.')
s('af','Daar kom die Alibama','5L78rwt2TGKOQaNgjJl3pj',"""
Daar kom die Alibama,|dar kom di alibáma,|Lá vem o Alabama,
die Alibama, die kom oor die see.|di alibáma, di kom ôr di sî.|o Alabama vem pelo mar.
Nooi, nooi, die rietkooi nooi,|nôi, nôi, di rítkôi nôi,|Moça, moça, a cama de junco, moça,
die rietkooi is gemaak.|di rítkôi is rremák.|a cama de junco está pronta.""",'Ghoema tradicional da Cidade do Cabo.')
# HT
s('ht','Dodo titit','7yp0Ek3hNwSggDM3tRM7j1',"""
Dodo titit,|dodô titít,|Durma, pequenino,
krab nan kalalou.|krab nan kalalú.|o caranguejo está no ensopado de quiabo.
Si ou pa dodo,|si u pa dodô,|Se você não dormir,
chat la va manje w.|chat la va manjê u.|o gato vai te comer.""",'Acalanto tradicional; há variantes.')
s('ht','Ti zwazo','0VnwrTscyI0ge2Ej2Yvdah',"""
Ti zwazo, kote ou prale?|ti zuazô, kotê u pralê?|Passarinho, aonde você vai?
Mwen prale kay fiyèt Lalo.|muên pralê cai fiiét lalô.|Vou à casa da filha de Lalo.
Fiyèt Lalo konn manje timoun;|fiiét lalô kon manjê timún;|A filha de Lalo come crianças;
si ou ale l a manje w tou.|si u alê la manjê u tu.|se você for, ela te come também.
Brikolobrik, brikolobrik,|brikolobrík, brikolobrík,|Brikolobrik, brikolobrik,
rozinyòl manje kowosòl.|rozinhól manjê korossól.|o rouxinol come graviola.""",'Cantiga tradicional.')
s('ht','Choucoune','1qUZAL7RCK3a49pd4AbV65',"""
Dèyè yon gwo touf pengwen,|déié iôn gro tuf pengüén,|Atrás de uma grande moita de pinguim (planta),
lòt jou mwen kontre Choukoun.|lót ju muên kontrê chukún.|outro dia encontrei Choucoune.
Li souri lè li wè mwen,|li surí lé li ué muên,|Ela sorriu quando me viu,
mwen di: «Syèl! A la bèl moun!»|muên di: siél! a la bél mun!|eu disse: "Céus! Que bela pessoa!".""",'Poema de Oswald Durand, 1883. Trecho inicial; a gravação pode ser instrumental.')
A={'en':[('Adele – Someone Like You','1zwMYTA5nlNjZxYrvBB2pV'),('Adele – Hello','62PaSfnXSMyLshYJrlTuL3')],'es':[('Shakira – Antología','0KAqMRUSZwzG3dZLdDA4eH')],'fr':[('Édith Piaf – La vie en rose','3lAun9V0YdTlCSIEXPvfsY')],
'it':[('Laura Pausini – La solitudine','5bxQHscWvyaQbm37igKP4K'),('Eros Ramazzotti – Più bella cosa','0KligwQn4Iy344p2Q5m6k6')],'de':[('Nena – 99 Luftballons','2IJftBfq7pJ43tfnOR0RB3')],'tr':[('Tarkan – Şımarık','6vEL7E8TGzrxuxbrgdlkLL')],
'pl':[('Dawid Podsiadło – Małomiasteczkowy','77vLpSAMNzeYL4EBeZxWqI')],'ru':[('Кино – Группа крови','4iRg9tHDgmRPvv56IC46Pl')],'uk':[('Океан Ельзи – Обійми','5561HkcMU0A4i3D6Tlsxhe')],'ar':[('Fairuz – نسم علينا الهوى','7ACbN8PREljuTkO83bf3ik')],
'he':[('Ofra Haza – Im Nin\'alu','5PomJFkGwOHkrk0Rfs2DnH')],'hi':[('Lata Mangeshkar – Lag Ja Gale','5Y5c5bJK0O7KJDDAYKkppH')],'ja':[('坂本九 – 上を向いて歩こう','0EYKtEb2mKXxlnMD6aqYig')],'ko':[('IU – 밤편지','3P3UA61WRQqwCXaoFOTENd')],
'zh':[('邓丽君 – 月亮代表我的心','1V6yCSlNoDirpXDK7Hesef')],'af':[('Kurt Darren – Kaptein','2dN6ZxgmN21aRTNeDDI4qB')],'ht':[('Emeline Michel – A.K.I.K.O.','2OoiMQ6sbn2eCBPqt7Jtwu')]}
A={c:[[n,'https://open.spotify.com/track/'+i] for n,i in v] for c,v in A.items()}
A['el']=[['Νάνα Μούσχουρη (busca)','https://open.spotify.com/search/'+__import__('urllib.parse').parse.quote('Νάνα Μούσχουρη')]]
for c in S:
    for x in S[c]:
        for l in x['l']: l[1]=l[1].replace('cáscа','cásca')
assert len(S)==18 and all(len(v)==3 for v in S.values())
json.dump({'trad':S,'art':A},open('cancoes.json','w'),ensure_ascii=False)
print(sum(len(v) for v in S.values()),sum(len(x['l']) for v in S.values() for x in v))

# app
import re
W='/home/claude/w/index.html'; h=open(W).read()
h=re.sub(r'/\*CANCOES\*/.*?/\*FIM CANCOES\*/\n','',h,flags=re.S)
js='/*CANCOES*/\nconst CANCOES=%s;\n'%json.dumps({'trad':S,'art':A},ensure_ascii=False)
js+='''function letras(){const c=lc(),T=CANCOES.trad[c]||[],ar=CANCOES.art[c]||[],p=prog.cz||(prog.cz={p:true,t:true});
 const chk=(k,r)=>h('label',{style:'display:inline-block;margin-right:12px'},h('input',{type:'checkbox',style:'width:auto',checked:!!p[k],onchange:e=>{p[k]=e.target.checked;save('pg_'+course.id,prog);render()}}),' '+r);
 const link=(u,t)=>h('a',{href:u,target:'_blank',rel:'noopener',style:'color:var(--b)'},t);
 return h('div',{},h('h3',{},'Letras'),h('p',{},chk('p','Pronúncia aportuguesada'),chk('t','Tradução')),
  T.map(m=>sec(m.t,'',h('p',{},link(m.u,m.exact?'▶ Ouvir no Spotify':'▶ Buscar no Spotify')),m.n?h('p',{class:'mut'},m.n):'',m.l.map(x=>h('div',{style:'margin:10px 0'},h('div',{dir:'auto'},h('b',{},x[0])),p.p?h('div',{class:'mut'},x[1]):'',p.t?h('div',{},h('i',{},x[2])):'')))),
  h('h3',{},'Artistas (somente link)'),ar.map(a=>h('p',{},link(a[1],'▶ '+a[0]))))}
/*FIM CANCOES*/
'''
h=h.replace('/*FIM EXTRA*/\n','/*FIM EXTRA*/\n'+js,1)
assert js in h
old="h('h3',{},'Artistas'),m[0].map"
if old in h: h=h.replace(old,"letras(),h('h3',{},'Mais artistas e cantigas (busca)'),m[0].map",1)
assert 'letras(),' in h
open(W,'w').write(h)

# planilhas
import openpyxl
from openpyxl.styles import Font,Alignment,PatternFill
def aba(wb):
    if 'Letras' in wb.sheetnames: del wb['Letras']
    ws=wb.create_sheet('Letras'); ws.append(['Idioma','Música','Linha','Original','Pronúncia aportuguesada','Tradução','Link Spotify','Observação'])
    N={'en':'Inglês','es':'Espanhol','fr':'Francês','it':'Italiano','de':'Alemão','tr':'Turco','pl':'Polonês','ru':'Russo','uk':'Ucraniano','el':'Grego','ar':'Árabe','he':'Hebraico','hi':'Hindi','ja':'Japonês','ko':'Coreano','zh':'Mandarim','af':'Africâner','ht':'Crioulo haitiano'}
    for c,v in S.items():
        for m in v:
            for i,x in enumerate(m['l']):
                ws.append([N[c],m['t'],i+1,*x,m['u'] if i==0 else '',m['n'] if i==0 else ''])
                if i==0: ws.cell(ws.max_row,7).hyperlink=m['u']; ws.cell(ws.max_row,7).style='Hyperlink'
        for n,u in A[c]:
            ws.append([N[c],n,'','(somente link)','','',u,'Letra protegida: não reproduzida']); ws.cell(ws.max_row,7).hyperlink=u; ws.cell(ws.max_row,7).style='Hyperlink'
    for x in ws[1]: x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='1F4E78')
    for k,w in zip('ABCDEFGH',(16,34,6,48,48,52,40,44)): ws.column_dimensions[k].width=w
    for r in ws.iter_rows(min_row=2):
        for x in r: x.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='D2'; ws.auto_filter.ref=ws.dimensions
import os
os.makedirs('/home/claude/rel/v3.3',exist_ok=True)
wb=openpyxl.Workbook(); wb.remove(wb.active); aba(wb); wb.save('/home/claude/rel/v3.3/Musicas_Idiomas_do_Mundo_v3.3.xlsx')
for src,dst in (('/home/claude/m/Matriz_Didatica_Idiomas_do_Mundo.xlsx',None),('/home/claude/rel/v3.2/Estrutura_APK_Idiomas_do_Mundo.xlsx','/home/claude/rel/v3.3/Estrutura_APK_Idiomas_do_Mundo_v3.3.xlsx')):
    wb=openpyxl.load_workbook(src); aba(wb); wb.save(dst or src)
