// Language switch (Czech / Vietnamese) for the one-page site.
// Czech is written in the HTML; Vietnamese texts replace matching text nodes and attributes
// in the browser. The choice is remembered; ?lang=vi in the address opens the page in Vietnamese.
(function () {
  var VI = {
    // menu and hero
    '☰ Menu': '☰ Menu', 'Služby': 'Dịch vụ', 'Ceník': 'Bảng giá', 'Technické info': 'Kỹ thuật',
    'Fotogalerie': 'Hình ảnh', 'Videa': 'Video', 'Poptávka': 'Báo giá', 'Kontakt': 'Liên hệ',
    'Nařežeme vaši kulatinu přímo na místě': 'Chúng tôi xẻ gỗ tròn của bạn ngay tại chỗ',
    'Mobilní katr, energetická štěpka a zpracování dřeva. Spolehlivě už od roku 1999.': 'Máy cưa di động, dăm gỗ năng lượng và chế biến gỗ. Uy tín từ năm 1999.',
    '📞 Zavolat 777 683 851': '📞 Gọi 777 683 851', 'Domluvit pořez': 'Đặt lịch xẻ gỗ',
    'od 1999': 'từ 1999', 'zkušenosti s pořezem': 'kinh nghiệm xẻ gỗ', 'max. délka kmene': 'chiều dài thân gỗ tối đa',
    'doprava stroje': 'vận chuyển máy', 'nespokojenost = zdarma': 'không hài lòng = miễn phí',
    // services
    'Co pro vás uděláme': 'Chúng tôi làm gì cho bạn', 'Nabízené služby': 'Dịch vụ của chúng tôi',
    'Přijedeme s mobilním katrem až k vám a vše zpracujeme na místě.': 'Chúng tôi mang máy cưa di động đến tận nơi và xử lý mọi thứ ngay tại chỗ.',
    'Pořez kulatiny mobilním katrem u zákazníka': 'Xẻ gỗ tròn bằng máy cưa di động tại chỗ khách hàng',
    'délka kmene do 10 m': 'chiều dài thân gỗ đến 10 m', 'maximální průměr kmene 100 cm': 'đường kính thân gỗ tối đa 100 cm',
    'jakýkoliv sortiment včetně hranění': 'mọi quy cách, kể cả gỗ vuông cạnh', 'zpracováváme i tvrdé dřevo': 'xẻ được cả gỗ cứng',
    'doprava stroje na místo pořezu zdarma': 'miễn phí vận chuyển máy đến nơi xẻ',
    'Zpracování těžebních zbytků': 'Xử lý phế phẩm khai thác gỗ',
    'výroba zelené ekologické štěpky pro spalování v elektrárnách – označení O2': 'sản xuất dăm gỗ xanh thân thiện môi trường để đốt trong nhà máy điện – loại O2',
    'nákup a prodej štěpky': 'mua và bán dăm gỗ', 'úklid mýtiny po těžbě': 'dọn dẹp bãi rừng sau khai thác',
    'Další služby': 'Dịch vụ khác',
    'kvalitní sušení truhlářského řeziva v kondenzační sušárně – do délky 4 m': 'sấy gỗ mộc chất lượng cao trong lò sấy ngưng tụ – dài đến 4 m',
    'strojní krácení a štípání palivového dřeva (možné u domu i v lese)': 'cắt khúc và chẻ củi bằng máy (tại nhà hoặc trong rừng)',
    'pronájem strojů': 'cho thuê máy móc',
    'Co z vaší kulatiny nařežeme': 'Chúng tôi xẻ được gì từ gỗ tròn của bạn',
    'Trámy': 'Dầm', 'Krokve': 'Kèo mái', 'Hranoly': 'Gỗ hộp', 'Fošny': 'Ván dày', 'Prkna': 'Ván',
    'Latě': 'Lati', 'Hraněné řezivo': 'Gỗ xẻ vuông cạnh', 'Tvrdé dřevo': 'Gỗ cứng',
    'Proč mobilní katr': 'Vì sao chọn máy cưa di động',
    'Nevozíte dřevo na pilu, pila přijede za vámi.': 'Bạn không cần chở gỗ đến xưởng – xưởng cưa sẽ đến với bạn.',
    'Žádný převoz dřeva': 'Không phải chở gỗ',
    'Ušetříte za odvoz kulatiny na pilu a řeziva zpátky.': 'Tiết kiệm chi phí chở gỗ tròn đến xưởng và chở gỗ xẻ về.',
    'Doprava stroje zdarma': 'Miễn phí vận chuyển máy',
    'Katr přivezeme na místo pořezu bez příplatku.': 'Chúng tôi chở máy cưa đến nơi xẻ mà không tính thêm phí.',
    'Vše zůstane vám': 'Mọi thứ thuộc về bạn',
    'Odřezky a piliny vám zůstanou na topení či podestýlku.': 'Bìa gỗ và mùn cưa để lại cho bạn làm chất đốt hoặc lót chuồng.',
    'Pořez zdarma, když nebudete spokojeni': 'Xẻ miễn phí nếu bạn không hài lòng',
    'Za svou práci ručíme. Řežeme od roku 1999.': 'Chúng tôi bảo đảm chất lượng công việc. Xẻ gỗ từ năm 1999.',
    // prices
    'Kolik to stojí': 'Chi phí bao nhiêu',
    'Férové ceny, věrnostní slevy a doprava stroje zdarma.': 'Giá công bằng, giảm giá cho khách quen và miễn phí vận chuyển máy.',
    'Ceník pořezu kulatiny': 'Bảng giá xẻ gỗ tròn', 'od 1 100 Kč/m³': 'từ 1\u00a0100 Kč/m³',
    'poskytujeme věrnostní slevy na opakovaný pořez': 'giảm giá cho khách hàng xẻ gỗ nhiều lần',
    'doprava stroje na místo pořezu je zdarma': 'vận chuyển máy đến nơi xẻ miễn phí',
    'pro aktuální ceník volejte, prosím,': 'để biết giá hiện tại, vui lòng gọi',
    ', nebo nám pošlete': ', hoặc gửi cho chúng tôi', 'poptávku': 'yêu cầu báo giá',
    'Ceník úklidu po těžbě': 'Bảng giá dọn dẹp sau khai thác', 'za těžební zbytky': 'đổi lấy phế phẩm',
    'za úklid mýtiny si odvezeme těžební zbytky': 'thay cho tiền công dọn bãi rừng, chúng tôi nhận phế phẩm khai thác',
    'ze zbytků vyrobíme energetickou štěpku O2': 'từ phế phẩm chúng tôi sản xuất dăm gỗ năng lượng O2',
    // technical info
    'Než přijedeme': 'Trước khi chúng tôi đến', 'Technické informace': 'Thông tin kỹ thuật',
    'Co katr potřebuje a jak se na pořez připravit, abychom mohli hned začít.': 'Máy cưa cần gì và cách chuẩn bị để chúng tôi có thể bắt đầu ngay.',
    'maximální průměr kmene': 'đường kính thân gỗ tối đa',
    'průměrná spotřeba na 1 m³ kulatiny (v hrubém stavu)': 'điện năng tiêu thụ trung bình cho 1 m³ gỗ tròn (gỗ thô)',
    'třífázová přípojka, jistič min. 20 A': 'điện ba pha, aptomat tối thiểu 20 A',
    'Připojení k elektrické síti': 'Đấu nối điện', 'přípojka třífázového proudu 380 V': 'nguồn điện ba pha 380 V',
    'jistič 20 A s motorovou charakteristikou označený písmenem D, nebo jakýkoliv jistič 25 A': 'aptomat 20 A loại dùng cho động cơ (đặc tính D), hoặc bất kỳ aptomat 25 A nào',
    'průměrná spotřeba stroje je 1,5–2,5 kWh na 1 m³ kulatiny (v hrubém stavu)': 'điện năng tiêu thụ trung bình của máy là 1,5–2,5 kWh cho 1 m³ gỗ tròn (gỗ thô)',
    'Jak se připravit na pořez': 'Cách chuẩn bị trước khi xẻ gỗ',
    'Rovné místo pro postavení katru s dobrým příjezdem.': 'Mặt bằng phẳng để đặt máy cưa, xe ra vào thuận tiện.',
    'Kulatinu složenou tak, aby šla dobře navalit na katr.': 'Gỗ tròn được xếp sao cho dễ lăn lên máy cưa.',
    'Místo, kam budeme skládat hotové řezivo.': 'Chỗ để xếp gỗ xẻ thành phẩm.',
    'Přípojku 380 V s jističem 20 A (charakteristika D) nebo 25 A.': 'Nguồn điện 380 V với aptomat 20 A (đặc tính D) hoặc 25 A.',
    'Seznam, jaké řezivo a v jakých rozměrech chcete.': 'Danh sách loại gỗ xẻ và kích thước bạn cần.',
    // gallery and videos
    'Z naší práce': 'Công việc của chúng tôi',
    'Mobilní katr, kulatina, řezivo, štěpka a technika, se kterou pracujeme.': 'Máy cưa di động, gỗ tròn, gỗ xẻ, dăm gỗ và máy móc chúng tôi sử dụng.',
    'Jak pracujeme': 'Cách chúng tôi làm việc',
    'Výroba energetické štěpky': 'Sản xuất dăm gỗ năng lượng',
    'Traktor s hydraulickou rukou podává větve rovnou do štěpkovače.': 'Máy kéo có cần cẩu thủy lực đưa cành cây thẳng vào máy băm dăm.',
    'Řez kulatiny': 'Xẻ gỗ tròn',
    'Pásová pila projíždí kmenem a odřezává jedno prkno za druhým.': 'Lưỡi cưa vòng chạy dọc thân gỗ và xẻ từng tấm ván một.',
    'Kmen připravený k řezu': 'Thân gỗ sẵn sàng để xẻ',
    'Kulatina upnutá na loži katru přímo u zákazníka.': 'Gỗ tròn được kẹp trên bệ máy cưa ngay tại chỗ khách hàng.',
    'Přesné nastavení rozměru': 'Cài đặt kích thước chính xác',
    'Tloušťku řeziva nastavujeme na ovládacím panelu.': 'Độ dày ván được cài đặt trên bảng điều khiển.',
    // enquiry form
    'Nezávazná poptávka': 'Yêu cầu báo giá miễn phí',
    'Vyplňte pár údajů a ozveme se vám na uvedené telefonní číslo.': 'Điền vài thông tin, chúng tôi sẽ gọi lại theo số điện thoại bạn cung cấp.',
    'Jméno / název firmy': 'Họ tên / tên công ty', 'Telefonní číslo': 'Số điện thoại',
    'Místo pořezu (obec, okres)': 'Nơi xẻ gỗ (thị trấn, huyện)', 'Přibližný objem kulatiny': 'Khối lượng gỗ tròn ước tính',
    'Nejzazší termín pořezu': 'Thời hạn xẻ muộn nhất', 'Dotaz / poznámka': 'Câu hỏi / ghi chú',
    'Údaje z formuláře použijeme jen k vyřízení vaší poptávky. Podrobnosti najdete v': 'Thông tin trong biểu mẫu chỉ được dùng để xử lý yêu cầu của bạn. Chi tiết xem tại',
    'zásadách ochrany osobních údajů': 'chính sách bảo vệ dữ liệu cá nhân (tiếng Séc)',
    'Odeslat poptávku': 'Gửi yêu cầu', 'povinný údaj': 'thông tin bắt buộc',
    'Raději zavoláte?': 'Bạn muốn gọi điện?', 'Domluvíme se rovnou po telefonu.': 'Chúng ta có thể trao đổi ngay qua điện thoại.',
    'Co se hodí uvést': 'Nên cho chúng tôi biết', 'kolik je zhruba kulatiny a jak je dlouhá': 'khoảng bao nhiêu gỗ tròn và dài bao nhiêu',
    'jaké řezivo potřebujete (trámy, fošny, prkna…)': 'bạn cần loại gỗ xẻ nào (dầm, ván dày, ván…)',
    'kde se bude řezat a jak je to místo přístupné': 'xẻ ở đâu và xe có vào được nơi đó không',
    'Vyplňte prosím jméno a telefon.': 'Vui lòng điền họ tên và số điện thoại.',
    'Toto je náhled webu – formulář zatím nic neodesílá. Zavolejte prosím na 777 683 851.': 'Đây là bản xem trước của trang web – biểu mẫu chưa gửi đi được. Vui lòng gọi 777 683 851.',
    // contact and footer
    'Jsme tu pro vás': 'Chúng tôi luôn sẵn sàng',
    'Zavolejte, napište nebo nás najděte ve Světlé nad Sázavou.': 'Hãy gọi điện, gửi e-mail hoặc đến gặp chúng tôi tại Světlá nad Sázavou.',
    'Mobil': 'Di động', 'Telefon': 'Điện thoại', 'Mobil:': 'Di động:', 'Telefon:': 'Điện thoại:',
    'Podnikatel:': 'Chủ doanh nghiệp:', 'IČ:': 'Mã số doanh nghiệp (IČ):', 'Místo podnikání:': 'Địa chỉ kinh doanh:',
    'Kam jezdíme:': 'Phạm vi phục vụ:', 'celá Česká republika, po dohodě kamkoliv': 'toàn Cộng hòa Séc, đi bất cứ đâu theo thỏa thuận',
    'prohlášení o ochraně osobních údajů': 'chính sách bảo vệ dữ liệu cá nhân (tiếng Séc)',
    'Zobrazit na Mapy.cz': 'Xem trên Mapy.cz',
    'Pořez kulatiny mobilním katrem, energetická štěpka a zpracování dřeva. Od roku 1999.': 'Xẻ gỗ tròn bằng máy cưa di động, dăm gỗ năng lượng và chế biến gỗ. Từ năm 1999.',
    'Na stránce': 'Trên trang', 'Ochrana osobních údajů (GDPR)': 'Bảo vệ dữ liệu cá nhân (GDPR, tiếng Séc)',
    // image descriptions and button labels
    'Mobilní pásová pila při pořezu kulatiny': 'Máy cưa vòng di động đang xẻ gỗ tròn',
    'Mobilní katr – Zdeněk Novotný': 'Máy cưa di động – Zdeněk Novotný',
    'Mobilní katr – 3D pila s nápisem': 'Máy cưa di động – lưỡi cưa 3D có chữ',
    'Stromek a vykukující zajíc': 'Cây thông và chú thỏ ló đầu', 'Linková kresba smrku a zajíce': 'Hình vẽ cây vân sam và chú thỏ',
    'Mobilní katr při pořezu': 'Máy cưa di động đang xẻ gỗ', 'Energetická štěpka': 'Dăm gỗ năng lượng', 'Hotové řezivo': 'Gỗ xẻ thành phẩm',
    'Předchozí fotografie': 'Ảnh trước', 'Další fotografie': 'Ảnh tiếp theo', 'Fotografie – posouvejte do stran': 'Hình ảnh – vuốt sang ngang',
    'Fotografie': 'Hình ảnh', 'Zavřít': 'Đóng', 'Předchozí': 'Trước', 'Další': 'Tiếp', 'Předchozí video': 'Video trước', 'Další video': 'Video tiếp theo',
    'Volba jazyka': 'Chọn ngôn ngữ'
  };
  var VZORY = [
    [/^(\d+ \/ \d+) · posouvejte do stran$/, '$1 · vuốt sang ngang'],
    [/^Fotografie (\d+) z naší práce$/, 'Ảnh $1 về công việc của chúng tôi'],
    [/^Přehrát video (.+) se zvukem$/, function (m, x) { return 'Phát video ' + (VI[x] || x) + ' có âm thanh'; }]
  ];
  var TITULEK = 'Máy cưa di động Zdeněk Novotný – xẻ gỗ tròn tại chỗ';
  var ATR = ['alt', 'aria-label', 'placeholder', 'title'];

  function preloz(text) {
    var k = text.replace(/\s+/g, ' ').trim();
    if (!k) return null;
    if (Object.prototype.hasOwnProperty.call(VI, k)) return VI[k];
    for (var i = 0; i < VZORY.length; i++) if (VZORY[i][0].test(k)) return k.replace(VZORY[i][0], VZORY[i][1]);
    return null;
  }
  // the owner's tuning panel, scripts and drawings stay as they are
  function vynech(el) { return !el || !!el.closest('script,style,#ladeni,svg,.jazyky'); }

  var puvodni = new Map(), puvodniAtr = new Map(), puvodniTitulek = document.title, zapnuto = false;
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
        if (preloz(z.target.nodeValue) !== null) puvodni.set(z.target, z.target.nodeValue);
        prelozUzel(z.target);
      } else z.addedNodes.forEach(prelozVse);
    });
  });

  var tlacitka = [].slice.call(document.querySelectorAll('.jazyky button'));
  function nastav(j) {
    j = j === 'vi' ? 'vi' : 'cs';
    try { localStorage.setItem('mobilnikatr-jazyk', j); } catch (e) {}
    document.documentElement.lang = j;
    tlacitka.forEach(function (b) { var ano = b.dataset.j === j; b.classList.toggle('aktivni', ano); b.setAttribute('aria-pressed', ano); });
    if (j === 'vi' && !zapnuto) {
      zapnuto = true;
      prelozVse(document.body);
      document.title = TITULEK;
      hlidac.observe(document.body, { childList: true, subtree: true, characterData: true });
    } else if (j === 'cs' && zapnuto) {
      zapnuto = false;
      hlidac.disconnect();
      puvodni.forEach(function (v, n) { n.nodeValue = v; });
      puvodniAtr.forEach(function (o, el) { for (var a in o) el.setAttribute(a, o[a]); });
      puvodni.clear(); puvodniAtr.clear();
      document.title = puvodniTitulek;
    }
  }
  tlacitka.forEach(function (b) { b.addEventListener('click', function () { nastav(b.dataset.j); }); });
  var zAdresy = new URLSearchParams(location.search).get('lang');
  var ulozeny = null; try { ulozeny = localStorage.getItem('mobilnikatr-jazyk'); } catch (e) {}
  nastav(zAdresy || ulozeny || 'cs');
})();
