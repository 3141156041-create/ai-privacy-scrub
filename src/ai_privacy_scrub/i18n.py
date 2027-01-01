# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-fe227731-205cfa72
"""10-language UI strings: zh en ja ko es fr de pt ru ar.

Zero-dependency. ``t(lang, key)`` falls back lang -> en -> zh -> key itself,
so a missing translation can never crash the CLI.
"""
from __future__ import annotations

import os
import re

LANGS = ["zh", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]
ALIASES = {
    "zh-cn": "zh", "zh-tw": "zh", "zh-hk": "zh", "cn": "zh", "chinese": "zh",
    "english": "en", "jp": "ja", "japanese": "ja", "kr": "ko", "korean": "ko",
    "spanish": "es", "french": "fr", "german": "de", "portuguese": "pt",
    "russian": "ru", "arabic": "ar",
}


def normalize_lang(lang: str | None) -> str:
    """Map user input like ``zh-CN`` / ``jp`` / ``English`` to a supported code."""
    if not lang:
        return "zh"
    lang = lang.strip().lower().replace("_", "-")
    lang = ALIASES.get(lang, lang)
    if lang in LANGS:
        return lang
    base = lang.split("-")[0]
    return base if base in LANGS else "en"


#: App display name per language, in LANGS order (brand name shown in
#: the window title / sidebar; switches with the UI language).
APP_NAMES = (
    '隐私脱敏',
    'Privacy Scrub',
    'プライバシー匿名化',
    '개인정보 비식별화',
    'Ocultador de privacidad',
    'Masquage de confidentialité',
    'Datenschutz-Schwärzer',
    'Ocultador de privacidade',
    'Скрыватель личных данных',
    'إخفاء الخصوصية',
)


def app_name(lang: str | None = None) -> str:
    """Display name of the app in *lang* (unknown -> fallback language)."""
    return APP_NAMES[LANGS.index(normalize_lang(lang))]


def detect_lang(text: str | None = None) -> str:
    """Guess UI language from text script, else from $LANG, else Chinese."""
    if text:
        if re.search(r"[぀-ヿ]", text):
            return "ja"
        if re.search(r"[가-힣]", text):
            return "ko"
        if re.search(r"[؀-ۿ]", text):
            return "ar"
        if re.search(r"[Ѐ-ӿ]", text):
            return "ru"
        if re.search(r"[一-鿿]", text):
            return "zh"
        low = f" {text.lower()} "
        hints = {
            "es": (" el ", " la ", " de ", " que ", " por favor "),
            "fr": (" le ", " la ", " les ", " merci ", " vous "),
            "de": (" der ", " die ", " und ", " bitte ", " nicht "),
            "pt": (" o ", " a ", " de ", " obrigado ", " por favor "),
        }
        best, score = "en", 0
        for lang, words in hints.items():
            hits = sum(w in low for w in words)
            if hits > score:
                best, score = lang, hits
        return best
    env = os.environ.get("LANG") or os.environ.get("LC_ALL") or ""
    return normalize_lang(env.split(".")[0]) if env else "zh"


_KEYS = [
    "title", "report", "found", "none", "category", "count", "position",
    "risk", "high", "medium", "low", "warning", "check_high", "restored",
    "mapping_saved", "placeholder_note", "disclaimer", "demo_note",
    "cat_cn_id", "cat_bank_card", "cat_api_key", "cat_password",
    "cat_cn_mobile", "cat_intl_phone", "cat_email", "cat_ip", "cat_plate",
    "cat_qq", "cat_wechat", "cat_address", "cat_name", "cat_passport",
    "ph_cn_id", "ph_bank_card", "ph_api_key", "ph_password", "ph_cn_mobile",
    "ph_intl_phone", "ph_email", "ph_ip", "ph_plate", "ph_qq", "ph_wechat",
    "ph_address", "ph_name", "ph_passport",
]

_RAW: dict[str, tuple[str, ...]] = {
"zh": (
 "AI 隐私脱敏", "检测报告", "共检出 {n} 处敏感信息", "未检出敏感信息（仍请人工复查）",
 "类别", "数量", "位置", "风险", "高", "中", "低",
 "警告：含高危信息（身份证/银行卡/密钥/密码），切勿原文发给 AI 或他人",
 "检查模式：检出高危信息，退出码 2", "已还原 {n} 处占位符", "映射表已保存到 {path}（含真值，勿外传）",
 "占位符模式：把脱敏文本发给 AI，回复后用 restore + 映射表还原真值",
 "规则检测可能漏检（如无上下文的人名）；发送前请人工扫一遍。纯本地运行，不联网。",
 "演示文本为虚构数据",
 "身份证号", "银行卡号", "API 密钥", "密码", "手机号", "国际电话", "邮箱", "IP 地址",
 "车牌号", "QQ 号", "微信号", "地址", "姓名", "护照号",
 "身份证", "银行卡", "密钥", "密码", "手机号", "电话", "邮箱", "IP", "车牌", "QQ",
 "微信", "地址", "姓名", "护照",
),
"en": (
 "AI Privacy Scrub", "Detection report", "Found {n} sensitive item(s)",
 "No sensitive information found (still review manually)",
 "Category", "Count", "Position", "Risk", "High", "Medium", "Low",
 "Warning: high-risk items (ID / bank card / API key / password) — never send the original to an AI or anyone",
 "Check mode: high-risk items found, exit code 2", "Restored {n} placeholder(s)",
 "Mapping saved to {path} (contains real values — keep it private)",
 "Placeholder mode: send the scrubbed text to the AI, then restore real values in its reply with restore + the mapping file",
 "Rule-based detection can miss things (e.g. names without context); eyeball the text before sending. Fully local, no network.",
 "Demo text is fictional",
 "National ID (China)", "Bank card", "API key", "Password", "Mobile (China)",
 "International phone", "Email", "IP address", "License plate (China)", "QQ",
 "WeChat ID", "Address", "Name", "Passport",
 "CN_ID", "BANK_CARD", "API_KEY", "PASSWORD", "PHONE", "PHONE_INTL", "EMAIL",
 "IP", "PLATE", "QQ", "WECHAT", "ADDRESS", "NAME", "PASSPORT",
),
"ja": (
 "AIプライバシー・スクラブ", "検出レポート", "機密情報を {n} 件検出",
 "機密情報は検出されませんでした（目視確認を推奨）",
 "カテゴリ", "件数", "位置", "リスク", "高", "中", "低",
 "警告：高リスク情報（身分証／銀行カード／APIキー／パスワード）を含みます。原文をAIや他人に送らないでください",
 "チェックモード：高リスク検出、終了コード 2", "プレースホルダを {n} 件復元しました",
 "対応表を {path} に保存しました（実値を含むため非公開に）",
 "プレースホルダ方式：マスク済みテキストをAIに送り、返信を restore と対応表で復元できます",
 "ルール検出は漏れる場合があります（文脈のない氏名など）。送信前に目視確認を。完全ローカル、通信なし。",
 "デモ文は架空のデータです",
 "身分証番号（中国）", "銀行カード", "APIキー", "パスワード", "携帯番号（中国）",
 "国際電話", "メール", "IPアドレス", "ナンバープレート（中国）", "QQ", "WeChat ID",
 "住所", "氏名", "パスポート",
 "CN_ID", "BANK_CARD", "API_KEY", "PASSWORD", "PHONE", "PHONE_INTL", "EMAIL",
 "IP", "PLATE", "QQ", "WECHAT", "ADDRESS", "NAME", "PASSPORT",
),
"ko": (
 "AI 개인정보 스크럽", "탐지 보고서", "민감 정보 {n}건 발견",
 "민감 정보가 발견되지 않았습니다(직접 확인 권장)",
 "범주", "개수", "위치", "위험도", "높음", "중간", "낮음",
 "경고: 고위험 정보(신분증/은행카드/API 키/비밀번호) 포함 — 원문을 AI나 타인에게 보내지 마세요",
 "검사 모드: 고위험 항목 발견, 종료 코드 2", "플레이스홀더 {n}건 복원 완료",
 "매핑을 {path}에 저장했습니다(실제 값 포함 — 비공개 유지)",
 "플레이스홀더 모드: 가려진 텍스트를 AI에 보내고, 답변은 restore와 매핑 파일로 복원하세요",
 "규칙 기반 탐지는 놓칠 수 있습니다(맥락 없는 이름 등). 보내기 전 직접 확인하세요. 완전 로컬, 네트워크 없음.",
 "데모 텍스트는 가상 데이터입니다",
 "신분증 번호(중국)", "은행 카드", "API 키", "비밀번호", "휴대폰(중국)",
 "국제 전화", "이메일", "IP 주소", "번호판(중국)", "QQ", "위챗 ID", "주소", "이름", "여권",
 "CN_ID", "BANK_CARD", "API_KEY", "PASSWORD", "PHONE", "PHONE_INTL", "EMAIL",
 "IP", "PLATE", "QQ", "WECHAT", "ADDRESS", "NAME", "PASSPORT",
),
"es": (
 "AI Privacy Scrub", "Informe de detección", "Se encontraron {n} dato(s) sensible(s)",
 "No se encontraron datos sensibles (revísalo igualmente)",
 "Categoría", "Cantidad", "Posición", "Riesgo", "Alto", "Medio", "Bajo",
 "Aviso: datos de alto riesgo (DNI / tarjeta / clave API / contraseña); nunca envíes el original a una IA ni a nadie",
 "Modo comprobación: datos de alto riesgo, código de salida 2", "Se restauraron {n} marcador(es)",
 "Correspondencia guardada en {path} (contiene valores reales: mantenla privada)",
 "Modo marcador: envía el texto limpio a la IA y restaura los valores reales en su respuesta con restore + el archivo de correspondencia",
 "La detección por reglas puede omitir datos (p. ej. nombres sin contexto); revísalo antes de enviar. Todo local, sin red.",
 "El texto de demostración es ficticio",
 "DNI (China)", "Tarjeta bancaria", "Clave API", "Contraseña", "Móvil (China)",
 "Teléfono internacional", "Correo", "Dirección IP", "Matrícula (China)", "QQ",
 "ID de WeChat", "Dirección", "Nombre", "Pasaporte",
 "CN_ID", "TARJETA", "CLAVE_API", "CONTRASENA", "TELEFONO", "TELEFONO_INTL",
 "CORREO", "IP", "MATRICULA", "QQ", "WECHAT", "DIRECCION", "NOMBRE", "PASAPORTE",
),
"fr": (
 "AI Privacy Scrub", "Rapport de détection", "{n} donnée(s) sensible(s) trouvée(s)",
 "Aucune donnée sensible trouvée (vérifiez quand même)",
 "Catégorie", "Nombre", "Position", "Risque", "Élevé", "Moyen", "Faible",
 "Attention : données à haut risque (pièce d'identité / carte / clé API / mot de passe) — n'envoyez jamais l'original à une IA ni à personne",
 "Mode vérification : données à haut risque, code de sortie 2", "{n} marqueur(s) restauré(s)",
 "Correspondance enregistrée dans {path} (valeurs réelles — gardez-la privée)",
 "Mode marqueur : envoyez le texte nettoyé à l'IA, puis restaurez les vraies valeurs dans sa réponse avec restore + le fichier de correspondance",
 "La détection par règles peut manquer des données (noms sans contexte) ; relisez avant d'envoyer. 100 % local, aucun réseau.",
 "Le texte de démo est fictif",
 "Pièce d'identité (Chine)", "Carte bancaire", "Clé API", "Mot de passe",
 "Mobile (Chine)", "Téléphone international", "E-mail", "Adresse IP",
 "Plaque (Chine)", "QQ", "ID WeChat", "Adresse", "Nom", "Passeport",
 "CN_ID", "CARTE", "CLE_API", "MOT_DE_PASSE", "TELEPHONE", "TELEPHONE_INTL",
 "EMAIL", "IP", "PLAQUE", "QQ", "WECHAT", "ADRESSE", "NOM", "PASSEPORT",
),
"de": (
 "AI Privacy Scrub", "Erkennungsbericht", "{n} sensible Angabe(n) gefunden",
 "Keine sensiblen Daten gefunden (bitte trotzdem prüfen)",
 "Kategorie", "Anzahl", "Position", "Risiko", "Hoch", "Mittel", "Niedrig",
 "Warnung: hochriskante Daten (Ausweis / Bankkarte / API-Schlüssel / Passwort) — Original niemals an eine KI oder andere senden",
 "Prüfmodus: hochriskante Daten gefunden, Exit-Code 2", "{n} Platzhalter wiederhergestellt",
 "Zuordnung in {path} gespeichert (enthält echte Werte — privat halten)",
 "Platzhalter-Modus: bereinigten Text an die KI senden, echte Werte in der Antwort mit restore + Zuordnungsdatei wiederherstellen",
 "Regelbasierte Erkennung kann etwas übersehen (z. B. Namen ohne Kontext); vor dem Senden prüfen. Rein lokal, kein Netzwerk.",
 "Demotext ist fiktiv",
 "Personalausweis (China)", "Bankkarte", "API-Schlüssel", "Passwort",
 "Handy (China)", "Internationale Telefonnummer", "E-Mail", "IP-Adresse",
 "Kennzeichen (China)", "QQ", "WeChat-ID", "Adresse", "Name", "Reisepass",
 "CN_ID", "BANKKARTE", "API_SCHLUESSEL", "PASSWORT", "TELEFON", "TELEFON_INTL",
 "EMAIL", "IP", "KENNZEICHEN", "QQ", "WECHAT", "ADRESSE", "NAME", "REISEPASS",
),
"pt": (
 "AI Privacy Scrub", "Relatório de deteção", "{n} dado(s) sensível(is) encontrado(s)",
 "Nenhum dado sensível encontrado (reveja mesmo assim)",
 "Categoria", "Quantidade", "Posição", "Risco", "Alto", "Médio", "Baixo",
 "Aviso: dados de alto risco (documento / cartão / chave API / senha) — nunca envie o original a uma IA nem a ninguém",
 "Modo verificação: dados de alto risco, código de saída 2", "{n} marcador(es) restaurado(s)",
 "Mapeamento guardado em {path} (contém valores reais — mantenha privado)",
 "Modo marcador: envie o texto limpo à IA e restaure os valores reais na resposta com restore + o ficheiro de mapeamento",
 "A deteção por regras pode falhar (ex.: nomes sem contexto); reveja antes de enviar. Tudo local, sem rede.",
 "O texto de demonstração é fictício",
 "Documento (China)", "Cartão bancário", "Chave API", "Senha", "Telemóvel (China)",
 "Telefone internacional", "E-mail", "Endereço IP", "Matrícula (China)", "QQ",
 "ID WeChat", "Endereço", "Nome", "Passaporte",
 "CN_ID", "CARTAO", "CHAVE_API", "SENHA", "TELEFONE", "TELEFONE_INTL",
 "EMAIL", "IP", "MATRICULA", "QQ", "WECHAT", "ENDERECO", "NOME", "PASSAPORTE",
),
"ru": (
 "AI Privacy Scrub", "Отчёт об обнаружении", "Найдено чувствительных данных: {n}",
 "Чувствительные данные не найдены (всё равно проверьте вручную)",
 "Категория", "Количество", "Позиция", "Риск", "Высокий", "Средний", "Низкий",
 "Внимание: данные высокого риска (удостоверение / карта / API-ключ / пароль) — никогда не отправляйте оригинал ИИ или кому-либо",
 "Режим проверки: найдены данные высокого риска, код выхода 2", "Восстановлено заполнителей: {n}",
 "Соответствие сохранено в {path} (содержит реальные значения — храните в тайне)",
 "Режим заполнителей: отправьте очищенный текст ИИ, затем восстановите реальные значения в ответе через restore + файл соответствия",
 "Правила могут что-то пропустить (например, имена без контекста); проверьте перед отправкой. Полностью локально, без сети.",
 "Демо-текст вымышлен",
 "Удостоверение (Китай)", "Банковская карта", "API-ключ", "Пароль",
 "Мобильный (Китай)", "Международный телефон", "Эл. почта", "IP-адрес",
 "Номерной знак (Китай)", "QQ", "ID WeChat", "Адрес", "Имя", "Паспорт",
 "CN_ID", "BANK_CARD", "API_KEY", "PASSWORD", "PHONE", "PHONE_INTL", "EMAIL",
 "IP", "PLATE", "QQ", "WECHAT", "ADDRESS", "NAME", "PASSPORT",
),
"ar": (
 "تنقية الخصوصية للذكاء الاصطناعي", "تقرير الكشف", "تم العثور على {n} عنصر حساس",
 "لم يتم العثور على معلومات حساسة (راجع يدويًا رغم ذلك)",
 "الفئة", "العدد", "الموضع", "الخطر", "عالٍ", "متوسط", "منخفض",
 "تحذير: بيانات عالية الخطورة (هوية / بطاقة بنكية / مفتاح API / كلمة مرور) — لا ترسل الأصل أبدًا إلى ذكاء اصطناعي أو أي شخص",
 "وضع الفحص: وُجدت بيانات عالية الخطورة، رمز الخروج 2", "تمت استعادة {n} عنصر نائب",
 "حُفظت خريطة الاستبدال في {path} (تحتوي قيمًا حقيقية — احتفظ بها سرية)",
 "وضع العناصر النائبة: أرسل النص المنقّى إلى الذكاء الاصطناعي، ثم استعد القيم الحقيقية في رده باستخدام restore وملف الخريطة",
 "قد يفوت الكشف بالقواعد بعض البيانات (مثل الأسماء دون سياق)؛ راجع قبل الإرسال. محلي بالكامل، دون شبكة.",
 "نص العرض التجريبي خيالي",
 "بطاقة هوية (الصين)", "بطاقة بنكية", "مفتاح API", "كلمة مرور", "جوال (الصين)",
 "هاتف دولي", "بريد إلكتروني", "عنوان IP", "لوحة سيارة (الصين)", "QQ",
 "معرّف WeChat", "العنوان", "الاسم", "جواز السفر",
 "CN_ID", "BANK_CARD", "API_KEY", "PASSWORD", "PHONE", "PHONE_INTL", "EMAIL",
 "IP", "PLATE", "QQ", "WECHAT", "ADDRESS", "NAME", "PASSPORT",
),
}

STRINGS: dict[str, dict[str, str]] = {
    lang: dict(zip(_KEYS, values)) for lang, values in _RAW.items()
}


def t(lang: str, key: str, **fmt: object) -> str:
    """Translate ``key`` with fallback lang -> en -> zh -> key."""
    lang = normalize_lang(lang)
    text = STRINGS.get(lang, {}).get(key) or STRINGS["en"].get(key) \
        or STRINGS["zh"].get(key) or key
    return text.format(**fmt) if fmt else text
