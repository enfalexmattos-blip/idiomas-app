# letra;nome;som para brasileiro;palavra;leitura;sentido   (itens separados por |)
def L(s): return [i.split(';') for i in s.strip().replace('\n','|').split('|') if i]
A={}
A['ru']=L("""А;a;a de casa;арбуз;arbús;melancia|К;ka;k;кот;kot;gato|М;em;m;мама;máma;mãe|О;o;ó (sem acento soa a);окно;aknó;janela|Т;te;t;там;tam;lá
Б;be;b;банан;banán;banana|Д;de;d;дом;dom;casa|Е;ie;ie;ель;iel;abeto|Н;en;n;нос;nos;nariz|С;es;ss;сок;sok;suco
В;ve;v;вода;vadá;água|Р;er;r vibrado;рука;ruká;mão|У;u;u;утка;útka;pato|П;pe;p;папа;pápa;papai|И;i;i;игра;igrá;jogo
Л;el;l;лампа;lámpa;lâmpada|Г;ge;g de gato;гора;gará;montanha|З;ze;z;зима;zimá;inverno|Я;ia;ia;яблоко;iáblaka;maçã|Ы;y;som entre i e u;сыр;syr;queijo
Ё;io;io;ёж;ioj;ouriço|Ж;je;j de já;жук;juk;besouro|Й;i kratkoie;i curto;йод;iod;iodo|Ф;ef;f;флаг;flak;bandeira|Х;kha;rr raspado;хлеб;khliep;pão
Ц;tse;ts;цирк;tsyrk;circo|Ч;tche;tch;чай;tchai;chá|Ш;cha;ch duro;школа;chkóla;escola|Щ;chtcha;ch longo e suave;щука;chúka;lúcio (peixe)|Ю;iu;iu;юг;iuk;sul
Ь;sinal brando;não tem som: amacia a consoante anterior;соль;sol;sal|Ъ;sinal duro;não tem som: separa;объект;abiékt;objeto|Э;e;é;это;éta;isto""")
A['uk']=L("""А;a;a;ананас;ananás;abacaxi|К;ka;k;кіт;kit;gato|М;em;m;мама;máma;mãe|О;o;ó;око;óko;olho|Т;te;t;тато;táto;pai
Б;be;b;банан;banán;banana|Д;de;d;дім;dim;casa|Е;e;é;екран;ekrán;tela|Н;en;n;ніс;nis;nariz|С;es;ss;сік;sik;suco
В;ve;v/u;вода;vodá;água|Р;er;r vibrado;рука;ruká;mão|У;u;u;урок;urók;aula|П;pe;p;пес;pes;cachorro|І;i;i;імла;imlá;névoa
Л;el;l;ліс;lis;floresta|Г;he;h aspirado;гора;horá;montanha|Ґ;ge;g de gato;ґудзик;gúdzyk;botão|И;y;som entre i e ê;риба;rýba;peixe|З;ze;z;зима;zymá;inverno
Я;ia;ia;яблуко;iábluko;maçã|Є;ie;ie;єнот;ienót;guaxinim|Ї;ii;ií;їжак;ijak;ouriço|Ж;je;j de já;жук;juk;besouro|Й;iot;i curto;йогурт;ióhurt;iogurte
Ф;ef;f;фото;fóto;foto|Х;kha;rr raspado;хліб;khlib;pão|Ц;tse;ts;цукор;tsúkor;açúcar|Ч;tche;tch;чай;tchai;chá|Ш;cha;ch;школа;chkóla;escola
Щ;chtcha;chtch;щука;chtchúka;lúcio (peixe)|Ь;sinal brando;amacia a consoante;сіль;sil;sal|Ю;iu;iu;юнак;iunák;rapaz""")
A['el']=L("""Α α;alfa;a;αυτί;aftí;orelha|Μ μ;mi;m;μαμά;mamá;mamãe|Ο ο;ómicron;ó;όχι;ókhi;não|Τ τ;taf;t;τυρί;tirí;queijo|Ι ι;iota;i;ιδέα;idéa;ideia
Β β;vita;v;βιβλίο;vivlío;livro|Γ γ;gama;g raspado suave (antes de e/i soa i);γάτα;gháta;gato|Δ δ;delta;th de 'this';δέντρο;dhéndro;árvore|Ε ε;épsilon;é;ένα;éna;um|Ν ν;ni;n;νερό;neró;água
Ζ ζ;zita;z;ζώο;zóo;animal|Η η;ita;i;ήλιος;ílios;sol|Θ θ;thita;th de 'think';θάλασσα;thálassa;mar|Κ κ;kapa;k;καφές;kafés;café|Λ λ;lamda;l;λεμόνι;lemóni;limão
Ξ ξ;ksi;ks;ξύλο;ksílo;madeira|Π π;pi;p;πόρτα;pórta;porta|Ρ ρ;ro;r vibrado;ρόδα;ródha;roda|Σ σ ς;sigma;ss;σπίτι;spíti;casa|Υ υ;ípsilon;i;ύπνος;ípnos;sono
Φ φ;fi;f;φως;fos;luz|Χ χ;khi;rr raspado;χέρι;khéri;mão|Ψ ψ;psi;ps;ψωμί;psomí;pão|Ω ω;ômega;ó;ώρα;óra;hora""")
A['he']=L("""א;álef;sem som próprio: leva a vogal;אבא;ába;papai|ב;bet/vet;b ou v;בית;báit;casa|ג;guímel;g de gato;גמל;gamál;camelo|ד;dálet;d;דג;dag;peixe|ה;hê;h aspirado;הר;har;montanha
ו;vav;v, o ou u;ורד;véred;rosa|ז;záin;z;זאב;zeév;lobo|ח;khet;rr raspado;חלב;khaláv;leite|ט;tet;t;טלפון;télefon;telefone|י;iod;i;יד;iad;mão
כ ך;kaf/khaf;k ou rr;כלב;kélev;cachorro|ל;lámed;l;לחם;lékhem;pão|מ ם;mem;m;מים;máim;água|נ ן;nun;n;נר;ner;vela|ס;sámekh;ss;ספר;séfer;livro
ע;áin;som de garganta, quase mudo;עץ;ets;árvore|פ ף;pê/fê;p ou f;פרח;pérakh;flor|צ ץ;tsádi;ts;ציפור;tsipór;pássaro|ק;qof;k;קוף;kof;macaco|ר;resh;r de garganta;ראש;rosh;cabeça
ש;shin/sin;ch ou ss;שמש;shémesh;sol|ת;tav;t;תפוח;tapúakh;maçã""")
A['ar']=L("""ا;álif;a longo;أب;ab;pai|ب;ba;b;باب;bab;porta|ت;ta;t;تمر;tamr;tâmara|ث;tha;th de 'think';ثلج;thalj;neve|ج;jim;j/dj;جمل;jámal;camelo
ح;ḥa;h forte e soprado;حليب;halíb;leite|خ;kha;rr raspado;خبز;khubz;pão|د;dal;d;دار;dar;casa|ذ;dhal;th de 'this';ذهب;dháhab;ouro|ر;ra;r vibrado;رأس;ra's;cabeça
ز;zay;z;زيت;zayt;óleo|س;sin;ss;سمك;sámak;peixe|ش;shin;ch;شمس;shams;sol|ص;sad;ss enfático;صباح;sabáh;manhã|ض;dad;d enfático;ضوء;daw';luz
ط;ta' enfático;t enfático;طالب;tálib;estudante|ظ;dha' enfático;dh enfático;ظهر;dhuhr;meio-dia|ع;ayn;som apertado na garganta;عين;ayn;olho|غ;ghayn;r francês;غرفة;ghúrfa;quarto|ف;fa;f;فم;fam;boca
ق;qaf;k no fundo da garganta;قمر;qámar;lua|ك;kaf;k;كتاب;kitáb;livro|ل;lam;l;لبن;lában;leite coalhado|م;mim;m;ماء;ma';água|ن;nun;n;نار;nar;fogo
ه;ha;h suave;هلال;hilál;lua crescente|و;waw;u ou w;ورد;ward;rosa|ي;ya;i ou y;يد;yad;mão""")
A['hi']=L("""अ;a;a curto;अनार;anár;romã|आ;á;a longo;आम;ám;manga|इ;i;i curto;इमली;ímli;tamarindo|ई;í;i longo;ईख;íkh;cana|उ;u;u curto;उल्लू;úllu;coruja
ऊ;ú;u longo;ऊन;ún;lã|ऋ;ri;ri;ऋषि;ríshi;sábio|ए;e;ê;एक;ek;um|ऐ;ai;é aberto;ऐनक;ainak;óculos|ओ;o;ô;ओस;os;orvalho
औ;au;ó aberto;औरत;aurat;mulher|क;ka;k;कमल;kamal;lótus|ख;kha;k com sopro;खत;khat;carta|ग;ga;g;घर;ghar;casa|घ;gha;g com sopro;घड़ी;gharí;relógio
च;tcha;tch;चम्मच;tchámmatch;colher|छ;tchha;tch com sopro;छत;tchhat;teto|ज;dja;dj;जल;djal;água|झ;djha;dj com sopro;झंडा;djhandá;bandeira|ट;ṭa;t com a língua dobrada;टमाटर;tamátar;tomate
ठ;ṭha;ṭ com sopro;ठंड;thand;frio|ड;ḍa;d com a língua dobrada;डाक;ḍák;correio|ढ;ḍha;ḍ com sopro;ढोल;ḍhol;tambor|ण;ṇa;n com a língua dobrada;बाण;báṇ;flecha|त;ta;t nos dentes;तारा;tára;estrela
थ;tha;t com sopro;थाली;tháli;prato|द;da;d nos dentes;दूध;dúdh;leite|ध;dha;d com sopro;धन;dhan;riqueza|न;na;n;नल;nal;torneira|प;pa;p;पानी;páni;água
फ;pha;p com sopro/f;फल;phal;fruta|ब;ba;b;बस;bas;ônibus|भ;bha;b com sopro;भालू;bhálu;urso|म;ma;m;माँ;mãn;mãe|य;ya;i;यात्रा;yátra;viagem
र;ra;r vibrado;रोटी;róṭi;pão|ल;la;l;लड़का;larká;menino|व;va;v/w;वन;van;floresta|श;sha;ch;शेर;sher;leão|ष;ṣa;ch com a língua dobrada;षट्कोण;shatkoṇ;hexágono
स;sa;ss;सेब;seb;maçã|ह;ha;h aspirado;हाथी;háthi;elefante""")
# corrige exemplo de ग
A['hi'][13]=['ग','ga','g','गाय','gái','vaca']
def kana(chs,rom,words):
    return [[c,r,'soa '+r.replace('shi','chi').replace('chi','tchi') if False else r,*w.split(';')] for c,r,w in zip(chs,rom,words)]
JA="""あ a あめ;áme;chuva|い i いぬ;inu;cachorro|う u うみ;úmi;mar|え e えき;êki;estação|お o おちゃ;otchá;chá
か ka かさ;kássa;guarda-chuva|き ki き;ki;árvore|く ku くち;kutchi;boca|け ke けむり;kemuri;fumaça|こ ko こども;kodomo;criança
さ sa さかな;sakana;peixe|し shi しお;shiô;sal|す su すし;sushí;sushi|せ se せかい;sekai;mundo|そ so そら;sora;céu
た ta たまご;tamagô;ovo|ち chi ちず;tchízu;mapa|つ tsu つき;tsuki;lua|て te て;te;mão|と to とり;tori;pássaro
な na なつ;natsu;verão|に ni にく;niku;carne|ぬ nu ぬの;nuno;tecido|ね ne ねこ;nêko;gato|の no のり;nôri;alga
は ha はな;haná;flor|ひ hi ひと;hito;pessoa|ふ fu ふね;fune;barco|へ he へや;heiá;quarto|ほ ho ほし;hôshi;estrela
ま ma まど;mádo;janela|み mi みず;mizu;água|む mu むし;múshi;inseto|め me め;me;olho|も mo もも;momo;pêssego
や ya やま;iamá;montanha|ゆ yu ゆき;iukí;neve|よ yo よる;iorú;noite|ら ra らくだ;rakudá;camelo|り ri りんご;ringô;maçã
る ru くるま;kurumá;carro|れ re れきし;rekishí;história|ろ ro ろうそく;rôssoku;vela|わ wa わたし;watashi;eu|を wo (partícula) ほんをよむ;rrôn o iomu;ler um livro
ん n ほん;rrôn;livro"""
A['ja']=[]
for i in JA.replace('\n','|').split('|'):
    c,r,w=i.split(' ',2)
    if r=='wo': w='ほんをよむ;rrôn o iomu;ler um livro'
    A['ja'].append([c,r,{'shi':'chi (como em “xícara”)','chi':'tchi','tsu':'tsu','fu':'fu suave','wo':'o','ha':'rra','hi':'rri','he':'rre','ho':'rro','ya':'ia','yu':'iu','yo':'iô','wa':'ua','n':'n nasal','ra':'r fraco, como em “caro”'}.get(r,r),*w.split(';')])
A['ko']=L("""ㅏ;a;a;아이;ái;criança|ㅓ;eo;ó aberto;어머니;ómoni;mãe|ㅗ;o;ô;오이;ôi;pepino|ㅜ;u;u;우유;uiú;leite|ㅡ;eu;u sem arredondar os lábios;그림;kurim;desenho
ㅣ;i;i;이;i;dente|ㄱ;giyeok;g/k;가방;kabang;bolsa|ㄴ;nieun;n;나무;namu;árvore|ㄷ;digeut;d/t;다리;tari;ponte/perna|ㄹ;rieul;r/l;라면;ramión;lámen
ㅁ;mieum;m;물;mul;água|ㅂ;bieup;b/p;바다;pada;mar|ㅅ;siot;ss;사과;sagua;maçã|ㅇ;ieung;mudo no início, ng no fim;강;kang;rio|ㅈ;jieut;dj/tch;자동차;tchadongtcha;carro
ㅑ;ya;ia;야구;iagu;beisebol|ㅕ;yeo;ió;여자;iódja;mulher|ㅛ;yo;iô;요리;iôri;culinária|ㅠ;yu;iu;유리;iuri;vidro|ㅐ;ae;é;개;ké;cachorro
ㅔ;e;ê;게;kê;caranguejo|ㅊ;chieut;tch soprado;차;tcha;chá/carro|ㅋ;kieuk;k soprado;코;kô;nariz|ㅌ;tieut;t soprado;토끼;tôkki;coelho|ㅍ;pieup;p soprado;포도;pôdo;uva
ㅎ;hieut;rr suave;하늘;rrânul;céu|ㄲ;ssang-giyeok;k tenso;꽃;kôt;flor|ㄸ;ssang-digeut;t tenso;딸;tal;filha|ㅃ;ssang-bieup;p tenso;빵;pang;pão|ㅆ;ssang-siot;ss tenso;쌀;ssal;arroz
ㅉ;ssang-jieut;tch tenso;짜다;tchada;salgado""")
A['zh']=L("""b;bo;p sem sopro;爸爸;bàba;papai|p;po;p com sopro;朋友;péngyou;amigo|m;mo;m;妈妈;māma;mamãe|f;fo;f;饭;fàn;comida|a;a;a;啊;a;ah
d;de;t sem sopro;大;dà;grande|t;te;t com sopro;他;tā;ele|n;ne;n;你;nǐ;você|l;le;l;来;lái;vir|i;i;i;一;yī;um
g;ge;k sem sopro;哥哥;gēge;irmão mais velho|k;ke;k com sopro;口;kǒu;boca|h;he;rr;好;hǎo;bom|u;u;u;五;wǔ;cinco|ü;ü;i com lábios de u;鱼;yú;peixe
j;ji;dj suave;家;jiā;casa|q;qi;tch com sopro;七;qī;sete|x;xi;ch suave (xi);小;xiǎo;pequeno|o;o;ô/uô;我;wǒ;eu|e;e;som entre ê e â;喝;hē;beber
zh;zhi;dj com a língua enrolada;中;zhōng;meio|ch;chi;tch com a língua enrolada;茶;chá;chá|sh;shi;ch com a língua enrolada;水;shuǐ;água|r;ri;r enrolado, quase j;人;rén;pessoa|z;zi;dz;再见;zàijiàn;até logo
c;ci;ts com sopro;菜;cài;verdura/prato|s;si;ss;三;sān;três|y;yi;i;月;yuè;lua|w;wu;u;王;wáng;rei|ai;ai;ai;爱;ài;amar
ei;ei;êi;杯;bēi;copo|ao;ao;au;猫;māo;gato|ou;ou;ôu;狗;gǒu;cachorro|an;an;an;山;shān;montanha|en;en;ân;门;mén;porta
ang;ang;ang (nasal aberto);忙;máng;ocupado|eng;eng;âng;风;fēng;vento|ong;ong;ung;红;hóng;vermelho|er;er;âr;二;èr;dois|mā má mǎ mà;os 4 tons;alto, sobe, desce e sobe, desce;妈 麻 马 骂;mā má mǎ mà;mãe, cânhamo, cavalo, xingar""")
A['de']=L("""A a;a;a;Apfel;ápfel;maçã|M m;em;m;Mama;máma;mamãe|O o;o;ô/ó;Oma;ôma;vovó|T t;te;t com sopro;Tee;tê;chá|I i;i;i;Igel;ígel;ouriço
B b;be;b (no fim soa p);Buch;bukh;livro|D d;de;d (no fim soa t);Dach;dakh;telhado|E e;e;ê, e quase mudo no fim;Esel;êzel;burro|N n;en;n;Nase;náze;nariz|S s;es;z antes de vogal;Sonne;zône;sol
F f;ef;f;Fisch;fich;peixe|L l;el;l;Löwe;lôeve;leão|R r;er;r de garganta;Rose;rôze;rosa|U u;u;u;Uhr;úr;relógio|H h;ha;rr suave;Haus;háus;casa
G g;gue;g de gato;Gabel;gábel;garfo|K k;ka;k;Kind;kint;criança|W w;ve;v;Wasser;vássa;água|Z z;tset;ts;Zug;tsuk;trem|P p;pe;p;Puppe;púpe;boneca
C c;tse;k/ts (palavras estrangeiras);Computer;kompiúter;computador|J j;iot;i;Ja;iá;sim|V v;fau;f;Vogel;fôguel;pássaro|Q q;ku;com u soa kv;Quelle;kvéle;fonte|X x;iks;ks;Taxi;táksi;táxi
Y y;üpsilon;ü/i;Yacht;iakht;iate|Ä ä;a-umlaut;é;Äpfel;épfel;maçãs|Ö ö;o-umlaut;ê com lábios de ô;Öl;ôl;óleo|Ü ü;u-umlaut;i com lábios de u;Über;üba;sobre|ß;eszett;ss;Fuß;fús;pé
ch;tse-há;x suave (ich) ou rr (ach);Milch;milch;leite|sch;es-tse-há;ch;Schule;chúle;escola|ei;ei;ai;Eis;ais;sorvete|ie;ie;i longo;Biene;bíne;abelha|eu;eu;ói;Eule;óile;coruja""")
A['tr']=L("""A a;a;a;at;at;cavalo|N n;ne;n;nar;nar;romã|E e;e;é;el;el;mão|T t;te;t;taş;tach;pedra|İ i;i com ponto;i;inek;inék;vaca
L l;le;l;limon;limón;limão|K k;ke;k;kedi;kedí;gato|I ı;i sem ponto;som entre â e u;ışık;âchâk;luz|M m;me;m;muz;muz;banana|O o;o;ó;ot;ot;capim
R r;re;r fraco;renk;renk;cor|U u;u;u;un;un;farinha|S s;se;ss;su;su;água|Ö ö;ö;ê com lábios de ô;örnek;êrnek;exemplo|Ü ü;ü;i com lábios de u;üzüm;üzüm;uva
B b;be;b;balık;balâk;peixe|D d;de;d;dağ;daa;montanha|Y y;ye;i;yol;iól;caminho|Z z;ze;z;zil;zil;campainha|Ş ş;şe;ch;şeker;chekér;açúcar
C c;ce;dj;cam;djam;vidro|Ç ç;çe;tch;çay;tchai;chá|G g;ge;g de gato;göz;guêz;olho|Ğ ğ;yumuşak ge;quase mudo: alonga a vogal;yağ;iaa;óleo|H h;he;rr suave;hava;havá;ar/tempo
P p;pe;p;para;pará;dinheiro|F f;fe;f;fil;fil;elefante|V v;ve;v;vazo;vazô;vaso|J j;je;j de já;jeton;jetôn;ficha""")
A['pl']=L("""A a;a;a;auto;áuto;carro|M m;em;m;mama;máma;mamãe|O o;o;ó;okno;ókno;janela|T t;te;t;tata;táta;papai|E e;e;é;ekran;ékran;tela
K k;ka;k;kot;kot;gato|D d;de;d;dom;dom;casa|I i;i;i;igła;ígua;agulha|L l;el;l;las;las;floresta|U u;u;u;ucho;úkho;orelha
N n;en;n;nos;nos;nariz|S s;es;ss;ser;ser;queijo|B b;be;b;but;but;sapato|P p;pe;p;pies;piés;cachorro|R r;er;r vibrado;ryba;rýba;peixe
W w;vu;v;woda;vóda;água|Y y;igrek;som entre i e ê;syn;syn;filho|Z z;zet;z;zupa;zúpa;sopa|J j;iot;i;jajko;iáiko;ovo|Ł ł;eu;u de “mau”;łódź;uútch;barco
C c;tse;ts;cebula;tsebúla;cebola|G g;gie;g de gato;góra;gúra;montanha|H h;ha;rr;herbata;rrerbáta;chá|F f;ef;f;foka;fóka;foca|Ó ó;o fechado;u;ósemka;ussémka;o número oito
Ą ą;a nasal;on;wąż;vonsh;cobra|Ę ę;e nasal;en;ręka;rénka;mão|Ć ć;cie;tch suave;ćma;tchma;mariposa|Ń ń;eń;nh;koń;konh;cavalo|Ś ś;eś;ch suave;środa;chróda;quarta-feira
Ź ź;ziet;j suave;źrebak;jrébak;potro|Ż ż;żet;j de já;żaba;jába;sapo|sz;es-zet;ch;szkoła;chkóua;escola|cz;ce-zet;tch;czas;tchas;tempo|rz;er-zet;j;rzeka;jéka;rio""")
A['ht']=L("""a;a;a;ami;ami;amigo|m;em;m;manman;mã-mã;mãe|p;pe;p;papa;papá;pai|l;el;l;lakay;lakái;em casa|i;i;i;isit;issít;aqui
t;te;t;tab;tab;mesa|e;e;ê;ede;êde;ajudar|k;ka;k;kay;kai;casa|o;o;ô;dlo;dlô;água|n;en;n;nen;nen;nariz
è;e aberto;é;mèsi;méssi;obrigado|ò;o aberto;ó;pòt;pót;porta|an;an;ã;anpil;ãpíl;muito|on;on;õ;bon;bõ;bom|en;en;ẽ;pen;pẽ;pão
ou;ou;u;ou;u;você|ch;che;ch;chat;chat;gato|j;ji;j;jou;ju;dia|s;es;ss (sempre);solèy;soléi;sol|y;igrèk;i curto;yo;iô;eles
w;doub ve;u curto;wi;uí;sim|r;er;r suave de garganta;rad;rad;roupa|g;ge;g de gato;gato;gatô;bolo|b;be;b;bato;batô;barco|d;de;d;de;dê;dois
f;ef;f;fi;fi;filha|v;ve;v;vil;vil;cidade|z;zed;z;zwazo;zuazô;pássaro|ng;eng;ng;bilding;bildíng;prédio|ui;ui;üi;uit;üít;oito""")
A['en']=L("""A a;ei;é aberto/ei;apple;épol;maçã|B b;bi;b;book;buk;livro|C c;si;k ou ss;cat;két;gato|D d;di;d;dog;dóg;cachorro|E e;i;é;egg;ég;ovo
F f;éf;f;fish;fich;peixe|G g;dji;g ou dj;girl;gârl;menina|H h;eitch;rr suave;house;háus;casa|I i;ai;i/ai;ice;áis;gelo|J j;djei;dj;juice;djús;suco
K k;kei;k;key;ki;chave|L l;él;l;lion;láion;leão|M m;ém;m;mother;mâder;mãe|N n;én;n;nose;nôuz;nariz|O o;ou;ó/ou;orange;órindj;laranja
P p;pi;p com sopro;pen;pen;caneta|Q q;kiu;ku;queen;kuín;rainha|R r;ar;r enrolado;red;réd;vermelho|S s;és;ss;sun;sân;sol|T t;ti;t com sopro;tea;ti;chá
U u;iu;â/iu;umbrella;âmbréla;guarda-chuva|V v;vi;v;van;vén;furgão|W w;dâbliu;u;water;uótar;água|X x;éks;ks;box;bóks;caixa|Y y;uái;i;yes;iés;sim
Z z;zi;z;zoo;zu;zoológico""")
A['es']=L("""A a;a;a;agua;água;água|B b;be;b;boca;bôca;boca|C c;ce;k ou ss;casa;cássa;casa|D d;de;d;dedo;dêdo;dedo|E e;e;ê;elefante;elefánte;elefante
F f;efe;f;fuego;fuégo;fogo|G g;ge;g / rr antes de e,i;gato;gáto;gato|H h;hache;muda;hola;ôla;olá|I i;i;i;isla;ísla;ilha|J j;jota;rr;jamón;rramôn;presunto
K k;ka;k;kilo;kílo;quilo|L l;ele;l;luna;lúna;lua|M m;eme;m;mano;máno;mão|N n;ene;n;nariz;naríss;nariz|Ñ ñ;eñe;nh;niño;nínho;menino
O o;o;ô;ojo;ôrro;olho|P p;pe;p;pan;pan;pão|Q q;cu;k;queso;kêsso;queijo|R r;erre;r / vibrado;rosa;rrôssa;rosa|S s;ese;ss;sol;sol;sol
T t;te;t;taza;tássa;xícara|U u;u;u;uva;úva;uva|V v;uve;b;vaca;báca;vaca|W w;uve doble;u/b;web;uéb;rede|X x;equis;ks;taxi;táksi;táxi
Y y;ye;i/j;yo;iô;eu|Z z;zeta;ss;zapato;sapáto;sapato""")
A['fr']=L("""A a;a;a;ami;amí;amigo|B b;bé;b;bébé;bebê;bebê|C c;cé;k ou ss;café;café;café|D d;dé;d;dos;dô;costas|E e;e;som entre ê e ô;le;lâ;o
F f;effe;f;fleur;flêr;flor|G g;gé;g / j;gâteau;gatô;bolo|H h;ache;muda;hôtel;otél;hotel|I i;i;i;île;íl;ilha|J j;ji;j;jour;jur;dia
K k;ka;k;kilo;kilô;quilo|L l;elle;l;lune;lün;lua|M m;emme;m;main;mẽ;mão|N n;enne;n;nez;nê;nariz|O o;o;ó/ô;orange;orãj;laranja
P p;pé;p;pain;pẽ;pão|Q q;ku;k;quatre;kátr;quatro|R r;erre;r de garganta;rose;rôz;rosa|S s;esse;ss / z entre vogais;sel;sél;sal|T t;té;t;table;tábl;mesa
U u;ü;i com lábios de u;une;ün;uma|V v;vé;v;vin;vẽ;vinho|W w;double vé;v/u;wagon;vagõ;vagão|X x;ix;ks/gz;taxi;taksí;táxi|Y y;i grec;i;yaourt;iaúrt;iogurte
Z z;zède;z;zéro;zerô;zero""")
A['it']=L("""A a;a;a;amico;amíco;amigo|B b;bi;b;bocca;bôca;boca|C c;ci;k / tch antes de e,i;casa;cáza;casa|D d;di;d;dito;díto;dedo|E e;e;é/ê;erba;érba;grama
F f;effe;f;fiore;fiôre;flor|G g;gi;g / dj antes de e,i;gatto;gát-to;gato|H h;acca;muda;hotel;otél;hotel|I i;i;i;isola;ízola;ilha|L l;elle;l;luna;lúna;lua
M m;emme;m;mano;máno;mão|N n;enne;n;naso;názo;nariz|O o;o;ó/ô;occhio;ók-kio;olho|P p;pi;p;pane;páne;pão|Q q;cu;k;quadro;kuádro;quadro
R r;erre;r vibrado;rosa;rôza;rosa|S s;esse;ss / z;sole;sôle;sol|T t;ti;t;tavolo;távolo;mesa|U u;u;u;uva;úva;uva|V v;vu;v;vino;víno;vinho
Z z;zeta;ts/dz;zero;dzéro;zero""")
A['af']=L("""A a;a;a;appel;ápel;maçã|M m;em;m;ma;ma;mãe|O o;o;ó;oom;ô-om;tio|T t;te;t;tafel;táfel;mesa|I i;i;i curto;ek is;ek ãs;eu sou
B b;be;b;boek;buk;livro|D d;de;d;deur;diêr;porta|E e;e;é;een;ía-n;um|K k;ka;k;kat;kat;gato|S s;es;ss;son;son;sol
H h;ha;rr suave;huis;rrêis;casa|L l;el;l;lig;lârr;luz|N n;en;n;nag;narr;noite|P p;pe;p;pa;pa;pai|R r;er;r vibrado;rok;rok;saia
V v;fee;f;vis;fãs;peixe|W w;vee;v;water;váter;água|G g;gee;rr raspado;goed;rrut;bom|J j;jee;i;ja;iá;sim|F f;ef;f;fiets;fits;bicicleta
U u;u;som entre i e â;put;pât;poço|Y y;y;ei;ys;eis;gelo|oe;oe;u;boom en hoed;buem en rrut;árvore e chapéu|aa;aa;a longo;aap;aap;macaco|ee;ee;ia;been;bia-n;perna""")
# sílabas: consoantes e vogais (grafia:leitura)
def P(s): return [x.split(':') for x in s.split()]
S={
'ru':(P('м:m п:p т:t к:k н:n с:s л:l д:d б:b в:v'),P('а:a о:o у:u и:i э:e')),
'uk':(P('м:m п:p т:t к:k н:n с:s л:l д:d б:b в:v'),P('а:a о:o у:u і:i е:e')),
'el':(P('μ:m π:p τ:t κ:k ν:n σ:s λ:l φ:f β:v ρ:r'),P('α:a ε:e ι:i ο:o ου:u')),
'he':(P('מ:m ת:t ל:l נ:n ד:d ס:s ג:g ר:r ז:z'),P('ַ:a ֶ:e ִ:i ֹ:o ֻ:u')),
'ar':(P('ب:b ت:t د:d ر:r س:s ك:k ل:l م:m ن:n ف:f'),P('َ:a ِ:i ُ:u َا:aa ِي:ii ُو:uu')),
'hi':(P('क:k ग:g त:t द:d न:n प:p ब:b म:m र:r ल:l स:s'),P(':a ा:aa ि:i ी:ii ु:u े:e ो:o')),
'de':(P('m:m n:n l:l t:t d:d b:b p:p f:f k:k'),P('a:a e:e i:i o:o u:u')),
'tr':(P('b:b d:d k:k l:l m:m n:n r:r s:s t:t'),P('a:a e:é i:i ı:ı o:ó u:u')),
'pl':(P('m:m p:p t:t k:k n:n s:s l:l d:d b:b'),P('a:a e:é i:i o:ó u:u y:y')),
'ht':(P('b:b d:d k:k l:l m:m n:n p:p s:s t:t'),P('a:a e:ê è:é i:i o:ô ou:u an:ã on:õ')),
}
