// Language switch (Czech / English / Japanese) for the one-page site.
// Czech is written in the HTML; the other languages replace matching text nodes and attributes
// in the browser. The choice is remembered only when the visitor picks a language; ?lang=en or ?lang=ja in the address opens that language.
(function () {
  var NBSP = ' ';
  // each entry: Czech text -> [English, Japanese]
  var T = {
    // menu and hero
    '☰ Menu': ['☰ Menu', '☰ メニュー'], 'Služby': ['Services', 'サービス'], 'Ceník': ['Prices', '料金'],
    'Technické info': ['Tech info', '技術情報'], 'Fotogalerie': ['Gallery', '写真'], 'Videa': ['Videos', '動画'],
    'Poptávka': ['Enquiry', 'お問い合わせ'], 'Kontakt': ['Contact', '連絡先'],
    'Nařežeme vaši kulatinu přímo na místě': ['We saw your logs right on site', '丸太をその場で製材します'],
    'Mobilní katr, energetická štěpka a zpracování dřeva. Spolehlivě už od roku 1999.': ['Mobile sawmill, energy wood chips and timber processing. Reliable since 1999.', '移動式製材機、燃料用ウッドチップ、木材加工。1999年からの確かな実績。'],
    '📞 Zavolat 777 683 851': ['📞 Call +420 777 683 851', '📞 電話 +420 777 683 851'],
    'Zavolat 777 683 851': ['Call +420 777 683 851', '+420 777 683 851に電話する'],
    'Kopírovat': ['Copy', 'コピー'], 'Zkopírováno': ['Copied', 'コピーしました'], 'Adresa je označená': ['Address selected', 'アドレスを選択しました'], 'Kopírovat e-mailovou adresu': ['Copy the e-mail address', 'メールアドレスをコピー'],
    'Zavolat 569 452 743': ['Call +420 569 452 743', '+420 569 452 743に電話する'],
    'Domluvit pořez': ['Book a sawing job', '製材を予約する'],
    'od 1999': ['since 1999', '1999年から'], 'zkušenosti s pořezem': ['of sawing experience', '製材の経験'],
    'max. délka kmene': ['max. log length', '丸太の最大長'], 'doprava stroje': ['machine transport', '機械の運搬費'],
    'nespokojenost = zdarma': ['not satisfied = free', 'ご不満なら無料'],
    // services
    'Co pro vás uděláme': ['What we do for you', '私たちにできること'], 'Nabízené služby': ['Our services', 'サービス内容'],
    'Přijedeme s mobilním katrem až k vám a vše zpracujeme na místě.': ['We bring the mobile sawmill to you and process everything on site.', '移動式製材機でお伺いし、すべてその場で加工します。'],
    'Pořez kulatiny mobilním katrem u zákazníka': ['Sawing logs with a mobile sawmill at your place', 'お客様の現場での移動式製材機による丸太製材'],
    'délka kmene do 10 m': ['log length up to 10 m', '丸太の長さ10 mまで'],
    'maximální průměr kmene 100 cm': ['maximum log diameter 100 cm', '丸太の最大直径100 cm'],
    'jakýkoliv sortiment včetně hranění': ['any dimensions, including edged timber', 'あらゆる寸法に対応（耳すり加工を含む）'],
    'zpracováváme i tvrdé dřevo': ['we also saw hardwood', '広葉樹（硬材）も加工します'],
    'doprava stroje na místo pořezu zdarma': ['free transport of the machine to the site', '現場までの機械運搬は無料'],
    'Zpracování těžebních zbytků': ['Processing of logging residues', '伐採残材の処理'],
    'výroba zelené ekologické štěpky pro spalování v elektrárnách – označení O2': ['production of green eco wood chips for power plants – grade O2', '発電所向け燃料用グリーンウッドチップの製造（O2等級）'],
    'nákup a prodej štěpky': ['buying and selling wood chips', 'ウッドチップの買取・販売'],
    'úklid mýtiny po těžbě': ['clearing the cutting site after logging', '伐採後の現場の片付け'],
    'Další služby': ['More services', 'その他のサービス'],
    'kvalitní sušení truhlářského řeziva v kondenzační sušárně – do délky 4 m': ['quality drying of joinery timber in a condensation kiln – up to 4 m long', '凝縮式乾燥機による家具・建具用材の乾燥（長さ4 mまで）'],
    'strojní krácení a štípání palivového dřeva (možné u domu i v lese)': ['machine cutting and splitting of firewood (at your house or in the forest)', '薪の機械による玉切り・薪割り（ご自宅でも森でも）'],
    'pronájem strojů': ['machine rental', '機械のレンタル'],
    'Co z vaší kulatiny nařežeme': ['What we saw from your logs', '丸太から製材できるもの'],
    'Trámy': ['Beams', '梁'], 'Krokve': ['Rafters', '垂木'], 'Hranoly': ['Square timber', '角材'], 'Fošny': ['Planks', '厚板'],
    'Prkna': ['Boards', '板'], 'Latě': ['Battens', '桟木'], 'Hraněné řezivo': ['Edged timber', '耳すり材'], 'Tvrdé dřevo': ['Hardwood', '広葉樹材'],
    'Proč mobilní katr': ['Why a mobile sawmill', '移動式製材機を選ぶ理由'],
    'Nevozíte dřevo na pilu, pila přijede za vámi.': ['You don’t haul wood to the sawmill – the sawmill comes to you.', '木材を製材所へ運ぶ必要はありません。製材機がお伺いします。'],
    'Žádný převoz dřeva': ['No hauling of wood', '木材の運搬不要'],
    'Ušetříte za odvoz kulatiny na pilu a řeziva zpátky.': ['You save on taking logs to a sawmill and bringing the timber back.', '丸太を製材所へ運び、製材品を持ち帰る費用が節約できます。'],
    'Doprava stroje zdarma': ['Free machine transport', '機械の運搬無料'],
    'Katr přivezeme na místo pořezu bez příplatku.': ['We bring the sawmill to the site at no extra charge.', '追加料金なしで製材機を現場までお持ちします。'],
    'Vše zůstane vám': ['You keep everything', 'すべてお客様のもの'],
    'Odřezky a piliny vám zůstanou na topení či podestýlku.': ['Offcuts and sawdust stay with you for heating or bedding.', '端材やおがくずは燃料や敷料としてお使いいただけます。'],
    'Pořez zdarma, když nebudete spokojeni': ['Free sawing if you are not satisfied', 'ご満足いただけなければ製材無料'],
    'Za svou práci ručíme. Řežeme od roku 1999.': ['We stand behind our work. Sawing since 1999.', '仕事の品質を保証します。1999年から製材しています。'],
    // prices
    'Kolik to stojí': ['What it costs', '料金について'],
    'Férové ceny, věrnostní slevy a doprava stroje zdarma.': ['Fair prices, loyalty discounts and free machine transport.', '適正価格、リピーター割引、機械の運搬無料。'],
    'Ceník pořezu kulatiny': ['Log sawing prices', '丸太製材の料金'],
    'od 1 100 Kč/m³': ['from CZK 1' + NBSP + '100/m³', '1' + NBSP + '100 CZK/m³から'],
    'poskytujeme věrnostní slevy na opakovaný pořez': ['loyalty discounts for repeat jobs', 'リピーターのお客様には割引があります'],
    'doprava stroje na místo pořezu je zdarma': ['machine transport to the site is free', '現場までの機械運搬は無料です'],
    'pro aktuální ceník volejte, prosím,': ['for current prices please call', '最新の料金はお電話で'],
    ', nebo nám pošlete': [', or send us an', '、または'],
    'poptávku': ['enquiry', 'お問い合わせフォーム'],
    'Ceník úklidu po těžbě': ['Post-logging clean-up prices', '伐採後の片付け料金'],
    'za těžební zbytky': ['in exchange for residues', '残材と引き換え'],
    'za úklid mýtiny si odvezeme těžební zbytky': ['instead of payment for clearing the site we take the logging residues', '片付け費用の代わりに伐採残材を引き取ります'],
    'ze zbytků vyrobíme energetickou štěpku O2': ['we turn the residues into O2 energy wood chips', '残材からO2等級の燃料用チップを製造します'],
    // technical info
    'Než přijedeme': ['Before we arrive', 'お伺いする前に'], 'Technické informace': ['Technical information', '技術情報'],
    'Co katr potřebuje a jak se na pořez připravit, abychom mohli hned začít.': ['What the sawmill needs and how to prepare so we can start right away.', 'すぐに作業を始められるよう、製材機に必要なものと準備についてご案内します。'],
    'maximální průměr kmene': ['maximum log diameter', '丸太の最大直径'],
    'průměrná spotřeba na 1 m³ kulatiny (v hrubém stavu)': ['average consumption per 1 m³ of logs (unprocessed)', '丸太1 m³あたりの平均消費電力量（未加工材）'],
    'třífázová přípojka, jistič min. 20 A': ['three-phase supply, breaker min. 20 A', '三相電源、ブレーカー20 A以上'],
    'Připojení k elektrické síti': ['Power connection', '電源の接続'],
    'přípojka třífázového proudu 380 V': ['three-phase 380 V power supply', '三相380 V電源'],
    'jistič 20 A s motorovou charakteristikou označený písmenem D, nebo jakýkoliv jistič 25 A': ['20 A circuit breaker with motor characteristic (type D), or any 25 A breaker', 'モーター用特性（Dタイプ）の20 Aブレーカー、または任意の25 Aブレーカー'],
    'průměrná spotřeba stroje je 1,5–2,5 kWh na 1 m³ kulatiny (v hrubém stavu)': ['average machine consumption is 1.5–2.5 kWh per 1 m³ of logs (unprocessed)', '機械の平均消費電力量は丸太1 m³あたり1.5〜2.5 kWh（未加工材）'],
    '1,5–2,5 kWh': ['1.5–2.5 kWh', '1.5〜2.5 kWh'],
    'Jak se připravit na pořez': ['How to prepare for sawing', '製材の準備'],
    'Rovné místo pro postavení katru s dobrým příjezdem.': ['A level spot for the sawmill with good access.', '製材機を設置できる平らな場所と、車両が入れる通路。'],
    'Kulatinu složenou tak, aby šla dobře navalit na katr.': ['Logs stacked so they can easily be rolled onto the sawmill.', '製材機に載せやすいように積んだ丸太。'],
    'Místo, kam budeme skládat hotové řezivo.': ['A place to stack the finished timber.', '製材品を積み置く場所。'],
    'Přípojku 380 V s jističem 20 A (charakteristika D) nebo 25 A.': ['A 380 V supply with a 20 A (type D) or 25 A breaker.', '20 A（Dタイプ）または25 Aブレーカー付きの380 V電源。'],
    'Seznam, jaké řezivo a v jakých rozměrech chcete.': ['A list of the timber and sizes you want.', 'ご希望の製材品と寸法のリスト。'],
    // gallery and videos
    'Z naší práce': ['From our work', '私たちの仕事'],
    'Mobilní katr, kulatina, řezivo, štěpka a technika, se kterou pracujeme.': ['The mobile sawmill, logs, timber, wood chips and the machines we work with.', '移動式製材機、丸太、製材品、ウッドチップ、そして使用している機械。'],
    'Jak pracujeme': ['How we work', '作業の様子'],
    'Výroba energetické štěpky': ['Making energy wood chips', '燃料用チップの製造'],
    'Traktor s hydraulickou rukou podává větve rovnou do štěpkovače.': ['A tractor with a hydraulic crane feeds branches straight into the chipper.', '油圧クレーン付きトラクターが枝をチッパーに直接投入します。'],
    'Řez kulatiny': ['Sawing a log', '丸太の製材'],
    'Pásová pila projíždí kmenem a odřezává jedno prkno za druhým.': ['The band saw runs through the log and cuts one board after another.', '帯のこが丸太を進み、板を一枚ずつ切り出します。'],
    'Kmen připravený k řezu': ['A log ready to be sawn', '製材前の丸太'],
    'Kulatina upnutá na loži katru přímo u zákazníka.': ['A log clamped on the sawmill bed right at the customer’s place.', 'お客様の現場で製材機の台に固定された丸太。'],
    'Přesné nastavení rozměru': ['Precise size setting', '正確な寸法設定'],
    'Tloušťku řeziva nastavujeme na ovládacím panelu.': ['We set the board thickness on the control panel.', '板の厚さは操作パネルで設定します。'],
    // enquiry form
    'Nezávazná poptávka': ['Free, no-obligation enquiry', '無料・お気軽にお問い合わせ'],
    'Vyplňte pár údajů a ozveme se vám na uvedené telefonní číslo.': ['Fill in a few details and we will call you back.', '必要事項をご記入いただければ、ご記載の電話番号にご連絡します。'],
    'Jméno / název firmy': ['Name / company', 'お名前／会社名'], 'Telefonní číslo': ['Phone number', '電話番号'],
    'Místo pořezu (obec, okres)': ['Sawing location (town, district)', '製材場所（市町村・地区）'],
    'Přibližný objem kulatiny': ['Approximate volume of logs', '丸太のおおよその量'],
    'Nejzazší termín pořezu': ['Latest date for sawing', '製材の希望期限'], 'Dotaz / poznámka': ['Question / note', 'ご質問・備考'],
    'Údaje z formuláře použijeme jen k vyřízení vaší poptávky. Podrobnosti najdete v': ['We use the details from this form only to handle your enquiry. Details are in our', 'フォームの情報はお問い合わせへの対応にのみ使用します。詳しくは'],
    'zásadách ochrany osobních údajů': ['privacy policy (in Czech)', '個人情報保護方針（チェコ語）をご覧ください'],
    'Odeslat poptávku': ['Send enquiry', '送信する'], 'povinný údaj': ['required', '必須項目'],
    'Raději zavoláte?': ['Rather call?', 'お電話でも'], 'Domluvíme se rovnou po telefonu.': ['We can arrange everything by phone.', 'お電話で直接ご相談いただけます。'],
    'Co se hodí uvést': ['Useful to mention', 'お伝えいただきたいこと'],
    'kolik je zhruba kulatiny a jak je dlouhá': ['roughly how many logs there are and how long they are', '丸太のおおよその量と長さ'],
    'jaké řezivo potřebujete (trámy, fošny, prkna…)': ['what timber you need (beams, planks, boards…)', '必要な製材品（梁、厚板、板など）'],
    'kde se bude řezat a jak je to místo přístupné': ['where the sawing will be and how accessible the place is', '製材場所と、そこまでの車両の進入方法'],
    'Vyplňte prosím jméno a telefon.': ['Please fill in your name and phone number.', 'お名前と電話番号をご記入ください。'],
    'Toto je náhled webu – formulář zatím nic neodesílá. Zavolejte prosím na 777 683 851.': ['This is a website preview – the form does not send anything yet. Please call +420 777 683 851.', 'これはプレビュー版のため、フォームはまだ送信されません。+420 777 683 851までお電話ください。'],
    // contact and footer
    'Jsme tu pro vás': ['We are here for you', 'お気軽にどうぞ'],
    'Zavolejte, napište nebo nás najděte ve Světlé nad Sázavou.': ['Call us, write to us or find us in Světlá nad Sázavou.', 'お電話、メール、またはスヴィェトラー・ナド・サーザヴォウ（Světlá nad Sázavou）までお越しください。'],
    'Mobil': ['Mobile', '携帯電話'], 'Telefon': ['Phone', '電話'], 'Mobil:': ['Mobile:', '携帯電話：'], 'Telefon:': ['Phone:', '電話：'],
    'Podnikatel:': ['Business owner:', '事業者：'], 'IČ:': ['Company ID (IČ):', '事業者番号（IČ）：'], 'Místo podnikání:': ['Business address:', '所在地：'],
    'Kam jezdíme:': ['Where we go:', '対応地域：'],
    'celá Česká republika, po dohodě kamkoliv': ['the whole Czech Republic, anywhere by arrangement', 'チェコ全土、ご相談によりどこへでも'],
    'prohlášení o ochraně osobních údajů': ['privacy policy (in Czech)', '個人情報保護方針（チェコ語）'],
    'Zobrazit na Google Maps': ['Show on Google Maps', 'Google マップで表示'],
    'Pořez kulatiny mobilním katrem, energetická štěpka a zpracování dřeva. Od roku 1999.': ['Log sawing with a mobile sawmill, energy wood chips and timber processing. Since 1999.', '移動式製材機による丸太製材、燃料用ウッドチップ、木材加工。1999年から。'],
    'Zdeněk Novotný · IČ 45951438 · plátce DPH · zapsán v živnostenském rejstříku ·': ['Zdeněk Novotný · Company ID (IČ) 45951438 · VAT registered · entered in the Czech Trade Register ·', 'Zdeněk Novotný · 事業者番号（IČ）45951438 · 付加価値税（VAT）課税事業者 · チェコ営業登録簿に登録 ·'],
    'Na stránce': ['On this page', 'このページ'],
    'Ochrana osobních údajů (GDPR)': ['Privacy policy (GDPR, in Czech)', '個人情報保護（GDPR・チェコ語）'],
    // image descriptions and button labels
    'Mobilní pásová pila při pořezu kulatiny': ['Mobile band sawmill cutting a log', '丸太を製材中の移動式帯のこ製材機'],
    'Mobilní katr – Zdeněk Novotný': ['Mobile sawmill – Zdeněk Novotný', '移動式製材 – Zdeněk Novotný'],
    'Mobilní katr – 3D pila s nápisem': ['Mobile sawmill – 3D saw blade with lettering', '移動式製材 – 文字入りの3Dのこ刃'],
    'Stromek a vykukující zajíc': ['A tree and a peeking hare', '木と顔をのぞかせるウサギ'],
    'Linková kresba smrku a zajíce': ['Line drawing of a spruce and a hare', 'トウヒとウサギの線画'],
    'Mobilní katr při pořezu': ['The mobile sawmill at work', '製材中の移動式製材機'], 'Energetická štěpka': ['Energy wood chips', '燃料用ウッドチップ'],
    'Hotové řezivo': ['Finished timber', '製材品'],
    'Předchozí fotografie': ['Previous photo', '前の写真'], 'Další fotografie': ['Next photo', '次の写真'],
    'Fotografie – posouvejte do stran': ['Photos – swipe sideways', '写真 – 横にスワイプ'],
    'Fotografie': ['Photo', '写真'], 'Zavřít': ['Close', '閉じる'], 'Předchozí': ['Previous', '前へ'], 'Další': ['Next', '次へ'],
    // shortened page (services with prices)
    'bez DPH': ['excl. VAT', '税別'],
    'Odesíláme…': ['Sending…', '送信中…'],
    'Děkujeme, poptávka je odeslaná. Ozveme se vám na uvedené telefonní číslo.': ['Thank you, your enquiry has been sent. We will call you back.', 'お問い合わせを送信しました。ご記載の電話番号にご連絡します。'],
    'Poptávku se nepodařilo odeslat. Zavolejte prosím na 777 683 851.': ['The enquiry could not be sent. Please call +420 777 683 851.', '送信できませんでした。+420 777 683 851までお電話ください。'],
    'Služby a ceny': ['Services & prices', 'サービスと料金'], 'Fotky a videa': ['Photos & videos', '写真と動画'],
    'Pořez kulatiny': ['Log sawing', '丸太の製材'],
    'Trámy, krokve, hranoly, fošny, prkna i latě, také z tvrdého dřeva. Odřezky a piliny vám zůstanou na topení či podestýlku.': ['Beams, rafters, square timber, planks, boards and battens, hardwood included. Offcuts and sawdust stay with you for heating or bedding.', '梁、垂木、角材、厚板、板、桟木。広葉樹（硬材）にも対応します。端材やおがくずは燃料や敷料としてお使いいただけます。'],
    'na opakovaný pořez věrnostní sleva': ['loyalty discount for repeat jobs', 'リピーター割引あり'],
    'Úklid po těžbě': ['Clean-up after logging', '伐採後の片付け'],
    'Uklidíme mýtinu a ze zbytků vyrobíme energetickou štěpku O2 pro elektrárny. Štěpku také nakupujeme a prodáváme.': ['We clear the cutting site and turn the residues into O2 energy wood chips for power plants. We also buy and sell wood chips.', '伐採現場を片付け、残材から発電所向けのO2等級燃料用チップを製造します。チップの買取・販売も行っています。'],
    'Sušení řeziva': ['Timber drying', '製材品の乾燥'], 'Truhlářské řezivo do délky 4 m v kondenzační sušárně.': ['Joinery timber up to 4 m long in a condensation kiln.', '長さ4 mまでの家具・建具用材を凝縮式乾燥機で乾燥します。'],
    'na dotaz': ['on request', 'お問い合わせください'],
    'Palivové dřevo': ['Firewood', '薪'], 'Strojní krácení a štípání, u domu i v lese.': ['Machine cutting and splitting, at your house or in the forest.', '機械による玉切りと薪割り。ご自宅でも森でも対応します。'],
    'Pronájem strojů': ['Machine rental', '機械のレンタル'], 'Zavolejte, co potřebujete a na jak dlouho.': ['Call us with what you need and for how long.', '必要な機械と期間をお電話でお知らせください。'],
    'Pořez kulatiny mobilním katrem': ['Log sawing with a mobile sawmill', '移動式製材機による丸太製材'],
    'nejdelší kmen': ['longest log', '丸太の最大長'], 'největší průměr kmene': ['largest log diameter', '丸太の最大直径'],
    'třífázová přípojka, jistič 20 A typu D nebo jakýkoliv 25 A': ['three-phase supply, 20 A type D breaker or any 25 A breaker', '三相電源、20 AのDタイプブレーカー、または任意の25 Aブレーカー'],
    'spotřeba elektřiny na 1 m³ kulatiny': ['electricity used per 1 m³ of logs', '丸太1 m³あたりの消費電力量'],
    'Co připravit, než přijedeme': ['What to prepare before we arrive', 'お伺いする前にご準備いただくもの'],
    'Rovné místo pro katr s dobrým příjezdem.': ['A level spot for the sawmill with good access.', '製材機を設置できる平らな場所と、車両が入れる通路。'],
    'Kulatinu složenou tak, aby šla dobře navalit.': ['Logs stacked so they roll on easily.', '製材機に載せやすいように積んだ丸太。'],
    'Místo na hotové řezivo.': ['A place for the finished timber.', '製材品を置く場所。'], 'Seznam řeziva a rozměrů, které chcete.': ['A list of the timber and sizes you want.', 'ご希望の製材品と寸法のリスト。'],
    'Domluvme se': ['Let’s arrange it', 'ご相談ください'], 'Pevná linka': ['Landline', '固定電話'], 'E-mail': ['E-mail', 'メール'], 'Adresa': ['Address', '住所'], 'Kam jezdíme': ['Where we go', '対応地域'],
    'Jaké řezivo potřebujete': ['What timber do you need', '必要な製材品'],
    'Údaje použijeme jen k vyřízení poptávky, více v': ['We use these details only to handle your enquiry, see our', '入力内容はお問い合わせへの対応にのみ使用します。詳しくは'],
    'Složená kulatina': ['Stacked logs', '積まれた丸太'], 'Hotové hranoly': ['Finished square timber', '仕上がった角材'], 'Štěpkování do přívěsu': ['Chipping into a trailer', 'トレーラーへのチップ積み込み'],
    'Vyvážečka v lese': ['A forwarder in the forest', '森の中のフォワーダー'], 'Traktor s drapákem': ['A tractor with a grapple', 'グラップル付きトラクター'],
    'Štěpkovač za traktorem': ['A chipper behind a tractor', 'トラクターに連結したチッパー'], 'Štěpka s metrem': ['Wood chips with a tape measure', 'ウッドチップと巻尺'], 'Štěpkovač při práci na dvoře': ['The chipper working in a yard', '敷地内で作業中のチッパー'],
    'Předchozí video': ['Previous video', '前の動画'], 'Další video': ['Next video', '次の動画']
  };
  var JAZYKY = { en: 0, ja: 1 };
  var VZORY = [
    [/^(\d+ \/ \d+) · posouvejte do stran$/, function (m) { return [m[1] + ' · swipe sideways', m[1] + ' · 横にスワイプ']; }],
    [/^Fotografie (\d+) z naší práce$/, function (m) { return ['Photo ' + m[1] + ' of our work', '作業写真 ' + m[1]]; }],
    [/^Přehrát video (.+?)(?: se zvukem)?$/, function (m) {
      var n = T[m[1]] || [m[1], m[1]];
      return ['Play the video “' + n[0] + '”', '動画「' + n[1] + '」を再生'];
    }]
  ];
  var TITULKY = ['Mobile sawmill Zdeněk Novotný – log sawing on site', '移動式製材 Zdeněk Novotný – 丸太の出張製材'];
  var ATR = ['alt', 'aria-label', 'placeholder', 'title'];
  var ix = -1;   // index of the current foreign language, -1 = Czech

  function klic(text) { return text.replace(/\s+/g, ' ').trim(); }
  function jeCesky(k) {
    return Object.prototype.hasOwnProperty.call(T, k) || VZORY.some(function (v) { return v[0].test(k); });
  }
  function preloz(text) {
    var k = klic(text);
    if (!k || ix < 0) return null;
    if (Object.prototype.hasOwnProperty.call(T, k)) return T[k][ix];
    for (var i = 0; i < VZORY.length; i++) {
      var m = k.match(VZORY[i][0]);
      if (m) return VZORY[i][1](m)[ix];
    }
    return null;
  }
  // the owner's tuning panel, scripts, drawings and the switch itself stay as they are
  function vynech(el) { return !el || !!el.closest('script,style,#ladeni,svg,.jazyky,.jazyk'); }

  var puvodni = new Map(), puvodniAtr = new Map(), puvodniTitulek = document.title;
  function prelozUzel(n) {
    if (vynech(n.parentElement)) return;
    var v = n.nodeValue, p = preloz(v);
    if (p === null) return;
    if (!puvodni.has(n)) puvodni.set(n, v);
    var nv = v.match(/^\s*/)[0] + p + v.match(/\s*$/)[0];
    if (nv !== v) n.nodeValue = nv;
  }
  function prelozAtr(el) {
    if (vynech(el)) return;
    ATR.forEach(function (a) {
      var v = el.getAttribute(a), p = v && preloz(v);
      if (!p) return;
      var o = puvodniAtr.get(el) || {};
      if (!(a in o)) { o[a] = v; puvodniAtr.set(el, o); }
      if (p !== v) el.setAttribute(a, p);
    });
  }
  function prelozVse(koren) {
    if (koren.nodeType === 3) { prelozUzel(koren); return; }
    if (koren.nodeType !== 1) return;
    prelozAtr(koren);
    koren.querySelectorAll('*').forEach(prelozAtr);
    var w = document.createTreeWalker(koren, NodeFilter.SHOW_TEXT), n;
    while ((n = w.nextNode())) prelozUzel(n);
  }
  // texts written later by the page's own scripts (gallery counter, form messages, video player)
  var hlidac = new MutationObserver(function (zmeny) {
    zmeny.forEach(function (z) {
      if (z.type === 'characterData') {
        if (jeCesky(klic(z.target.nodeValue))) puvodni.set(z.target, z.target.nodeValue);
        prelozUzel(z.target);
      } else z.addedNodes.forEach(prelozVse);
    });
  });
  function obnov() {   // back to the Czech written in the page
    hlidac.disconnect();
    puvodni.forEach(function (v, n) { n.nodeValue = v; });
    puvodniAtr.forEach(function (o, el) { for (var a in o) el.setAttribute(a, o[a]); });
    puvodni.clear(); puvodniAtr.clear();
    document.title = puvodniTitulek;
  }

  var tlacitka = [].slice.call(document.querySelectorAll('.jazyky button, .jazyk button'));
  // drop-down with flags: closes after a choice, a click elsewhere or Escape
  var vyber = document.querySelector('.jazyk');
  if (vyber) {
    document.addEventListener('click', function (e) { if (!vyber.contains(e.target)) vyber.open = false; });
    vyber.addEventListener('keydown', function (e) { if (e.key === 'Escape' && vyber.open) { vyber.open = false; vyber.querySelector('summary').focus(); } });
  }
  function nastav(j, ulozit) {
    if (!(j in JAZYKY)) j = 'cs';
    if (ulozit) try { localStorage.setItem('mobilnikatr-jazyk', j); } catch (e) {}
    document.documentElement.lang = j;
    tlacitka.forEach(function (b) { var ano = b.dataset.j === j; b.classList.toggle('aktivni', ano); b.setAttribute('aria-pressed', ano); });
    if (vyber) { vyber.querySelector('summary .vlajka').outerHTML = vyber.querySelector('[data-j="' + j + '"] .vlajka').outerHTML; vyber.open = false; }
    var nove = j === 'cs' ? -1 : JAZYKY[j];
    if (nove === ix) return;
    if (ix >= 0) obnov();
    ix = nove;
    if (ix < 0) return;
    prelozVse(document.body);
    document.title = TITULKY[ix];
    hlidac.observe(document.body, { childList: true, subtree: true, characterData: true });
  }
  tlacitka.forEach(function (b) { b.addEventListener('click', function () { nastav(b.dataset.j, true); }); });
  var zAdresy = new URLSearchParams(location.search).get('lang');
  var ulozeny = null; try { ulozeny = localStorage.getItem('mobilnikatr-jazyk'); } catch (e) {}
  nastav(zAdresy || ulozeny || 'cs');
})();
