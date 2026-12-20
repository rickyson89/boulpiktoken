#!/usr/bin/env python3
"""Build the language versions of boulpiktoken.com from src/template.html.

English is the template text. Each other language lists its translations in
the same order as EN below. Run from the repo root:  python3 src/build.py
Writes index.html, fr/index.html, ht/index.html, es/index.html.
"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = open(os.path.join(ROOT, 'src', 'template.html'), encoding='utf-8').read()

LANGS = [('en', '/', 'EN'), ('fr', '/fr/', 'FR'), ('ht', '/ht/', 'HT'), ('es', '/es/', 'ES')]

EN = [
 # meta
 "Boulpik Token (BOULPIK) is a utility token on BNB Smart Chain powering a community built around decentralized financial literacy.",
 "Boulpik Token — Decentralized Financial Literacy",
 "BOULPIK is a BEP-20 utility token on BNB Smart Chain. 100 billion supply, contract, and how to buy.",
 # nav / footer
 "About", "How to buy BOULPIK", "How to buy", "Community", "Buy BOULPIK", "Disclaimer", "Contact",
 # hero
 "Decentralized financial literacy",
 "BOULPIK is a utility token on BNB Smart Chain for a community that brings together entrepreneurship, financial education and blockchain, so more people can understand money and take part in the digital economy.",
 "Buy on PancakeSwap", "Token details", "Ticker: BOULPIK", "Supply: 100,000,000,000",
 "Network: BSC (BEP-20)", "Liquidity locked to Aug 2027", "Boulpik Token gold coin emblem",
 # about
 "Knowledge first, then the token",
 "Boulpik started from a simple belief: financial knowledge and decentralized tools should be open to everyone, not only to people who already have access.",
 "The Boulpik Token is the utility layer of that community. It gives members a shared asset to learn with, hold and use as the ecosystem grows, while the education stays at the center.",
 "Our vision is a self-sustaining community where beginners and experienced traders, entrepreneurs and everyday savers grow together, in the USA, in Haiti and around the world.",
 # pillars
 "Accessibility", "Clear tools and lessons for people taking their first steps and for experienced investors alike.",
 "Innovation", "A roadmap that includes staking, NFTs and a secure built-in wallet as the ecosystem grows.",
 "A worldwide network of traders, entrepreneurs and people who want to understand money.",
 "Deflationary, burn on transactions",
 "Deflationary", "A share of tokens is burned on transactions, so circulating supply shrinks over time.",
 # token
 "Contract address", "Copy address", "View on BscScan",
 "Always check that the address matches this one exactly before you trade. Holders, transfers and burns are public on BscScan.",
 "Token name", "Ticker", "Total supply", "100,000,000,000 BOULPIK", "Where to trade",
 "Liquidity lock", "Until August 2027", "Supply model",
 "Copied", "Selected, press Ctrl+C",
 # buy
 "BOULPIK trades on PancakeSwap, a decentralized exchange on BNB Smart Chain. It takes a few minutes the first time.",
 "Get a wallet", "Install a wallet that supports BNB Smart Chain, such as MetaMask or Trust Wallet. Write down your recovery phrase and never share it.",
 "Add BNB", "Buy BNB on an exchange and send it to your wallet on the BNB Smart Chain network. You need it to swap and to pay network fees.",
 "Open PancakeSwap", "Go to PancakeSwap, connect your wallet, and paste the BOULPIK contract address in the token field.",
 "Swap and confirm", "Enter the amount of BNB to swap, check the price and slippage, then confirm in your wallet. BOULPIK will show in your wallet once you add the token.",
 # community
 "Join the community",
 "The Boulpik Token Orbit on Syfera is home base for updates, lessons and conversations with other holders. Follow along on our other channels too.",
 "Orbit on Syfera",
 # disclaimer
 "Nothing on this site is financial, investment, tax or legal advice. BOULPIK is a utility token within the Boulpik community. It does not represent ownership, equity, dividends or voting rights in any company, and it comes with no promise of value or return.",
 "Crypto assets are highly volatile and you can lose all of the money you put in. Only use funds you can afford to lose, do your own research, and make sure buying and holding tokens is legal where you live. Boulpik may update these terms at any time.",
]

FR = [
 "Boulpik Token (BOULPIK) est un jeton utilitaire sur BNB Smart Chain au service d'une communauté dédiée à l'éducation financière décentralisée.",
 "Boulpik Token — Éducation financière décentralisée",
 "BOULPIK est un jeton utilitaire BEP-20 sur BNB Smart Chain. Offre de 100 milliards, contrat et comment l'acheter.",
 "À propos", "Comment acheter BOULPIK", "Comment acheter", "Communauté", "Acheter BOULPIK", "Avertissement", "Contact",
 "Éducation financière décentralisée",
 "BOULPIK est un jeton utilitaire sur BNB Smart Chain pour une communauté qui réunit l'entrepreneuriat, l'éducation financière et la blockchain, afin que plus de gens comprennent l'argent et participent à l'économie numérique.",
 "Acheter sur PancakeSwap", "Détails du jeton", "Symbole : BOULPIK", "Offre : 100 000 000 000",
 "Réseau : BSC (BEP-20)", "Liquidité bloquée jusqu'en août 2027", "Emblème de la pièce d'or Boulpik Token",
 "Le savoir d'abord, le jeton ensuite",
 "Boulpik est né d'une conviction simple : le savoir financier et les outils décentralisés doivent être ouverts à tous, et pas seulement à ceux qui y ont déjà accès.",
 "Le Boulpik Token est la couche utilitaire de cette communauté. Il offre aux membres un actif commun pour apprendre, le détenir et l'utiliser à mesure que l'écosystème grandit, tandis que l'éducation reste au centre.",
 "Notre vision est une communauté autonome où débutants et traders expérimentés, entrepreneurs et épargnants grandissent ensemble, aux États-Unis, en Haïti et partout dans le monde.",
 "Accessibilité", "Des outils et des leçons clairs, aussi bien pour ceux qui font leurs premiers pas que pour les investisseurs expérimentés.",
 "Innovation", "Une feuille de route qui prévoit le staking, les NFT et un portefeuille intégré sécurisé à mesure que l'écosystème grandit.",
 "Un réseau mondial de traders, d'entrepreneurs et de personnes qui veulent comprendre l'argent.",
 "Déflationniste, brûlage sur les transactions",
 "Déflationniste", "Une partie des jetons est brûlée lors des transactions, de sorte que l'offre en circulation diminue avec le temps.",
 "Adresse du contrat", "Copier l'adresse", "Voir sur BscScan",
 "Vérifiez toujours que l'adresse correspond exactement à celle-ci avant de trader. Les détenteurs, transferts et brûlages sont publics sur BscScan.",
 "Nom du jeton", "Symbole", "Offre totale", "100 000 000 000 BOULPIK", "Où l'échanger",
 "Blocage de liquidité", "Jusqu'en août 2027", "Modèle d'offre",
 "Copié", "Sélectionné, appuyez sur Ctrl+C",
 "BOULPIK s'échange sur PancakeSwap, une plateforme d'échange décentralisée sur BNB Smart Chain. La première fois, cela ne prend que quelques minutes.",
 "Obtenir un portefeuille", "Installez un portefeuille compatible avec BNB Smart Chain, comme MetaMask ou Trust Wallet. Notez votre phrase de récupération et ne la partagez jamais.",
 "Ajouter des BNB", "Achetez des BNB sur une plateforme d'échange et envoyez-les vers votre portefeuille sur le réseau BNB Smart Chain. Ils servent à faire l'échange et à payer les frais de réseau.",
 "Ouvrir PancakeSwap", "Allez sur PancakeSwap, connectez votre portefeuille et collez l'adresse du contrat BOULPIK dans le champ du jeton.",
 "Échanger et confirmer", "Saisissez le montant de BNB à échanger, vérifiez le prix et le slippage, puis confirmez dans votre portefeuille. BOULPIK apparaîtra dans votre portefeuille une fois le jeton ajouté.",
 "Rejoindre la communauté",
 "L'Orbit Boulpik Token sur Syfera est le point de rendez-vous pour les actualités, les leçons et les échanges avec les autres détenteurs. Suivez-nous aussi sur nos autres réseaux.",
 "Orbit sur Syfera",
 "Rien sur ce site ne constitue un conseil financier, d'investissement, fiscal ou juridique. BOULPIK est un jeton utilitaire au sein de la communauté Boulpik. Il ne représente aucune propriété, part, dividende ou droit de vote dans une entreprise, et il ne comporte aucune promesse de valeur ou de rendement.",
 "Les cryptoactifs sont très volatils et vous pouvez perdre la totalité de l'argent investi. N'utilisez que des fonds que vous pouvez vous permettre de perdre, faites vos propres recherches et assurez-vous que l'achat et la détention de jetons sont légaux là où vous vivez. Boulpik peut modifier ces conditions à tout moment.",
]

HT = [
 "Boulpik Token (BOULPIK) se yon token itilite sou BNB Smart Chain ki sèvi yon kominote ki bati sou edikasyon finansye desantralize.",
 "Boulpik Token — Edikasyon finansye desantralize",
 "BOULPIK se yon token itilite BEP-20 sou BNB Smart Chain. 100 milya token, adrès kontra a, ak kijan pou achte.",
 "Apwopo", "Kijan pou achte BOULPIK", "Kijan pou achte", "Kominote", "Achte BOULPIK", "Avètisman", "Kontak",
 "Edikasyon finansye desantralize",
 "BOULPIK se yon token itilite sou BNB Smart Chain pou yon kominote ki mete antreprenarya, edikasyon finansye ak blockchain ansanm, pou plis moun ka konprann lajan epi patisipe nan ekonomi dijital la.",
 "Achte sou PancakeSwap", "Detay token an", "Senbòl: BOULPIK", "Kantite total: 100,000,000,000",
 "Rezo: BSC (BEP-20)", "Likidite bloke jiska out 2027", "Anblèm pyès lò Boulpik Token",
 "Konesans an premye, token an apre",
 "Boulpik kòmanse ak yon lide senp: konesans sou lajan ak zouti desantralize dwe louvri pou tout moun, pa sèlman pou moun ki deja gen aksè.",
 "Boulpik Token se kouch itilite kominote sa a. Li bay manm yo yon byen yo pataje pou yo aprann avè l, kenbe l epi sèvi avè l pandan ekosistèm nan ap grandi, men edikasyon an rete nan mitan tout bagay.",
 "Vizyon nou se yon kominote ki kanpe sou pwòp pye l, kote moun k ap kòmanse ak trader ki gen eksperyans, antreprenè ak moun k ap fè ti ekonomi chak jou grandi ansanm, Ozetazini, ann Ayiti ak toupatou sou latè.",
 "Aksè", "Zouti klè ak leson pou moun k ap fè premye pa yo, menm jan pou envestisè ki gen eksperyans.",
 "Inovasyon", "Yon plan ki gen ladan l staking, NFT ak yon wallet entegre ki an sekirite pandan ekosistèm nan ap grandi.",
 "Yon rezo atravè lemond trader, antreprenè ak moun ki vle konprann lajan.",
 "Deflasyonè, token boule sou tranzaksyon",
 "Deflasyonè", "Yon pati nan token yo boule sou tranzaksyon yo, kidonk kantite ki an sikilasyon an ap diminye ak tan.",
 "Adrès kontra a", "Kopye adrès la", "Gade l sou BscScan",
 "Toujou verifye adrès la egzakteman menm jan ak sa a anvan ou fè tranzaksyon. Moun ki kenbe token an, transfè yo ak token ki boule yo parèt piblikman sou BscScan.",
 "Non token an", "Senbòl", "Kantite total", "100,000,000,000 BOULPIK", "Kote pou fè echanj",
 "Likidite bloke", "Jiska out 2027", "Modèl kantite",
 "Kopye", "Seleksyone, peze Ctrl+C",
 "BOULPIK fè echanj sou PancakeSwap, yon platfòm echanj desantralize sou BNB Smart Chain. Premye fwa a pran kèk minit sèlman.",
 "Pran yon wallet", "Enstale yon wallet ki mache ak BNB Smart Chain, tankou MetaMask oswa Trust Wallet. Ekri fraz rekiperasyon ou an epi pa janm bay pèsonn li.",
 "Mete BNB", "Achte BNB sou yon platfòm echanj epi voye l nan wallet ou sou rezo BNB Smart Chain. W ap bezwen l pou fè swap la ak pou peye frè rezo yo.",
 "Louvri PancakeSwap", "Ale sou PancakeSwap, konekte wallet ou, epi kole adrès kontra BOULPIK la nan kaz token an.",
 "Fè swap la epi konfime", "Mete kantite BNB ou vle chanje a, verifye pri a ak slippage la, epi konfime nan wallet ou. BOULPIK ap parèt nan wallet ou lè ou ajoute token an.",
 "Antre nan kominote a",
 "Orbit Boulpik Token sou Syfera se baz prensipal la pou nouvèl, leson ak konvèsasyon ak lòt moun ki kenbe token an. Swiv nou sou lòt chanèl nou yo tou.",
 "Orbit sou Syfera",
 "Anyen sou sit sa a pa konsèy finansye, konsèy envestisman, konsèy sou taks oswa konsèy legal. BOULPIK se yon token itilite nan kominote Boulpik. Li pa reprezante okenn pwopriyete, aksyon, dividann oswa dwa pou vote nan okenn konpayi, epi li pa vini ak okenn pwomès sou valè oswa sou benefis.",
 "Kripto yo monte desann anpil, epi ou ka pèdi tout lajan ou mete ladan l. Sèvi sèlman ak lajan ou ka aksepte pèdi, fè pwòp rechèch ou, epi asire w achte ak kenbe token legal kote w rete a. Boulpik ka chanje kondisyon sa yo nenpòt ki lè.",
]

ES = [
 "Boulpik Token (BOULPIK) es un token de utilidad en BNB Smart Chain que impulsa una comunidad centrada en la educación financiera descentralizada.",
 "Boulpik Token — Educación financiera descentralizada",
 "BOULPIK es un token de utilidad BEP-20 en BNB Smart Chain. Suministro de 100 mil millones, contrato y cómo comprar.",
 "Acerca de", "Cómo comprar BOULPIK", "Cómo comprar", "Comunidad", "Comprar BOULPIK", "Aviso legal", "Contacto",
 "Educación financiera descentralizada",
 "BOULPIK es un token de utilidad en BNB Smart Chain para una comunidad que une el emprendimiento, la educación financiera y el blockchain, para que más personas entiendan el dinero y participen en la economía digital.",
 "Comprar en PancakeSwap", "Detalles del token", "Símbolo: BOULPIK", "Suministro: 100.000.000.000",
 "Red: BSC (BEP-20)", "Liquidez bloqueada hasta agosto de 2027", "Emblema de la moneda de oro de Boulpik Token",
 "Primero el conocimiento, luego el token",
 "Boulpik nació de una idea sencilla: el conocimiento financiero y las herramientas descentralizadas deben estar al alcance de todos, no solo de quienes ya tienen acceso.",
 "El Boulpik Token es la capa de utilidad de esa comunidad. Da a los miembros un activo compartido para aprender, conservar y usar a medida que crece el ecosistema, mientras la educación sigue en el centro.",
 "Nuestra visión es una comunidad autosuficiente donde principiantes y traders con experiencia, emprendedores y ahorradores crecen juntos, en Estados Unidos, en Haití y en todo el mundo.",
 "Accesibilidad", "Herramientas y lecciones claras tanto para quienes dan sus primeros pasos como para inversionistas con experiencia.",
 "Innovación", "Una hoja de ruta que incluye staking, NFT y una billetera integrada y segura a medida que crece el ecosistema.",
 "Una red mundial de traders, emprendedores y personas que quieren entender el dinero.",
 "Deflacionario, quema en las transacciones",
 "Deflacionario", "Una parte de los tokens se quema en las transacciones, por lo que el suministro en circulación disminuye con el tiempo.",
 "Dirección del contrato", "Copiar dirección", "Ver en BscScan",
 "Verifica siempre que la dirección coincida exactamente con esta antes de operar. Los titulares, transferencias y quemas son públicos en BscScan.",
 "Nombre del token", "Símbolo", "Suministro total", "100.000.000.000 BOULPIK", "Dónde operar",
 "Bloqueo de liquidez", "Hasta agosto de 2027", "Modelo de suministro",
 "Copiado", "Seleccionado, pulsa Ctrl+C",
 "BOULPIK se negocia en PancakeSwap, un exchange descentralizado en BNB Smart Chain. La primera vez solo toma unos minutos.",
 "Consigue una billetera", "Instala una billetera compatible con BNB Smart Chain, como MetaMask o Trust Wallet. Anota tu frase de recuperación y nunca la compartas.",
 "Añade BNB", "Compra BNB en un exchange y envíalo a tu billetera en la red BNB Smart Chain. Lo necesitas para hacer el intercambio y pagar las comisiones de la red.",
 "Abre PancakeSwap", "Entra en PancakeSwap, conecta tu billetera y pega la dirección del contrato de BOULPIK en el campo del token.",
 "Intercambia y confirma", "Ingresa la cantidad de BNB que quieres intercambiar, revisa el precio y el slippage y confirma en tu billetera. BOULPIK aparecerá en tu billetera cuando agregues el token.",
 "Únete a la comunidad",
 "El Orbit de Boulpik Token en Syfera es el punto de encuentro para novedades, lecciones y conversaciones con otros titulares. Síguenos también en nuestros otros canales.",
 "Orbit en Syfera",
 "Nada en este sitio constituye asesoramiento financiero, de inversión, fiscal ni legal. BOULPIK es un token de utilidad dentro de la comunidad Boulpik. No representa propiedad, participación, dividendos ni derechos de voto en ninguna empresa, y no incluye ninguna promesa de valor o rendimiento.",
 "Los criptoactivos son muy volátiles y puedes perder todo el dinero que inviertas. Usa solo fondos que puedas permitirte perder, investiga por tu cuenta y asegúrate de que comprar y mantener tokens sea legal donde vives. Boulpik puede actualizar estos términos en cualquier momento.",
]

# Pillar title "Community" reuses the nav word; ordering below handles it.
TABLE = {'en': EN, 'fr': FR, 'ht': HT, 'es': ES}
for k, v in TABLE.items():
    assert len(v) == len(EN), (k, len(v), len(EN))

def js(s):
    return s.replace('\\', '\\\\').replace("'", "\\'")

def build(code, path):
    s = TPL
    if code != 'en':
        pairs = sorted(zip(EN, TABLE[code]), key=lambda p: -len(p[0]))
        for en, tr in pairs:
            hit = False
            q = "'" + en + "'"
            if q in s:
                s = s.replace(q, "'" + js(tr) + "'"); hit = True
            # remaining occurrences are HTML text or attribute values
            for pre, post in (('>', '<'), ('"', '"'), ('>', ''), ('', '<')):
                n = pre + en + post
                if n in s:
                    s = s.replace(n, pre + html.escape(tr, quote=True) + post); hit = True
            assert hit, (code, en)
    switch = '<div class="lang">' + ''.join(
        f'<a href="{p}" hreflang="{c}" lang="{c}"' + (' aria-current="page"' if c == code else '') + f'>{lbl}</a>'
        for c, p, lbl in LANGS) + '</div>'
    hreflang = '\n'.join(f'<link rel="alternate" hreflang="{c}" href="https://boulpiktoken.com{p}">' for c, p, _ in LANGS)
    hreflang += '\n<link rel="alternate" hreflang="x-default" href="https://boulpiktoken.com/">'
    s = s.replace('{{LANG}}', code).replace('{{PATH}}', path).replace('{{SWITCH}}', switch).replace('{{HREFLANG}}', hreflang)
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    return out

for c, p, _ in LANGS:
    print('wrote', build(c, p))
