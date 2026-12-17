"""Textos de las páginas propias de cada app.
UI: textos sueltos de la página. PIXEL, SVG y PV: descripción completa de PixelApp, SVG Character y PhoneVision
(mismo formato que las fichas de la App Store: párrafos separados por línea en blanco; un bloque
que empieza con un título seguido de líneas «• » se muestra como sección con lista).
STUDIARIO_RU_DESC: descripción de Studiario en ruso (la ficha de la App Store no tiene ruso)."""

UI = {
    "en": {"learn_more": "More about the app", "more_apps": "More apps", "get": "Download",
           "pixel_sub": "Pixel art and sprite animation editor", "svg_sub": "2D bone animation for SVG game art",
           "pv_sub": "iPhone camera and live studio for the Mac"},
    "es": {"learn_more": "Más sobre la app", "more_apps": "Más apps", "get": "Descarga",
           "pixel_sub": "Editor de pixel art y animación de sprites", "svg_sub": "Animación 2D con huesos para gráficos SVG de juegos",
           "pv_sub": "Cámara del iPhone y estudio en directo para Mac"},
    "pt": {"learn_more": "Mais sobre a app", "more_apps": "Mais apps", "get": "Transferir",
           "pixel_sub": "Editor de pixel art e animação de sprites", "svg_sub": "Animação 2D com ossos para gráficos SVG de jogos",
           "pv_sub": "Câmara do iPhone e estúdio em direto para Mac"},
    "it": {"learn_more": "Scopri l’app", "more_apps": "Altre app", "get": "Scarica",
           "pixel_sub": "Editor di pixel art e animazione di sprite", "svg_sub": "Animazione 2D con ossa per grafica SVG dei videogiochi",
           "pv_sub": "Fotocamera dell’iPhone e studio live per Mac"},
    "fr": {"learn_more": "En savoir plus", "more_apps": "Autres apps", "get": "Télécharger",
           "pixel_sub": "Éditeur de pixel art et d’animation de sprites", "svg_sub": "Animation 2D par os pour les graphismes SVG de jeux",
           "pv_sub": "La caméra de l’iPhone et un studio live pour Mac"},
    "de": {"learn_more": "Mehr zur App", "more_apps": "Weitere Apps", "get": "Download",
           "pixel_sub": "Editor für Pixel-Art und Sprite-Animation", "svg_sub": "2D-Knochenanimation für SVG-Spielgrafik",
           "pv_sub": "iPhone-Kamera und Live-Studio für den Mac"},
    "nl": {"learn_more": "Meer over de app", "more_apps": "Meer apps", "get": "Downloaden",
           "pixel_sub": "Editor voor pixelart en sprite-animatie", "svg_sub": "2D-botanimatie voor SVG-gamegraphics",
           "pv_sub": "iPhone-camera en livestudio voor de Mac"},
    "da": {"learn_more": "Mere om appen", "more_apps": "Flere apps", "get": "Download",
           "pixel_sub": "Editor til pixelkunst og sprite-animation", "svg_sub": "2D-knogleanimation til SVG-spilgrafik",
           "pv_sub": "iPhone-kamera og livestudie til Mac"},
    "nb": {"learn_more": "Mer om appen", "more_apps": "Flere apper", "get": "Last ned",
           "pixel_sub": "Editor for pikselkunst og sprite-animasjon", "svg_sub": "2D-beinanimasjon for SVG-spillgrafikk",
           "pv_sub": "iPhone-kamera og livestudio for Mac"},
    "pl": {"learn_more": "Więcej o aplikacji", "more_apps": "Więcej aplikacji", "get": "Pobierz",
           "pixel_sub": "Edytor pixel artu i animacji sprite’ów", "svg_sub": "Animacja 2D z kośćmi dla grafiki SVG do gier",
           "pv_sub": "Aparat iPhone’a i studio na żywo dla Maca"},
    "cs": {"learn_more": "Více o aplikaci", "more_apps": "Další aplikace", "get": "Stáhnout",
           "pixel_sub": "Editor pixel artu a animace spritů", "svg_sub": "2D animace pomocí kostí pro herní grafiku SVG",
           "pv_sub": "Fotoaparát iPhonu a živé studio pro Mac"},
    "ro": {"learn_more": "Mai multe despre aplicație", "more_apps": "Alte aplicații", "get": "Descarcă",
           "pixel_sub": "Editor de pixel art și animație de sprite-uri", "svg_sub": "Animație 2D cu oase pentru grafică SVG de jocuri",
           "pv_sub": "Camera iPhone-ului și studio live pentru Mac"},
    "el": {"learn_more": "Περισσότερα για την εφαρμογή", "more_apps": "Περισσότερες εφαρμογές", "get": "Λήψη",
           "pixel_sub": "Επεξεργαστής pixel art και κίνησης sprite", "svg_sub": "Κίνηση 2D με οστά για γραφικά SVG παιχνιδιών",
           "pv_sub": "Κάμερα iPhone και ζωντανό στούντιο για Mac"},
    "ru": {"learn_more": "Подробнее о приложении", "more_apps": "Другие приложения", "get": "Скачать",
           "pixel_sub": "Редактор пиксель-арта и анимации спрайтов", "svg_sub": "2D-анимация костями для SVG-графики игр",
           "pv_sub": "Камера iPhone и студия трансляций для Mac"},
    "ja": {"learn_more": "アプリの詳細", "more_apps": "その他のアプリ", "get": "ダウンロード",
           "pixel_sub": "ドット絵とスプライトアニメーションのエディタ", "svg_sub": "ゲーム用SVGグラフィックの2Dボーンアニメーション",
           "pv_sub": "MacのためのiPhoneカメラとライブスタジオ"},
    "ko": {"learn_more": "앱 자세히 보기", "more_apps": "다른 앱", "get": "다운로드",
           "pixel_sub": "픽셀 아트와 스프라이트 애니메이션 편집기", "svg_sub": "게임용 SVG 그래픽을 위한 2D 본 애니메이션",
           "pv_sub": "Mac용 iPhone 카메라와 라이브 스튜디오"},
}

PIXEL = {
    "en": """PixelApp is a pixel art editor for drawing and animating sprites, tiles and other assets for video games. It runs on Windows, Linux and Android.

DRAW
• Pencil, eraser, fill bucket, line, rectangle and ellipse
• Shading tool, dithering and symmetry
• Rectangle, lasso and magic wand selections
• Wrap-around edges for seamless tiles
• Palettes: import .gpl or .hex files, or take the colours from an image

ANIMATE
• Layers and frames, each frame with its own duration
• Onion skin to see the neighbouring frames
• Import PNG and GIF images and split sprite sheets into frames

EXPORT
• Animated GIF that keeps each frame’s duration
• PNG sprite sheet
• .pxa project with layers, frames and palette

AI THAT DRAWS WITH YOU (WINDOWS AND LINUX)
• Built-in AI chat: ask for a change and watch it happen on the canvas
• MCP server so Claude can read and edit your sprites

Pay what you want on itch.io, also available on the Microsoft Store. In 15 languages.""",
    "es": """PixelApp es un editor de pixel art para dibujar y animar sprites, tiles y otros recursos para videojuegos. Funciona en Windows, Linux y Android.

DIBUJA
• Lápiz, goma, bote de pintura, línea, rectángulo y elipse
• Herramienta de sombreado, tramado (dithering) y simetría
• Selección rectangular, lazo y varita mágica
• Bordes envolventes para tiles sin costuras
• Paletas: importa archivos .gpl o .hex, o toma los colores de una imagen

ANIMA
• Capas y fotogramas, cada fotograma con su propia duración
• Papel cebolla para ver los fotogramas vecinos
• Importa imágenes PNG y GIF y divide hojas de sprites en fotogramas

EXPORTA
• GIF animado que respeta la duración de cada fotograma
• Hoja de sprites en PNG
• Proyecto .pxa con capas, fotogramas y paleta

IA QUE DIBUJA CONTIGO (WINDOWS Y LINUX)
• Chat con IA integrado: pide un cambio y míralo aparecer en el lienzo
• Servidor MCP para que Claude lea y edite tus sprites

Paga lo que quieras en itch.io; también en Microsoft Store. En 15 idiomas.""",
    "pt": """O PixelApp é um editor de pixel art para desenhar e animar sprites, tiles e outros recursos para videojogos. Funciona em Windows, Linux e Android.

DESENHAR
• Lápis, borracha, balde de tinta, linha, retângulo e elipse
• Ferramenta de sombreado, pontilhado (dithering) e simetria
• Seleção retangular, laço e varinha mágica
• Bordas contínuas para tiles sem emendas
• Paletas: importação de ficheiros .gpl ou .hex, ou cores tiradas de uma imagem

ANIMAR
• Camadas e fotogramas, cada fotograma com a sua própria duração
• Papel vegetal (onion skin) para ver os fotogramas vizinhos
• Importação de imagens PNG e GIF e divisão de folhas de sprites em fotogramas

EXPORTAR
• GIF animado que respeita a duração de cada fotograma
• Folha de sprites em PNG
• Projeto .pxa com camadas, fotogramas e paleta

IA QUE DESENHA CONSIGO (WINDOWS E LINUX)
• Chat com IA integrado: peça uma alteração e veja-a surgir na tela
• Servidor MCP para que o Claude leia e edite os seus sprites

Pague o que quiser no itch.io; também na Microsoft Store. Em 15 idiomas.""",
    "it": """PixelApp è un editor di pixel art per disegnare e animare sprite, tile e altre risorse per videogiochi. Funziona su Windows, Linux e Android.

DISEGNA
• Matita, gomma, secchiello, linea, rettangolo ed ellisse
• Strumento di ombreggiatura, retinatura (dithering) e simmetria
• Selezione rettangolare, lazo e bacchetta magica
• Bordi continui per tile senza giunture
• Palette: importa file .gpl o .hex, oppure prendi i colori da un’immagine

ANIMA
• Livelli e fotogrammi, ognuno con la propria durata
• Onion skin per vedere i fotogrammi vicini
• Importa immagini PNG e GIF e dividi gli sprite sheet in fotogrammi

ESPORTA
• GIF animata che rispetta la durata di ogni fotogramma
• Sprite sheet in PNG
• Progetto .pxa con livelli, fotogrammi e palette

UN’IA CHE DISEGNA CON TE (WINDOWS E LINUX)
• Chat con IA integrata: chiedi una modifica e guardala comparire sulla tela
• Server MCP perché Claude possa leggere e modificare i tuoi sprite

Paga quanto vuoi su itch.io; disponibile anche su Microsoft Store. In 15 lingue.""",
    "fr": """PixelApp est un éditeur de pixel art pour dessiner et animer des sprites, des tuiles et d’autres ressources de jeux vidéo. Il fonctionne sous Windows, Linux et Android.

DESSIN
• Crayon, gomme, pot de peinture, ligne, rectangle et ellipse
• Outil d’ombrage, tramage (dithering) et symétrie
• Sélection rectangulaire, lasso et baguette magique
• Bords qui bouclent pour des tuiles sans raccord
• Palettes : import de fichiers .gpl ou .hex, ou couleurs tirées d’une image

ANIMATION
• Calques et images, chaque image avec sa propre durée
• Pelure d’oignon pour voir les images voisines
• Import d’images PNG et GIF et découpage des planches de sprites en images

EXPORT
• GIF animé qui conserve la durée de chaque image
• Planche de sprites en PNG
• Projet .pxa avec calques, images et palette

UNE IA QUI DESSINE AVEC VOUS (WINDOWS ET LINUX)
• Chat IA intégré : demandez une modification et regardez-la apparaître sur le canevas
• Serveur MCP pour que Claude puisse lire et modifier vos sprites

Prix libre sur itch.io ; également sur le Microsoft Store. En 15 langues.""",
    "de": """PixelApp ist ein Pixel-Art-Editor zum Zeichnen und Animieren von Sprites, Tiles und anderen Assets für Videospiele. Er läuft unter Windows, Linux und Android.

ZEICHNEN
• Stift, Radierer, Fülleimer, Linie, Rechteck und Ellipse
• Schattierwerkzeug, Dithering und Symmetrie
• Rechteckauswahl, Lasso und Zauberstab
• Umlaufende Ränder für nahtlose Tiles
• Paletten: .gpl- oder .hex-Dateien importieren oder Farben aus einem Bild übernehmen

ANIMIEREN
• Ebenen und Frames, jeder Frame mit eigener Dauer
• Zwiebelschicht, um die benachbarten Frames zu sehen
• PNG- und GIF-Bilder importieren und Spritesheets in Frames zerlegen

EXPORTIEREN
• Animiertes GIF, das die Dauer jedes Frames beibehält
• PNG-Spritesheet
• .pxa-Projekt mit Ebenen, Frames und Palette

KI, DIE MIT DIR ZEICHNET (WINDOWS UND LINUX)
• Eingebauter KI-Chat: Änderung anfragen und live auf der Leinwand verfolgen
• MCP-Server, damit Claude deine Sprites lesen und bearbeiten kann

Zahl, so viel du willst, auf itch.io; auch im Microsoft Store. In 15 Sprachen.""",
    "nl": """PixelApp is een pixelart-editor om sprites, tiles en andere assets voor videogames te tekenen en te animeren. Werkt op Windows, Linux en Android.

TEKENEN
• Potlood, gum, verfemmer, lijn, rechthoek en ellips
• Arceergereedschap, dithering en symmetrie
• Rechthoekselectie, lasso en toverstaf
• Doorlopende randen voor naadloze tiles
• Paletten: importeer .gpl- of .hex-bestanden of neem de kleuren uit een afbeelding

ANIMEREN
• Lagen en frames, elk frame met een eigen duur
• Onion skin om de naburige frames te zien
• Importeer PNG- en GIF-afbeeldingen en splits spritesheets in frames

EXPORTEREN
• Geanimeerde GIF die de duur van elk frame behoudt
• PNG-spritesheet
• .pxa-project met lagen, frames en palet

AI DIE MET JE MEETEKENT (WINDOWS EN LINUX)
• Ingebouwde AI-chat: vraag een wijziging en zie die op het canvas verschijnen
• MCP-server zodat Claude je sprites kan lezen en bewerken

Betaal wat je wilt op itch.io; ook in de Microsoft Store. In 15 talen.""",
    "da": """PixelApp er en editor til pixelkunst, hvor du tegner og animerer sprites, tiles og andre elementer til computerspil. Kører på Windows, Linux og Android.

TEGN
• Blyant, viskelæder, malerspand, linje, rektangel og ellipse
• Skyggeværktøj, dithering og symmetri
• Rektangelmarkering, lasso og tryllestav
• Kanter der går rundt, til sømløse tiles
• Paletter: importér .gpl- eller .hex-filer, eller hent farverne fra et billede

ANIMÉR
• Lag og billeder, hvert billede med sin egen varighed
• Løgskind (onion skin) til at se nabobillederne
• Importér PNG- og GIF-billeder og del spriteark op i billeder

EKSPORTÉR
• Animeret GIF, der bevarer hvert billedes varighed
• Spriteark i PNG
• .pxa-projekt med lag, billeder og palet

AI DER TEGNER MED DIG (WINDOWS OG LINUX)
• Indbygget AI-chat: bed om en ændring og se den ske på lærredet
• MCP-server, så Claude kan læse og redigere dine sprites

Betal hvad du vil på itch.io; også i Microsoft Store. På 15 sprog.""",
    "nb": """PixelApp er en editor for pikselkunst der du tegner og animerer sprites, tiles og andre ressurser til dataspill. Kjører på Windows, Linux og Android.

TEGN
• Blyant, viskelær, malingsbøtte, linje, rektangel og ellipse
• Skyggeverktøy, dithering og symmetri
• Rektangelmarkering, lasso og tryllestav
• Kanter som går rundt, for sømløse tiles
• Paletter: importer .gpl- eller .hex-filer, eller hent fargene fra et bilde

ANIMER
• Lag og bilder, hvert bilde med sin egen varighet
• Løkskall (onion skin) for å se nabobildene
• Importer PNG- og GIF-bilder og del spriteark opp i bilder

EKSPORTER
• Animert GIF som beholder varigheten til hvert bilde
• Spriteark i PNG
• .pxa-prosjekt med lag, bilder og palett

KI SOM TEGNER MED DEG (WINDOWS OG LINUX)
• Innebygd KI-chat: be om en endring og se den skje på lerretet
• MCP-server slik at Claude kan lese og redigere spritene dine

Betal hva du vil på itch.io; også i Microsoft Store. På 15 språk.""",
    "pl": """PixelApp to edytor pixel artu do rysowania i animowania sprite’ów, kafelków i innych zasobów do gier wideo. Działa w systemach Windows, Linux i Android.

RYSOWANIE
• Ołówek, gumka, wiadro z farbą, linia, prostokąt i elipsa
• Narzędzie cieniowania, dithering i symetria
• Zaznaczenie prostokątne, lasso i różdżka
• Zawijane krawędzie dla bezszwowych kafelków
• Palety: import plików .gpl lub .hex albo kolorów z obrazu

ANIMACJA
• Warstwy i klatki, każda klatka z własnym czasem trwania
• Skórka cebuli (onion skin) do podglądu sąsiednich klatek
• Import obrazów PNG i GIF oraz dzielenie arkuszy sprite’ów na klatki

EKSPORT
• Animowany GIF z zachowaniem czasu trwania każdej klatki
• Arkusz sprite’ów w PNG
• Projekt .pxa z warstwami, klatkami i paletą

SI, KTÓRA RYSUJE Z TOBĄ (WINDOWS I LINUX)
• Wbudowany czat z SI: poproś o zmianę i zobacz ją na płótnie
• Serwer MCP, dzięki któremu Claude może czytać i edytować sprite’y

Zapłać, ile chcesz, na itch.io; również w Microsoft Store. W 15 językach.""",
    "cs": """PixelApp je editor pixel artu pro kreslení a animaci spritů, dlaždic a dalších prvků do videoher. Běží na Windows, Linuxu a Androidu.

KRESLENÍ
• Tužka, guma, plechovka s barvou, čára, obdélník a elipsa
• Nástroj stínování, dithering a symetrie
• Obdélníkový výběr, laso a kouzelná hůlka
• Navazující okraje pro dlaždice bez švů
• Palety: import souborů .gpl nebo .hex, nebo barvy převzaté z obrázku

ANIMACE
• Vrstvy a snímky, každý snímek s vlastní délkou
• Cibulová slupka (onion skin) pro zobrazení sousedních snímků
• Import obrázků PNG a GIF a rozdělení spritesheetů na snímky

EXPORT
• Animovaný GIF, který zachová délku každého snímku
• Spritesheet v PNG
• Projekt .pxa s vrstvami, snímky a paletou

AI, KTERÁ KRESLÍ S VÁMI (WINDOWS A LINUX)
• Vestavěný AI chat: požádejte o změnu a sledujte ji na plátně
• Server MCP, díky kterému Claude může číst a upravovat vaše sprity

Zaplaťte, kolik chcete, na itch.io; také v Microsoft Store. V 15 jazycích.""",
    "ro": """PixelApp este un editor de pixel art pentru desenarea și animarea de sprite-uri, tile-uri și alte resurse pentru jocuri video. Funcționează pe Windows, Linux și Android.

DESENARE
• Creion, radieră, găleată de vopsea, linie, dreptunghi și elipsă
• Instrument de umbrire, dithering și simetrie
• Selecție dreptunghiulară, lasou și baghetă magică
• Margini care se continuă, pentru tile-uri fără îmbinări
• Palete: import de fișiere .gpl sau .hex ori culori preluate dintr-o imagine

ANIMAȚIE
• Straturi și cadre, fiecare cadru cu propria durată
• Foaie de ceapă (onion skin) pentru a vedea cadrele vecine
• Import de imagini PNG și GIF și împărțirea foilor de sprite-uri în cadre

EXPORT
• GIF animat care păstrează durata fiecărui cadru
• Foaie de sprite-uri în PNG
• Proiect .pxa cu straturi, cadre și paletă

IA CARE DESENEAZĂ CU DUMNEAVOASTRĂ (WINDOWS ȘI LINUX)
• Chat cu IA integrat: cereți o modificare și urmăriți-o pe pânză
• Server MCP prin care Claude poate citi și edita sprite-urile

Plătiți cât doriți pe itch.io; disponibil și în Microsoft Store. În 15 limbi.""",
    "el": """Το PixelApp είναι επεξεργαστής pixel art για σχεδίαση και κίνηση sprites, tiles και άλλων στοιχείων για βιντεοπαιχνίδια. Λειτουργεί σε Windows, Linux και Android.

ΣΧΕΔΙΑΣΗ
• Μολύβι, γόμα, κουβάς βαφής, γραμμή, ορθογώνιο και έλλειψη
• Εργαλείο σκίασης, dithering και συμμετρία
• Ορθογώνια επιλογή, λάσο και μαγικό ραβδί
• Άκρα που συνεχίζονται, για tiles χωρίς ραφές
• Παλέτες: εισαγωγή αρχείων .gpl ή .hex, ή χρώματα από μια εικόνα

ΚΙΝΗΣΗ
• Επίπεδα και καρέ, κάθε καρέ με τη δική του διάρκεια
• Onion skin για να βλέπετε τα γειτονικά καρέ
• Εισαγωγή εικόνων PNG και GIF και διαχωρισμός sprite sheets σε καρέ

ΕΞΑΓΩΓΗ
• Κινούμενο GIF που διατηρεί τη διάρκεια κάθε καρέ
• Sprite sheet σε PNG
• Έργο .pxa με επίπεδα, καρέ και παλέτα

ΤΝ ΠΟΥ ΣΧΕΔΙΑΖΕΙ ΜΑΖΙ ΣΑΣ (WINDOWS ΚΑΙ LINUX)
• Ενσωματωμένη συνομιλία ΤΝ: ζητήστε μια αλλαγή και δείτε τη στον καμβά
• Διακομιστής MCP ώστε το Claude να διαβάζει και να επεξεργάζεται τα sprites σας

Πληρώστε όσο θέλετε στο itch.io· επίσης στο Microsoft Store. Σε 15 γλώσσες.""",
    "ru": """PixelApp — редактор пиксель-арта для рисования и анимации спрайтов, тайлов и других ресурсов для видеоигр. Работает в Windows, Linux и Android.

РИСОВАНИЕ
• Карандаш, ластик, заливка, линия, прямоугольник и эллипс
• Инструмент затенения, дизеринг и симметрия
• Прямоугольное выделение, лассо и волшебная палочка
• Сквозные края для бесшовных тайлов
• Палитры: импорт файлов .gpl и .hex или цветов из изображения

АНИМАЦИЯ
• Слои и кадры, у каждого кадра своя длительность
• Калька (onion skin), чтобы видеть соседние кадры
• Импорт изображений PNG и GIF и разбиение спрайт-листов на кадры

ЭКСПОРТ
• Анимированный GIF с сохранением длительности каждого кадра
• Спрайт-лист в PNG
• Проект .pxa со слоями, кадрами и палитрой

ИИ, КОТОРЫЙ РИСУЕТ ВМЕСТЕ С ВАМИ (WINDOWS И LINUX)
• Встроенный чат с ИИ: попросите изменение и смотрите, как оно появляется на холсте
• MCP-сервер, чтобы Claude мог читать и редактировать ваши спрайты

Плати сколько хочешь на itch.io; также в Microsoft Store. На 15 языках.""",
    "ja": """PixelAppは、ゲーム用のスプライトやタイルなどの素材を描いてアニメーションさせるためのドット絵エディタです。Windows、Linux、Androidで動作します。

描く
• 鉛筆、消しゴム、塗りつぶし、直線、四角形、楕円
• 陰影ツール、ディザリング、対称描画
• 矩形選択、投げ縄、自動選択ツール
• 端がつながる描画で継ぎ目のないタイルを作成
• パレット：.gpl や .hex ファイルの読み込み、画像からの色の取り込み

アニメーション
• レイヤーとフレーム（フレームごとに表示時間を設定）
• オニオンスキンで前後のフレームを表示
• PNG・GIF画像の読み込みと、スプライトシートのフレーム分割

書き出し
• フレームごとの表示時間を保ったアニメーションGIF
• PNGのスプライトシート
• レイヤー、フレーム、パレットを保存する .pxa プロジェクト

一緒に描くAI（Windows・Linux）
• 内蔵のAIチャット：変更を頼むと、キャンバス上でその場で反映
• Claudeがスプライトを読み込み・編集できるMCPサーバー

itch.ioでは価格自由（Pay what you want）。Microsoft Storeでも入手できます。15言語に対応。""",
    "ko": """PixelApp은 게임용 스프라이트, 타일 등 각종 리소스를 그리고 애니메이션으로 만드는 픽셀 아트 편집기입니다. Windows, Linux, Android에서 실행됩니다.

그리기
• 연필, 지우개, 페인트 통, 직선, 사각형, 타원
• 음영 도구, 디더링, 대칭
• 사각형 선택, 올가미, 자동 선택 도구
• 이음매 없는 타일을 위한 가장자리 반복
• 팔레트: .gpl 또는 .hex 파일 가져오기, 이미지에서 색 가져오기

애니메이션
• 레이어와 프레임, 프레임마다 개별 재생 시간
• 어니언 스킨으로 앞뒤 프레임 보기
• PNG·GIF 이미지 가져오기와 스프라이트 시트를 프레임으로 나누기

내보내기
• 프레임별 재생 시간을 유지하는 애니메이션 GIF
• PNG 스프라이트 시트
• 레이어, 프레임, 팔레트를 담은 .pxa 프로젝트

함께 그리는 AI (Windows·Linux)
• 내장 AI 채팅: 변경을 요청하면 캔버스에서 바로 확인
• Claude가 스프라이트를 읽고 편집할 수 있는 MCP 서버

itch.io에서 원하는 만큼 지불, Microsoft Store에서도 받을 수 있습니다. 15개 언어 지원.""",
}

SVG = {
    "en": """SVG Character is a desktop editor for creating SVG assets for video games (characters, props and interface elements) and animating them with 2D bones. It is open source and runs on Windows and Linux.

DRAW
• Shapes, Bézier paths and boolean operations
• Gradients, text, layers, clipping and masks
• Layout and shortcuts familiar to Inkscape users

ANIMATE WITH BONES
• 2D bones with rigid and smooth binding
• Mesh deformation
• Keyframe animation with generated motion

EXPORT FOR YOUR GAME
• GIF, APNG, WebP, PNG and SVG frames
• Sprite sheets for Godot and Unity
• Command line for build pipelines

FOR AI AND AUTOMATION
• MCP server: an AI can create art, rig it, animate it and export it
• Optional live connection to watch the AI edit the document you have open

Eight themes, 16 languages and built-in documentation for every tool.""",
    "es": """SVG Character es un editor de escritorio para crear gráficos SVG para videojuegos (personajes, objetos y elementos de interfaz) y animarlos con huesos 2D. Es de código abierto y funciona en Windows y Linux.

DIBUJA
• Formas, trazados Bézier y operaciones booleanas
• Degradados, texto, capas, recortes y máscaras
• Distribución y atajos conocidos para quien usa Inkscape

ANIMA CON HUESOS
• Huesos 2D con unión rígida o suave
• Deformación de malla
• Animación por fotogramas clave con movimiento generado

EXPORTA PARA TU JUEGO
• Fotogramas GIF, APNG, WebP, PNG y SVG
• Hojas de sprites para Godot y Unity
• Línea de comandos para cadenas de compilación

PARA IA Y AUTOMATIZACIÓN
• Servidor MCP: una IA puede crear el dibujo, ponerle huesos, animarlo y exportarlo
• Conexión en directo opcional para ver a la IA editar el documento que tienes abierto

Ocho temas, 16 idiomas y documentación integrada de cada herramienta.""",
    "pt": """O SVG Character é um editor de computador para criar gráficos SVG para videojogos (personagens, objetos e elementos de interface) e animá-los com ossos 2D. É de código aberto e funciona em Windows e Linux.

DESENHAR
• Formas, caminhos Bézier e operações booleanas
• Gradientes, texto, camadas, recortes e máscaras
• Disposição e atalhos familiares para quem usa o Inkscape

ANIMAR COM OSSOS
• Ossos 2D com ligação rígida ou suave
• Deformação de malha
• Animação por fotogramas-chave com movimento gerado

EXPORTAR PARA O SEU JOGO
• Fotogramas GIF, APNG, WebP, PNG e SVG
• Folhas de sprites para Godot e Unity
• Linha de comandos para pipelines de compilação

PARA IA E AUTOMAÇÃO
• Servidor MCP: uma IA pode criar o desenho, colocar ossos, animá-lo e exportá-lo
• Ligação em direto opcional para ver a IA editar o documento aberto

Oito temas, 16 idiomas e documentação integrada de cada ferramenta.""",
    "it": """SVG Character è un editor desktop per creare grafica SVG per videogiochi (personaggi, oggetti ed elementi di interfaccia) e animarla con ossa 2D. È open source e funziona su Windows e Linux.

DISEGNA
• Forme, tracciati Bézier e operazioni booleane
• Sfumature, testo, livelli, ritagli e maschere
• Disposizione e scorciatoie familiari a chi usa Inkscape

ANIMA CON LE OSSA
• Ossa 2D con collegamento rigido o morbido
• Deformazione della mesh
• Animazione a fotogrammi chiave con movimento generato

ESPORTA PER IL TUO GIOCO
• Fotogrammi GIF, APNG, WebP, PNG e SVG
• Sprite sheet per Godot e Unity
• Riga di comando per le pipeline di build

PER IA E AUTOMAZIONE
• Server MCP: un’IA può creare il disegno, aggiungere le ossa, animarlo ed esportarlo
• Connessione dal vivo facoltativa per guardare l’IA modificare il documento aperto

Otto temi, 16 lingue e documentazione integrata per ogni strumento.""",
    "fr": """SVG Character est un éditeur de bureau pour créer des graphismes SVG de jeux vidéo (personnages, objets et éléments d’interface) et les animer avec des os 2D. Il est open source et fonctionne sous Windows et Linux.

DESSIN
• Formes, tracés de Bézier et opérations booléennes
• Dégradés, texte, calques, découpes et masques
• Disposition et raccourcis familiers aux utilisateurs d’Inkscape

ANIMATION PAR OS
• Os 2D avec liaison rigide ou souple
• Déformation de maillage
• Animation par images clés avec mouvement généré

EXPORT POUR VOTRE JEU
• Images GIF, APNG, WebP, PNG et SVG
• Planches de sprites pour Godot et Unity
• Ligne de commande pour les chaînes de build

POUR L’IA ET L’AUTOMATISATION
• Serveur MCP : une IA peut créer le dessin, le doter d’os, l’animer et l’exporter
• Connexion en direct facultative pour voir l’IA modifier le document ouvert

Huit thèmes, 16 langues et une documentation intégrée pour chaque outil.""",
    "de": """SVG Character ist ein Desktop-Editor zum Erstellen von SVG-Grafiken für Videospiele (Figuren, Objekte und Oberflächenelemente) und zu ihrer Animation mit 2D-Knochen. Er ist Open Source und läuft unter Windows und Linux.

ZEICHNEN
• Formen, Bézierpfade und boolesche Operationen
• Verläufe, Text, Ebenen, Beschneidung und Masken
• Aufbau und Tastenkürzel wie in Inkscape

MIT KNOCHEN ANIMIEREN
• 2D-Knochen mit starrer oder weicher Bindung
• Netzverformung
• Keyframe-Animation mit generierter Bewegung

FÜR DEIN SPIEL EXPORTIEREN
• Einzelbilder als GIF, APNG, WebP, PNG und SVG
• Spritesheets für Godot und Unity
• Kommandozeile für Build-Pipelines

FÜR KI UND AUTOMATISIERUNG
• MCP-Server: Eine KI kann Grafiken erstellen, riggen, animieren und exportieren
• Optionale Live-Verbindung, um der KI beim Bearbeiten des offenen Dokuments zuzusehen

Acht Designs, 16 Sprachen und eine eingebaute Dokumentation zu jedem Werkzeug.""",
    "nl": """SVG Character is een desktopeditor om SVG-graphics voor videogames te maken (personages, objecten en interface-elementen) en ze met 2D-botten te animeren. Het is open source en werkt op Windows en Linux.

TEKENEN
• Vormen, Bézierpaden en booleaanse bewerkingen
• Verlopen, tekst, lagen, uitsnedes en maskers
• Indeling en sneltoetsen die Inkscape-gebruikers kennen

ANIMEREN MET BOTTEN
• 2D-botten met starre of zachte koppeling
• Mesh-vervorming
• Keyframe-animatie met gegenereerde beweging

EXPORTEREN VOOR JE GAME
• Frames als GIF, APNG, WebP, PNG en SVG
• Spritesheets voor Godot en Unity
• Opdrachtregel voor build-pipelines

VOOR AI EN AUTOMATISERING
• MCP-server: een AI kan tekeningen maken, van botten voorzien, animeren en exporteren
• Optionele liveverbinding om de AI je geopende document te zien bewerken

Acht thema’s, 16 talen en ingebouwde documentatie voor elk gereedschap.""",
    "da": """SVG Character er en desktop-editor til at lave SVG-grafik til computerspil (figurer, genstande og brugerfladeelementer) og animere den med 2D-knogler. Den er open source og kører på Windows og Linux.

TEGN
• Former, Bézier-stier og booleske operationer
• Forløb, tekst, lag, beskæring og masker
• Opbygning og genveje, som Inkscape-brugere kender

ANIMÉR MED KNOGLER
• 2D-knogler med stiv eller blød binding
• Mesh-deformation
• Keyframe-animation med genereret bevægelse

EKSPORTÉR TIL DIT SPIL
• Billeder i GIF, APNG, WebP, PNG og SVG
• Spriteark til Godot og Unity
• Kommandolinje til build-pipelines

TIL AI OG AUTOMATISERING
• MCP-server: en AI kan tegne, rigge, animere og eksportere
• Valgfri liveforbindelse, så du kan se AI’en redigere det åbne dokument

Otte temaer, 16 sprog og indbygget dokumentation til hvert værktøj.""",
    "nb": """SVG Character er en skrivebordseditor for å lage SVG-grafikk til dataspill (figurer, gjenstander og grensesnittelementer) og animere den med 2D-bein. Den er åpen kildekode og kjører på Windows og Linux.

TEGN
• Former, Bézier-baner og boolske operasjoner
• Fargeoverganger, tekst, lag, beskjæring og masker
• Oppsett og snarveier som Inkscape-brukere kjenner

ANIMER MED BEIN
• 2D-bein med stiv eller myk binding
• Mesh-deformasjon
• Nøkkelbildeanimasjon med generert bevegelse

EKSPORTER TIL SPILLET DITT
• Bilder i GIF, APNG, WebP, PNG og SVG
• Spriteark for Godot og Unity
• Kommandolinje for byggeløp

FOR KI OG AUTOMATISERING
• MCP-server: en KI kan tegne, rigge, animere og eksportere
• Valgfri direkteforbindelse for å se KI-en redigere det åpne dokumentet

Åtte temaer, 16 språk og innebygd dokumentasjon for hvert verktøy.""",
    "pl": """SVG Character to edytor na komputer do tworzenia grafiki SVG do gier wideo (postaci, obiektów i elementów interfejsu) i animowania jej za pomocą kości 2D. Jest open source i działa w systemach Windows i Linux.

RYSOWANIE
• Kształty, ścieżki Béziera i operacje logiczne
• Gradienty, tekst, warstwy, przycinanie i maski
• Układ i skróty znane użytkownikom Inkscape

ANIMACJA KOŚĆMI
• Kości 2D ze sztywnym lub miękkim wiązaniem
• Deformacja siatki
• Animacja klatek kluczowych z generowanym ruchem

EKSPORT DO TWOJEJ GRY
• Klatki GIF, APNG, WebP, PNG i SVG
• Arkusze sprite’ów dla Godot i Unity
• Wiersz poleceń dla potoków budowania

DLA SI I AUTOMATYZACJI
• Serwer MCP: SI może stworzyć grafikę, dodać kości, animować ją i wyeksportować
• Opcjonalne połączenie na żywo, by oglądać, jak SI edytuje otwarty dokument

Osiem motywów, 16 języków i wbudowana dokumentacja każdego narzędzia.""",
    "cs": """SVG Character je desktopový editor pro tvorbu grafiky SVG do videoher (postavy, předměty a prvky rozhraní) a její animaci pomocí 2D kostí. Je open source a běží na Windows a Linuxu.

KRESLENÍ
• Tvary, Bézierovy cesty a booleovské operace
• Přechody, text, vrstvy, ořezy a masky
• Rozvržení a zkratky známé uživatelům Inkscape

ANIMACE KOSTMI
• 2D kosti s pevnou nebo měkkou vazbou
• Deformace sítě
• Animace klíčovými snímky s generovaným pohybem

EXPORT PRO VAŠI HRU
• Snímky GIF, APNG, WebP, PNG a SVG
• Spritesheety pro Godot a Unity
• Příkazový řádek pro sestavovací procesy

PRO AI A AUTOMATIZACI
• Server MCP: AI může vytvořit kresbu, přidat kosti, animovat ji a exportovat
• Volitelné živé připojení, abyste viděli, jak AI upravuje otevřený dokument

Osm motivů, 16 jazyků a vestavěná dokumentace ke každému nástroji.""",
    "ro": """SVG Character este un editor desktop pentru crearea de grafică SVG pentru jocuri video (personaje, obiecte și elemente de interfață) și animarea ei cu oase 2D. Este open source și funcționează pe Windows și Linux.

DESENARE
• Forme, trasee Bézier și operații booleene
• Degradeuri, text, straturi, decupări și măști
• Aranjare și scurtături cunoscute utilizatorilor Inkscape

ANIMAȚIE CU OASE
• Oase 2D cu legare rigidă sau lină
• Deformare de plasă
• Animație pe cadre cheie cu mișcare generată

EXPORT PENTRU JOCUL DUMNEAVOASTRĂ
• Cadre GIF, APNG, WebP, PNG și SVG
• Foi de sprite-uri pentru Godot și Unity
• Linie de comandă pentru procese de build

PENTRU IA ȘI AUTOMATIZARE
• Server MCP: o IA poate crea desenul, îi poate pune oase, îl poate anima și exporta
• Conexiune live opțională pentru a vedea IA editând documentul deschis

Opt teme, 16 limbi și documentație integrată pentru fiecare instrument.""",
    "el": """Το SVG Character είναι επεξεργαστής υπολογιστή για τη δημιουργία γραφικών SVG για βιντεοπαιχνίδια (χαρακτήρες, αντικείμενα και στοιχεία διεπαφής) και την κίνησή τους με οστά 2D. Είναι ανοιχτού κώδικα και λειτουργεί σε Windows και Linux.

ΣΧΕΔΙΑΣΗ
• Σχήματα, διαδρομές Bézier και λογικές πράξεις
• Διαβαθμίσεις, κείμενο, επίπεδα, αποκοπή και μάσκες
• Διάταξη και συντομεύσεις γνώριμες στους χρήστες του Inkscape

ΚΙΝΗΣΗ ΜΕ ΟΣΤΑ
• Οστά 2D με άκαμπτη ή ομαλή σύνδεση
• Παραμόρφωση πλέγματος
• Κίνηση με καρέ-κλειδιά και παραγόμενη κίνηση

ΕΞΑΓΩΓΗ ΓΙΑ ΤΟ ΠΑΙΧΝΙΔΙ ΣΑΣ
• Καρέ GIF, APNG, WebP, PNG και SVG
• Sprite sheets για Godot και Unity
• Γραμμή εντολών για διαδικασίες build

ΓΙΑ ΤΝ ΚΑΙ ΑΥΤΟΜΑΤΙΣΜΟ
• Διακομιστής MCP: μια ΤΝ μπορεί να δημιουργήσει το σχέδιο, να του βάλει οστά, να το κινήσει και να το εξαγάγει
• Προαιρετική ζωντανή σύνδεση για να βλέπετε την ΤΝ να επεξεργάζεται το ανοιχτό έγγραφο

Οκτώ θέματα, 16 γλώσσες και ενσωματωμένη τεκμηρίωση για κάθε εργαλείο.""",
    "ru": """SVG Character — настольный редактор для создания SVG-графики для видеоигр (персонажей, предметов и элементов интерфейса) и её анимации с помощью 2D-костей. Программа с открытым исходным кодом, работает в Windows и Linux.

РИСОВАНИЕ
• Фигуры, кривые Безье и логические операции
• Градиенты, текст, слои, обрезка и маски
• Расположение и сочетания клавиш, привычные пользователям Inkscape

АНИМАЦИЯ КОСТЯМИ
• 2D-кости с жёсткой и мягкой привязкой
• Деформация сетки
• Анимация по ключевым кадрам со сгенерированным движением

ЭКСПОРТ ДЛЯ ВАШЕЙ ИГРЫ
• Кадры GIF, APNG, WebP, PNG и SVG
• Спрайт-листы для Godot и Unity
• Командная строка для сборочных конвейеров

ДЛЯ ИИ И АВТОМАТИЗАЦИИ
• MCP-сервер: ИИ может создать рисунок, добавить кости, анимировать и экспортировать его
• Необязательное живое подключение, чтобы видеть, как ИИ правит открытый документ

Восемь тем, 16 языков и встроенная документация по каждому инструменту.""",
    "ja": """SVG Characterは、ゲーム用のSVGグラフィック（キャラクター、小物、UI要素）を作成し、2Dボーンでアニメーションさせるためのデスクトップエディタです。オープンソースで、WindowsとLinuxで動作します。

描く
• 図形、ベジェパス、ブーリアン演算
• グラデーション、テキスト、レイヤー、クリップ、マスク
• Inkscapeユーザーになじみのある画面構成とショートカット

ボーンで動かす
• 固定またはスムーズなバインドの2Dボーン
• メッシュ変形
• 動きを自動生成できるキーフレームアニメーション

ゲーム向けに書き出す
• GIF、APNG、WebP、PNG、SVGのフレーム
• GodotとUnity向けのスプライトシート
• ビルドパイプライン向けのコマンドライン

AIと自動化
• MCPサーバー：AIが絵を描き、ボーンを入れ、アニメーションさせ、書き出しまで実行
• 開いているドキュメントをAIが編集する様子を見られるライブ接続（任意）

8種類のテーマ、16言語、すべてのツールの解説を内蔵。""",
    "ko": """SVG Character는 게임용 SVG 그래픽(캐릭터, 소품, UI 요소)을 만들고 2D 본으로 애니메이션을 주는 데스크톱 편집기입니다. 오픈 소스이며 Windows와 Linux에서 실행됩니다.

그리기
• 도형, 베지어 패스, 불리언 연산
• 그라디언트, 텍스트, 레이어, 클립, 마스크
• Inkscape 사용자에게 익숙한 화면 구성과 단축키

본으로 움직이기
• 고정 또는 부드러운 바인딩의 2D 본
• 메시 변형
• 움직임을 자동 생성하는 키프레임 애니메이션

게임용으로 내보내기
• GIF, APNG, WebP, PNG, SVG 프레임
• Godot와 Unity용 스프라이트 시트
• 빌드 파이프라인을 위한 명령줄

AI와 자동화
• MCP 서버: AI가 그림을 만들고, 본을 넣고, 애니메이션을 주고, 내보내기까지 수행
• 열어 둔 문서를 AI가 편집하는 모습을 볼 수 있는 실시간 연결(선택)

8가지 테마, 16개 언어, 모든 도구에 대한 내장 설명서.""",
}

PV = {
    "en": """PhoneVision turns your iPhone into a high-quality camera for your Mac, and the Mac into a small live studio. It is open source (MIT) and runs on iPhone and Mac.

THE IPHONE CAMERA ON THE MAC
• Live preview over USB cable or Wi-Fi, encrypted and paired with a PIN
• Remote control of lens, zoom, focus, exposure and white balance
• Full-resolution photos and recording on the Mac or the iPhone

LIVE STUDIO
• Scenes with cut or fade, picture in picture and studio mode
• Screen capture, images, animated GIFs and text on top
• Blurred or replaced background and chroma key

AUDIO
• iPhone or Mac microphone, screen audio and a mixer with meters
• Noise gate, compressor and limiter for the microphone

OUTPUTS
• Virtual webcam for FaceTime, Zoom, Meet and OBS
• Live streaming to YouTube or Twitch (RTMP/RTMPS)
• Instant replay of the last seconds

15 languages and an illustrated guide inside the app. Build it with Xcode from the source code on GitHub.""",
    "es": """PhoneVision convierte el iPhone en una cámara de alta calidad para la Mac, y la Mac en un pequeño estudio en directo. Es de código abierto (MIT) y funciona en iPhone y Mac.

LA CÁMARA DEL IPHONE EN LA MAC
• Vista previa en vivo por cable USB o Wi-Fi, cifrada y emparejada con un PIN
• Control a distancia de lente, zoom, enfoque, exposición y balance de blancos
• Fotos a resolución completa y grabación en la Mac o en el iPhone

ESTUDIO EN DIRECTO
• Escenas con corte o fundido, imagen en imagen y modo estudio
• Captura de pantalla, imágenes, GIF animados y textos encima
• Fondo desenfocado o reemplazado y llave de croma

AUDIO
• Micrófono del iPhone o de la Mac, audio de la pantalla y mezclador con medidores
• Puerta de ruido, compresor y limitador para el micrófono

SALIDAS
• Webcam virtual para FaceTime, Zoom, Meet y OBS
• Emisión en directo a YouTube o Twitch (RTMP/RTMPS)
• Repetición instantánea de los últimos segundos

15 idiomas y una guía con imágenes dentro de la app. Se compila con Xcode a partir del código en GitHub.""",
    "pt": """O PhoneVision transforma o iPhone numa câmara de alta qualidade para o Mac, e o Mac num pequeno estúdio em direto. É de código aberto (MIT) e funciona em iPhone e Mac.

A CÂMARA DO IPHONE NO MAC
• Pré-visualização em direto por cabo USB ou Wi-Fi, encriptada e emparelhada com um PIN
• Controlo remoto de lente, zoom, focagem, exposição e equilíbrio de brancos
• Fotografias em resolução total e gravação no Mac ou no iPhone

ESTÚDIO EM DIRETO
• Cenas com corte ou transição, imagem na imagem e modo estúdio
• Captura de ecrã, imagens, GIF animados e texto por cima
• Fundo desfocado ou substituído e chroma key

ÁUDIO
• Microfone do iPhone ou do Mac, áudio do ecrã e misturador com medidores
• Noise gate, compressor e limitador para o microfone

SAÍDAS
• Webcam virtual para FaceTime, Zoom, Meet e OBS
• Transmissão em direto para o YouTube ou Twitch (RTMP/RTMPS)
• Repetição instantânea dos últimos segundos

15 idiomas e um guia com imagens dentro da app. Compila-se com o Xcode a partir do código no GitHub.""",
    "it": """PhoneVision trasforma l’iPhone in una fotocamera di alta qualità per il Mac, e il Mac in un piccolo studio live. È open source (MIT) e funziona su iPhone e Mac.

LA FOTOCAMERA DELL’IPHONE SUL MAC
• Anteprima dal vivo via cavo USB o Wi-Fi, cifrata e abbinata con un PIN
• Controllo a distanza di obiettivo, zoom, messa a fuoco, esposizione e bilanciamento del bianco
• Foto a piena risoluzione e registrazione sul Mac o sull’iPhone

STUDIO LIVE
• Scene con stacco o dissolvenza, picture in picture e modalità studio
• Cattura dello schermo, immagini, GIF animate e testi in sovrimpressione
• Sfondo sfocato o sostituito e chroma key

AUDIO
• Microfono dell’iPhone o del Mac, audio dello schermo e mixer con indicatori
• Noise gate, compressore e limiter per il microfono

USCITE
• Webcam virtuale per FaceTime, Zoom, Meet e OBS
• Diretta su YouTube o Twitch (RTMP/RTMPS)
• Replay istantaneo degli ultimi secondi

15 lingue e una guida illustrata nell’app. Si compila con Xcode dal codice su GitHub.""",
    "fr": """PhoneVision transforme l’iPhone en caméra de haute qualité pour le Mac, et le Mac en petit studio live. Il est open source (MIT) et fonctionne sur iPhone et Mac.

LA CAMÉRA DE L’IPHONE SUR LE MAC
• Aperçu en direct par câble USB ou Wi-Fi, chiffré et jumelé avec un code PIN
• Contrôle à distance de l’objectif, du zoom, de la mise au point, de l’exposition et de la balance des blancs
• Photos en pleine résolution et enregistrement sur le Mac ou l’iPhone

STUDIO LIVE
• Scènes avec coupe ou fondu, image dans l’image et mode studio
• Capture d’écran, images, GIF animés et textes en incrustation
• Arrière-plan flou ou remplacé et chroma key

AUDIO
• Micro de l’iPhone ou du Mac, son de l’écran et mixeur avec vumètres
• Noise gate, compresseur et limiteur pour le micro

SORTIES
• Webcam virtuelle pour FaceTime, Zoom, Meet et OBS
• Diffusion en direct sur YouTube ou Twitch (RTMP/RTMPS)
• Relecture instantanée des dernières secondes

15 langues et un guide illustré dans l’app. Se compile avec Xcode à partir du code sur GitHub.""",
    "de": """PhoneVision macht dein iPhone zu einer hochwertigen Kamera für den Mac und den Mac zu einem kleinen Live-Studio. Es ist Open Source (MIT) und läuft auf iPhone und Mac.

DIE IPHONE-KAMERA AM MAC
• Live-Vorschau per USB-Kabel oder WLAN, verschlüsselt und per PIN gekoppelt
• Fernsteuerung von Objektiv, Zoom, Fokus, Belichtung und Weißabgleich
• Fotos in voller Auflösung und Aufnahme auf dem Mac oder dem iPhone

LIVE-STUDIO
• Szenen mit Schnitt oder Überblendung, Bild im Bild und Studiomodus
• Bildschirmaufnahme, Bilder, animierte GIFs und Texte als Einblendung
• Hintergrund weichzeichnen oder ersetzen und Chroma-Key

AUDIO
• Mikrofon von iPhone oder Mac, Bildschirmton und Mixer mit Pegelanzeigen
• Noise-Gate, Kompressor und Limiter für das Mikrofon

AUSGÄNGE
• Virtuelle Webcam für FaceTime, Zoom, Meet und OBS
• Livestream zu YouTube oder Twitch (RTMP/RTMPS)
• Sofortwiederholung der letzten Sekunden

15 Sprachen und eine bebilderte Anleitung in der App. Wird mit Xcode aus dem Code auf GitHub gebaut.""",
    "nl": """PhoneVision maakt van je iPhone een camera van hoge kwaliteit voor je Mac, en van de Mac een kleine livestudio. Het is open source (MIT) en werkt op iPhone en Mac.

DE IPHONE-CAMERA OP DE MAC
• Livevoorvertoning via USB-kabel of wifi, versleuteld en gekoppeld met een pincode
• Bediening op afstand van lens, zoom, scherpstelling, belichting en witbalans
• Foto’s op volledige resolutie en opnemen op de Mac of de iPhone

LIVESTUDIO
• Scènes met harde overgang of overvloeier, beeld-in-beeld en studiomodus
• Schermopname, afbeeldingen, geanimeerde gifs en tekst eroverheen
• Achtergrond vervagen of vervangen en chroma key

AUDIO
• Microfoon van iPhone of Mac, schermgeluid en mixer met meters
• Noise gate, compressor en limiter voor de microfoon

UITVOER
• Virtuele webcam voor FaceTime, Zoom, Meet en OBS
• Livestreamen naar YouTube of Twitch (RTMP/RTMPS)
• Directe herhaling van de laatste seconden

15 talen en een geïllustreerde handleiding in de app. Je bouwt hem met Xcode uit de code op GitHub.""",
    "da": """PhoneVision gør din iPhone til et kamera i høj kvalitet til din Mac og din Mac til et lille livestudie. Den er open source (MIT) og kører på iPhone og Mac.

IPHONE-KAMERAET PÅ MAC
• Live-visning via USB-kabel eller Wi-Fi, krypteret og parret med en pinkode
• Fjernstyring af objektiv, zoom, fokus, eksponering og hvidbalance
• Fotos i fuld opløsning og optagelse på Mac eller iPhone

LIVESTUDIE
• Scener med klip eller overtoning, billede i billede og studietilstand
• Skærmoptagelse, billeder, animerede GIF’er og tekst ovenpå
• Sløret eller udskiftet baggrund og chroma key

LYD
• Mikrofon fra iPhone eller Mac, skærmlyd og mixer med målere
• Noise gate, kompressor og limiter til mikrofonen

UDGANGE
• Virtuelt webcam til FaceTime, Zoom, Meet og OBS
• Livestreaming til YouTube eller Twitch (RTMP/RTMPS)
• Øjeblikkelig genafspilning af de sidste sekunder

15 sprog og en illustreret guide i appen. Bygges med Xcode ud fra koden på GitHub.""",
    "nb": """PhoneVision gjør iPhonen til et kamera av høy kvalitet for Macen, og Macen til et lite livestudio. Den er åpen kildekode (MIT) og kjører på iPhone og Mac.

IPHONE-KAMERAET PÅ MACEN
• Direkte forhåndsvisning via USB-kabel eller Wi-Fi, kryptert og paret med en PIN-kode
• Fjernstyring av objektiv, zoom, fokus, eksponering og hvitbalanse
• Bilder i full oppløsning og opptak på Macen eller iPhonen

LIVESTUDIO
• Scener med kutt eller overtoning, bilde-i-bilde og studiomodus
• Skjermopptak, bilder, animerte GIF-er og tekst oppå
• Uskarp eller erstattet bakgrunn og chroma key

LYD
• Mikrofon fra iPhone eller Mac, skjermlyd og mikser med målere
• Noise gate, kompressor og limiter for mikrofonen

UTGANGER
• Virtuelt webkamera for FaceTime, Zoom, Meet og OBS
• Direktesending til YouTube eller Twitch (RTMP/RTMPS)
• Øyeblikkelig reprise av de siste sekundene

15 språk og en illustrert veiledning i appen. Bygges med Xcode fra koden på GitHub.""",
    "pl": """PhoneVision zmienia iPhone’a w wysokiej jakości kamerę dla Maca, a Maca w małe studio na żywo. Jest open source (MIT) i działa na iPhonie i Macu.

APARAT IPHONE’A NA MACU
• Podgląd na żywo przez kabel USB lub Wi-Fi, szyfrowany i parowany kodem PIN
• Zdalne sterowanie obiektywem, zoomem, ostrością, ekspozycją i balansem bieli
• Zdjęcia w pełnej rozdzielczości i nagrywanie na Macu lub iPhonie

STUDIO NA ŻYWO
• Sceny z cięciem lub przenikaniem, obraz w obrazie i tryb studia
• Przechwytywanie ekranu, obrazy, animowane GIF-y i tekst na wierzchu
• Rozmyte lub zastąpione tło i kluczowanie koloru

DŹWIĘK
• Mikrofon iPhone’a lub Maca, dźwięk ekranu i mikser ze wskaźnikami
• Bramka szumów, kompresor i limiter dla mikrofonu

WYJŚCIA
• Wirtualna kamera dla FaceTime, Zoom, Meet i OBS
• Transmisja na żywo na YouTube lub Twitch (RTMP/RTMPS)
• Natychmiastowa powtórka ostatnich sekund

15 języków i ilustrowany przewodnik w aplikacji. Kompiluje się w Xcode z kodu na GitHubie.""",
    "cs": """PhoneVision promění iPhone v kvalitní kameru pro Mac a Mac v malé živé studio. Je open source (MIT) a běží na iPhonu a Macu.

FOTOAPARÁT IPHONU NA MACU
• Živý náhled přes kabel USB nebo Wi-Fi, šifrovaný a spárovaný kódem PIN
• Dálkové ovládání objektivu, zoomu, ostření, expozice a vyvážení bílé
• Fotky v plném rozlišení a nahrávání na Macu nebo iPhonu

ŽIVÉ STUDIO
• Scény se střihem nebo prolínačkou, obraz v obraze a režim studia
• Záznam obrazovky, obrázky, animované GIFy a texty navrchu
• Rozmazané nebo nahrazené pozadí a klíčování barvy

ZVUK
• Mikrofon iPhonu nebo Macu, zvuk obrazovky a mixér s měřiči
• Šumová brána, kompresor a limiter pro mikrofon

VÝSTUPY
• Virtuální webkamera pro FaceTime, Zoom, Meet a OBS
• Živé vysílání na YouTube nebo Twitch (RTMP/RTMPS)
• Okamžité opakování posledních sekund

15 jazyků a ilustrovaný průvodce v aplikaci. Sestavuje se v Xcode ze zdrojového kódu na GitHubu.""",
    "ro": """PhoneVision transformă iPhone-ul într-o cameră de înaltă calitate pentru Mac, iar Mac-ul într-un mic studio live. Este open source (MIT) și funcționează pe iPhone și Mac.

CAMERA IPHONE-ULUI PE MAC
• Previzualizare live prin cablu USB sau Wi-Fi, criptată și asociată cu un PIN
• Control de la distanță pentru obiectiv, zoom, focalizare, expunere și balansul de alb
• Fotografii la rezoluție completă și înregistrare pe Mac sau pe iPhone

STUDIO LIVE
• Scene cu tăietură sau estompare, imagine în imagine și mod studio
• Captură de ecran, imagini, GIF-uri animate și text deasupra
• Fundal estompat sau înlocuit și chroma key

AUDIO
• Microfonul iPhone-ului sau al Mac-ului, sunetul ecranului și mixer cu indicatoare
• Noise gate, compresor și limitator pentru microfon

IEȘIRI
• Cameră web virtuală pentru FaceTime, Zoom, Meet și OBS
• Transmisie live pe YouTube sau Twitch (RTMP/RTMPS)
• Reluare instantanee a ultimelor secunde

15 limbi și un ghid ilustrat în aplicație. Se compilează cu Xcode din codul de pe GitHub.""",
    "el": """Το PhoneVision μετατρέπει το iPhone σε κάμερα υψηλής ποιότητας για το Mac, και το Mac σε ένα μικρό ζωντανό στούντιο. Είναι ανοιχτού κώδικα (MIT) και λειτουργεί σε iPhone και Mac.

Η ΚΑΜΕΡΑ ΤΟΥ IPHONE ΣΤΟ MAC
• Ζωντανή προεπισκόπηση μέσω καλωδίου USB ή Wi-Fi, κρυπτογραφημένη και με σύζευξη μέσω PIN
• Απομακρυσμένος έλεγχος φακού, ζουμ, εστίασης, έκθεσης και ισορροπίας λευκού
• Φωτογραφίες σε πλήρη ανάλυση και εγγραφή στο Mac ή στο iPhone

ΖΩΝΤΑΝΟ ΣΤΟΥΝΤΙΟ
• Σκηνές με κοπή ή διάλυση, εικόνα σε εικόνα και λειτουργία στούντιο
• Λήψη οθόνης, εικόνες, κινούμενα GIF και κείμενο από πάνω
• Θολό ή αντικατεστημένο φόντο και chroma key

ΗΧΟΣ
• Μικρόφωνο iPhone ή Mac, ήχος οθόνης και μίκτης με μετρητές
• Πύλη θορύβου, συμπιεστής και περιοριστής για το μικρόφωνο

ΕΞΟΔΟΙ
• Εικονική κάμερα web για FaceTime, Zoom, Meet και OBS
• Ζωντανή μετάδοση σε YouTube ή Twitch (RTMP/RTMPS)
• Άμεση επανάληψη των τελευταίων δευτερολέπτων

15 γλώσσες και εικονογραφημένος οδηγός μέσα στην εφαρμογή. Μεταγλωττίζεται με το Xcode από τον κώδικα στο GitHub.""",
    "ru": """PhoneVision превращает iPhone в качественную камеру для Mac, а Mac — в небольшую студию трансляций. Программа с открытым исходным кодом (MIT), работает на iPhone и Mac.

КАМЕРА IPHONE НА MAC
• Просмотр в реальном времени по кабелю USB или Wi-Fi, с шифрованием и привязкой по PIN-коду
• Удалённое управление объективом, зумом, фокусом, экспозицией и балансом белого
• Фото в полном разрешении и запись на Mac или iPhone

СТУДИЯ ТРАНСЛЯЦИЙ
• Сцены со склейкой или плавным переходом, картинка в картинке и режим студии
• Захват экрана, изображения, анимированные GIF и текст поверх видео
• Размытый или заменённый фон и хромакей

ЗВУК
• Микрофон iPhone или Mac, звук экрана и микшер с индикаторами
• Шумовой гейт, компрессор и лимитер для микрофона

ВЫХОДЫ
• Виртуальная веб-камера для FaceTime, Zoom, Meet и OBS
• Прямые трансляции на YouTube или Twitch (RTMP/RTMPS)
• Мгновенный повтор последних секунд

15 языков (русского пока нет) и иллюстрированное руководство в приложении. Собирается в Xcode из исходного кода на GitHub.""",
    "ja": """PhoneVisionは、iPhoneをMac用の高画質カメラに、Macを小さなライブスタジオに変えます。オープンソース（MIT）で、iPhoneとMacで動作します。

iPhoneのカメラをMacで
• USBケーブルまたはWi-Fiでライブプレビュー。暗号化され、PINでペアリング
• レンズ、ズーム、フォーカス、露出、ホワイトバランスをリモート操作
• フル解像度の写真と、MacまたはiPhoneでの録画

ライブスタジオ
• カットやフェードで切り替えるシーン、ピクチャ・イン・ピクチャ、スタジオモード
• 画面キャプチャ、画像、アニメーションGIF、テキストの重ね合わせ
• 背景のぼかしや置き換え、クロマキー

オーディオ
• iPhoneまたはMacのマイク、画面の音声、メーター付きミキサー
• マイク用のノイズゲート、コンプレッサー、リミッター

出力
• FaceTime、Zoom、Meet、OBSで使える仮想Webカメラ
• YouTubeやTwitchへのライブ配信（RTMP/RTMPS）
• 直前の数秒間のインスタントリプレイ

15言語に対応し、図解付きのガイドをアプリ内に収録。GitHubのソースコードからXcodeでビルドします。""",
    "ko": """PhoneVision은 iPhone을 Mac용 고화질 카메라로, Mac을 작은 라이브 스튜디오로 바꿔 줍니다. 오픈 소스(MIT)이며 iPhone과 Mac에서 실행됩니다.

Mac에서 쓰는 iPhone 카메라
• USB 케이블 또는 Wi-Fi로 실시간 미리보기, 암호화되며 PIN으로 페어링
• 렌즈, 줌, 초점, 노출, 화이트 밸런스 원격 제어
• 최대 해상도 사진과 Mac 또는 iPhone에서 녹화

라이브 스튜디오
• 컷 또는 페이드로 전환하는 장면, 화면 속 화면, 스튜디오 모드
• 화면 캡처, 이미지, 움직이는 GIF, 텍스트 오버레이
• 배경 흐림 또는 교체와 크로마 키

오디오
• iPhone 또는 Mac 마이크, 화면 오디오, 미터가 있는 믹서
• 마이크용 노이즈 게이트, 컴프레서, 리미터

출력
• FaceTime, Zoom, Meet, OBS용 가상 웹캠
• YouTube 또는 Twitch로 라이브 방송(RTMP/RTMPS)
• 마지막 몇 초의 인스턴트 리플레이

15개 언어와 그림이 있는 앱 내 가이드. GitHub의 소스 코드로 Xcode에서 빌드합니다.""",
}

STUDIARIO_RU_DESC = """Studiario превращает ваши PDF и EPUB в полноценное пространство для учёбы: читайте, выделяйте, делайте заметки и повторяйте — всё в одном месте.

ЧИТАЙТЕ И ОТМЕЧАЙТЕ
• Импорт книг PDF и EPUB (EPUB один раз преобразуется в PDF)
• Выделение или подчёркивание любой области в 11 цветах
• Рисование прямо на странице маркером, ручкой и фломастером
• Быстрая прокрутка, переход к странице, прогресс чтения и инверсия цветов для занятий ночью
• Цветовые темы: День, Ночь, Сепия, Сумерки и Консоль, с возможностью сохранить цвета изображений
• Любое выделение можно изменить позже: область, цвет и стиль
• Коснитесь центра страницы, чтобы скрыть элементы управления и видеть только книгу

ТЕТРАДЬ ДЛЯ КАЖДОЙ СТРАНИЦЫ
• Холст, связанный со страницей, которую вы читаете, или закреплённый в точном месте
• Ручка, фломастер, маркер, ластик, лассо, фигуры и текстовые поля
• Чистый лист, в клетку, в линейку или в точку
• Вырезайте любую часть PDF в заметки и возвращайтесь к странице одним касанием
• На iPad работайте с PDF и заметками рядом
• Меняйте фигуры с помощью маркеров и форматируйте текст: три шрифта, размер и выравнивание

ИНСТРУМЕНТЫ ДЛЯ МАТЕМАТИКИ
• Линейка, угольники и транспортиры для точных чертежей
• Редактор формул с LaTeX: вычисляйте выражения и решайте уравнения

ПОВТОРЯЙТЕ ГЛАВНОЕ
• Карточки из любой области страницы
• Интервальное повторение показывает каждую карточку в нужный момент
• Все заметки книги в одной галерее

ДЕЛИТЕСЬ РАБОТОЙ
• Экспорт холста в PNG или PDF
• Экспорт всей книги в PDF со вставленными заметками

КОНФИДЕНЦИАЛЬНОСТЬ ПО УМОЛЧАНИЮ
Без аккаунта, без рекламы и без отслеживания. Ваши книги и заметки остаются на устройстве.

Доступность: VoiceOver, Голосовое управление, крупный текст и тёмный режим.

Доступно на 15 языках. Отлично работает с Apple Pencil."""
