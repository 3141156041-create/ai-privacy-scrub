# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-fe227731-205cfa72
"""Clean minimal window page for one-click privacy scrubbing.

White, quiet, lots of whitespace: light sidebar, hairline separators,
rounded app icon and pill buttons. Same visual language as our other apps.
``__UI_JSON__`` / ``__ICON_SVG__`` are replaced at render time.
"""

_KEYS = ['title', 'sub', 'nav_scrub', 'nav_restore', 'ready', 'paste_clip', 'try_sample', 'clear', 'input_ph', 'found_none', 'found_n', 'high_warn', 'mode_mask', 'mode_ph', 'mode_fake', 'scrub_btn', 'result', 'copy', 'copied', 'copy_failed', 'paste_failed', 'clip_empty', 'privacy', 'check_update', 'up_to_date', 'new_version', 'download_update', 'updating', 'version_label', 'failed', 'restore_sub', 'reply_ph', 'mapping_ph', 'restore_btn', 'restored_n', 'use_last', 'no_mapping', 'cats_head', 'result_ph', 'empty_input']
_ROWS = {
 'zh-CN': ['隐私脱敏', '发给 AI 前，先在本机把敏感信息去掉', '脱敏', '还原', '已就绪 · 打开即可用', '一键粘贴', '示例一键试', '清空', '把要发给 AI 的文字粘贴到这里，输入时自动检测敏感信息…', '未检出敏感信息（仍请人工复查一遍）', '检出 {n} 处敏感信息', '含高危信息（身份证 / 银行卡 / 密钥 / 密码），切勿原文发送', '打码', '占位符（可还原）', '假数据', '一键脱敏', '脱敏结果', '一键复制结果', '已复制，去粘贴给 AI 吧', '复制失败，请手动选中复制', '读不到剪贴板，请点进输入框按 Ctrl+V 粘贴', '剪贴板是空的', '全程在本机处理，原文不上传、不联网', '检查软件更新', '已是最新版', '有新版', '下载新版', '正在更新…', '版本', '操作失败，请重试', '把 AI 的回复粘贴回来，占位符会换回真值（只在本机）', '粘贴 AI 的回复…', '映射表 JSON（脱敏后自动带入，也可粘贴 --map-out 的文件内容）', '一键还原', '已还原 {n} 处', '用上次脱敏的映射表', '还没有映射表：先脱敏一次，或粘贴映射表 JSON', '可检测 14 类', '脱敏结果会显示在这里', '先粘贴或输入文字'],
 'en': ['Privacy Scrub', 'Remove sensitive data on this computer before sending to an AI', 'Scrub', 'Restore', 'Ready — just paste', 'Paste in one click', 'Try the sample', 'Clear', 'Paste the text you want to send to an AI; sensitive data is detected as you type…', 'No sensitive data found (still review it yourself)', 'Found {n} sensitive item(s)', 'Contains high-risk data (ID / bank card / keys / passwords) — never send the original', 'Mask', 'Placeholders (restorable)', 'Fake data', 'Scrub in one click', 'Scrubbed result', 'Copy result', 'Copied — paste it to your AI', 'Copy failed; select and copy manually', 'Cannot read the clipboard; click the box and press Ctrl+V', 'Clipboard is empty', 'Everything runs on this computer; originals are never uploaded', 'Check for updates', 'Already up to date', 'New version', 'Download update', 'Updating…', 'Version', 'Something failed — please retry', 'Paste the AI reply back; placeholders become real values again (locally only)', 'Paste the AI reply…', 'Mapping JSON (filled automatically after scrubbing, or paste a --map-out file)', 'Restore in one click', 'Restored {n} item(s)', 'Use the last scrub mapping', 'No mapping yet: scrub something first, or paste mapping JSON', 'Detects 14 kinds', 'The scrubbed result will appear here', 'Paste or type some text first'],
 'ja': ['プライバシー匿名化', 'AIに送る前に、このPCで機密情報を除去', '除去', '復元', '準備完了 · 貼るだけ', 'ワンクリック貼り付け', 'サンプルを試す', 'クリア', 'AIに送る文章を貼ってください。入力中に自動検出します…', '機密情報は見つかりません（目視確認も）', '機密情報を {n} 件検出', '高リスク情報（身分証 / 銀行カード / キー / パスワード）を含みます。原文は送らないで', 'マスク', 'プレースホルダ（復元可）', '偽データ', 'ワンクリック除去', '除去結果', '結果をコピー', 'コピーしました', 'コピー失敗。手動でコピーしてください', 'クリップボードを読めません。Ctrl+Vで貼ってください', 'クリップボードが空です', 'すべてこのPCで処理。原文はアップロードされません', 'ソフトウェア更新を確認', '最新版です', '新バージョン', '新版をダウンロード', '更新中…', 'バージョン', '失敗しました。再試行してください', 'AIの返信を貼ると、プレースホルダが実値に戻ります（ローカルのみ）', 'AIの返信を貼る…', 'マッピングJSON（除去後に自動入力、--map-outファイルも可）', 'ワンクリック復元', '{n} 件を復元', '前回のマッピングを使う', 'マッピングがありません：先に除去するかJSONを貼ってください', '14種類を検出', '除去結果がここに表示されます', 'まず文章を貼るか入力してください'],
 'ko': ['개인정보 비식별화', 'AI에 보내기 전 이 컴퓨터에서 민감정보 제거', '제거', '복원', '준비 완료 · 붙여넣기만', '원클릭 붙여넣기', '예시 체험', '지우기', 'AI에 보낼 텍스트를 붙여넣으세요. 입력 중 자동 감지합니다…', '민감정보 없음 (직접 확인도 하세요)', '민감정보 {n}건 감지', '고위험 정보(신분증/은행카드/키/비밀번호) 포함 — 원문 전송 금지', '마스킹', '플레이스홀더(복원 가능)', '가짜 데이터', '원클릭 제거', '제거 결과', '결과 복사', '복사됨 — AI에 붙여넣으세요', '복사 실패, 수동 복사하세요', '클립보드를 읽을 수 없습니다. Ctrl+V로 붙여넣으세요', '클립보드가 비어 있습니다', '전부 이 컴퓨터에서 처리, 원문 업로드 없음', '소프트웨어 업데이트 확인', '최신 버전입니다', '새 버전', '새 버전 다운로드', '업데이트 중…', '버전', '실패했습니다. 다시 시도하세요', 'AI 답변을 붙여넣으면 플레이스홀더가 실제 값으로 돌아옵니다(로컬 전용)', 'AI 답변 붙여넣기…', '매핑 JSON(제거 후 자동 입력, --map-out 파일도 가능)', '원클릭 복원', '{n}건 복원됨', '지난 제거 매핑 사용', '매핑 없음: 먼저 제거하거나 JSON을 붙여넣으세요', '14종 감지', '제거 결과가 여기에 표시됩니다', '먼저 텍스트를 붙여넣거나 입력하세요'],
 'es': ['Ocultador de privacidad', 'Quita datos sensibles en este equipo antes de enviarlos a una IA', 'Limpiar', 'Restaurar', 'Listo — solo pega', 'Pegar en un clic', 'Probar el ejemplo', 'Borrar', 'Pega el texto para la IA; los datos sensibles se detectan al escribir…', 'Sin datos sensibles (revísalo igualmente)', '{n} dato(s) sensible(s) encontrado(s)', 'Contiene datos de alto riesgo (identidad / tarjeta / claves / contraseñas): nunca envíes el original', 'Enmascarar', 'Marcadores (restaurables)', 'Datos falsos', 'Limpiar en un clic', 'Resultado limpio', 'Copiar resultado', 'Copiado — pégalo en tu IA', 'No se pudo copiar; hazlo manualmente', 'No se puede leer el portapapeles; pulsa Ctrl+V en el cuadro', 'El portapapeles está vacío', 'Todo corre en este equipo; el original nunca se sube', 'Buscar actualizaciones', 'Ya está actualizado', 'Nueva versión', 'Descargar actualización', 'Actualizando…', 'Versión', 'Algo falló — inténtalo de nuevo', 'Pega la respuesta de la IA; los marcadores vuelven a ser valores reales (solo local)', 'Pega la respuesta de la IA…', 'JSON de correspondencia (automático tras limpiar, o pega un archivo --map-out)', 'Restaurar en un clic', '{n} elemento(s) restaurado(s)', 'Usar la última correspondencia', 'Aún no hay correspondencia: limpia algo o pega el JSON', 'Detecta 14 tipos', 'El resultado limpio aparecerá aquí', 'Pega o escribe texto primero'],
 'fr': ['Masquage de confidentialité', "Retirez les données sensibles sur cet ordinateur avant l'IA", 'Nettoyer', 'Restaurer', 'Prêt — collez simplement', 'Coller en un clic', "Essayer l'exemple", 'Effacer', "Collez le texte pour l'IA ; les données sensibles sont détectées pendant la saisie…", 'Aucune donnée sensible (vérifiez quand même)', '{n} donnée(s) sensible(s) trouvée(s)', "Données à haut risque (identité / carte / clés / mots de passe) — n'envoyez jamais l'original", 'Masquer', 'Marqueurs (restaurables)', 'Fausses données', 'Nettoyer en un clic', 'Résultat nettoyé', 'Copier le résultat', 'Copié — collez-le dans votre IA', 'Copie impossible ; copiez manuellement', 'Presse-papiers illisible ; cliquez puis Ctrl+V', 'Le presse-papiers est vide', "Tout tourne sur cet ordinateur ; l'original n'est jamais envoyé", 'Rechercher des mises à jour', 'Déjà à jour', 'Nouvelle version', 'Télécharger la mise à jour', 'Mise à jour…', 'Version', 'Échec — réessayez', "Collez la réponse de l'IA ; les marqueurs redeviennent les vraies valeurs (local uniquement)", "Collez la réponse de l'IA…", 'JSON de correspondance (automatique après nettoyage, ou fichier --map-out)', 'Restaurer en un clic', '{n} élément(s) restauré(s)', 'Utiliser la dernière correspondance', "Pas encore de correspondance : nettoyez d'abord ou collez le JSON", 'Détecte 14 types', 'Le résultat nettoyé apparaîtra ici', "Collez ou tapez d'abord du texte"],
 'de': ['Datenschutz-Schwärzer', 'Sensible Daten auf diesem Rechner entfernen, bevor sie an eine KI gehen', 'Bereinigen', 'Wiederherstellen', 'Bereit — einfach einfügen', 'Per Klick einfügen', 'Beispiel testen', 'Leeren', 'Text für die KI einfügen; sensible Daten werden beim Tippen erkannt…', 'Keine sensiblen Daten gefunden (trotzdem prüfen)', '{n} sensible Angabe(n) gefunden', 'Enthält hochriskante Daten (Ausweis / Bankkarte / Keys / Passwörter) — Original nie senden', 'Maskieren', 'Platzhalter (wiederherstellbar)', 'Fakedaten', 'Per Klick bereinigen', 'Bereinigtes Ergebnis', 'Ergebnis kopieren', 'Kopiert — in die KI einfügen', 'Kopieren fehlgeschlagen; manuell kopieren', 'Zwischenablage nicht lesbar; ins Feld klicken und Strg+V', 'Zwischenablage ist leer', 'Alles läuft auf diesem Rechner; Originale werden nie hochgeladen', 'Nach Updates suchen', 'Bereits aktuell', 'Neue Version', 'Update herunterladen', 'Aktualisiert…', 'Version', 'Fehlgeschlagen — bitte erneut versuchen', 'KI-Antwort einfügen; Platzhalter werden wieder echte Werte (nur lokal)', 'KI-Antwort einfügen…', 'Mapping-JSON (nach Bereinigung automatisch, oder --map-out-Datei)', 'Per Klick wiederherstellen', '{n} Angabe(n) wiederhergestellt', 'Letztes Mapping verwenden', 'Noch kein Mapping: erst bereinigen oder JSON einfügen', 'Erkennt 14 Arten', 'Das bereinigte Ergebnis erscheint hier', 'Zuerst Text einfügen oder tippen'],
 'pt': ['Ocultador de privacidade', 'Remova dados sensíveis neste computador antes de enviar à IA', 'Limpar', 'Restaurar', 'Pronto — é só colar', 'Colar em um clique', 'Testar o exemplo', 'Limpar tudo', 'Cole o texto para a IA; dados sensíveis são detectados ao digitar…', 'Nenhum dado sensível (revise mesmo assim)', '{n} dado(s) sensível(is) encontrado(s)', 'Contém dados de alto risco (identidade / cartão / chaves / senhas) — nunca envie o original', 'Mascarar', 'Marcadores (restauráveis)', 'Dados falsos', 'Limpar em um clique', 'Resultado limpo', 'Copiar resultado', 'Copiado — cole na sua IA', 'Falha ao copiar; copie manualmente', 'Não foi possível ler a área de transferência; clique e Ctrl+V', 'Área de transferência vazia', 'Tudo roda neste computador; o original nunca é enviado', 'Verificar atualizações', 'Já está atualizado', 'Nova versão', 'Baixar atualização', 'Atualizando…', 'Versão', 'Algo falhou — tente de novo', 'Cole a resposta da IA; os marcadores voltam a ser valores reais (só local)', 'Cole a resposta da IA…', 'JSON de mapeamento (automático após limpar, ou arquivo --map-out)', 'Restaurar em um clique', '{n} item(ns) restaurado(s)', 'Usar o último mapeamento', 'Sem mapeamento ainda: limpe algo ou cole o JSON', 'Detecta 14 tipos', 'O resultado limpo aparecerá aqui', 'Cole ou digite texto primeiro'],
 'ru': ['Скрыватель личных данных', 'Убирайте чувствительные данные на этом компьютере перед отправкой ИИ', 'Очистить', 'Восстановить', 'Готово — просто вставьте', 'Вставить в один клик', 'Попробовать пример', 'Очистить поле', 'Вставьте текст для ИИ; чувствительные данные находятся при вводе…', 'Чувствительных данных нет (всё равно проверьте)', 'Найдено чувствительных данных: {n}', 'Есть данные высокого риска (удостоверение / карта / ключи / пароли) — оригинал не отправлять', 'Маскирование', 'Заглушки (восстановимые)', 'Фейковые данные', 'Очистить в один клик', 'Результат', 'Копировать результат', 'Скопировано — вставьте в ИИ', 'Не удалось скопировать; скопируйте вручную', 'Буфер обмена недоступен; щёлкните поле и нажмите Ctrl+V', 'Буфер обмена пуст', 'Всё работает на этом компьютере; оригинал никуда не загружается', 'Проверить обновления', 'Уже последняя версия', 'Новая версия', 'Скачать обновление', 'Обновление…', 'Версия', 'Ошибка — попробуйте ещё раз', 'Вставьте ответ ИИ; заглушки снова станут настоящими значениями (только локально)', 'Вставьте ответ ИИ…', 'JSON соответствий (автоматически после очистки или файл --map-out)', 'Восстановить в один клик', 'Восстановлено: {n}', 'Использовать последние соответствия', 'Соответствий нет: сначала очистите текст или вставьте JSON', 'Находит 14 видов', 'Очищенный результат появится здесь', 'Сначала вставьте или введите текст'],
 'ar': ['إخفاء الخصوصية', 'أزل البيانات الحساسة على هذا الحاسوب قبل إرسالها إلى ذكاء اصطناعي', 'تنقية', 'استعادة', 'جاهز — الصق فقط', 'لصق بنقرة واحدة', 'جرّب المثال', 'مسح', 'الصق النص المرسل إلى الذكاء الاصطناعي؛ تُكشف البيانات الحساسة أثناء الكتابة…', 'لا بيانات حساسة (راجع بنفسك رغم ذلك)', 'وُجدت {n} من البيانات الحساسة', 'يحتوي بيانات عالية الخطورة (هوية / بطاقة بنكية / مفاتيح / كلمات مرور) — لا ترسل الأصل أبدًا', 'إخفاء جزئي', 'عناصر نائبة (قابلة للاستعادة)', 'بيانات وهمية', 'تنقية بنقرة واحدة', 'النتيجة المنقّاة', 'نسخ النتيجة', 'تم النسخ — الصقها في الذكاء الاصطناعي', 'فشل النسخ؛ انسخ يدويًا', 'تعذّرت قراءة الحافظة؛ انقر في المربع واضغط Ctrl+V', 'الحافظة فارغة', 'كل شيء يعمل على هذا الحاسوب؛ الأصل لا يُرفع أبدًا', 'التحقق من تحديثات البرنامج', 'أنت على أحدث إصدار', 'إصدار جديد', 'تنزيل التحديث', 'جارٍ التحديث…', 'الإصدار', 'حدث خطأ — حاول مجددًا', 'الصق رد الذكاء الاصطناعي؛ تعود العناصر النائبة قيمًا حقيقية (محليًا فقط)', 'الصق رد الذكاء الاصطناعي…', 'JSON الخريطة (يُملأ تلقائيًا بعد التنقية أو ملف --map-out)', 'استعادة بنقرة واحدة', 'تمت استعادة {n}', 'استخدام خريطة آخر تنقية', 'لا خريطة بعد: نقِّ شيئًا أولًا أو الصق JSON', 'يكشف 14 نوعًا', 'ستظهر النتيجة المنقّاة هنا', 'الصق أو اكتب نصًا أولًا'],
}
UI = {lang: dict(zip(_KEYS, row)) for lang, row in _ROWS.items()}
assert all(len(row) == len(_KEYS) for row in _ROWS.values())

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>隐私脱敏</title>
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{--bg:#fff;--side:#f5f5f7;--text:#1d1d1f;--sub:#86868b;--line:#e8e8ed;
--blue:#0071e3;--link:#0066cc;--pill:#f0f0f5;--hover:#ececf1;--sel:#e3e3ea;
--search:#e8e8ed;--card:#fbfbfd;--green:#248a3d;--amber:#b25000;--red:#d70015}
@media (prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#242426;--text:#f5f5f7;
--sub:#98989f;--line:#38383a;--link:#2997ff;--pill:#3a3a3c;--hover:#323234;
--sel:#3a3a3c;--search:#3a3a3c;--card:#242426}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;background:var(--bg);
color:var(--text);-webkit-font-smoothing:antialiased;font-size:14px}
button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
button:disabled{cursor:default;opacity:.55}
#app{display:flex;height:100vh;overflow:hidden}
#side{width:248px;flex:0 0 248px;background:var(--side);border-inline-end:1px solid var(--line);
padding:18px 14px;display:flex;flex-direction:column;gap:2px;overflow-y:auto}
.brand{display:flex;gap:11px;align-items:center;padding:2px 8px 16px}
.brand .bicon{width:44px;height:44px;border-radius:10px;overflow:hidden;flex:0 0 44px}
.brand .bicon svg{width:100%;height:100%;display:block}
.brand b{font-size:15px;letter-spacing:-.01em;display:block}
.brand span{font-size:11px;color:var(--sub);line-height:1.4;display:block;margin-top:2px}
.nav{display:flex;align-items:center;gap:9px;width:100%;text-align:start;padding:6px 10px;
border-radius:7px;font-size:14px}
.nav:hover{background:var(--hover)} .nav.on{background:var(--sel);font-weight:600}
.sidehead{font-size:11px;font-weight:600;color:var(--sub);padding:16px 10px 5px}
.sideinfo{padding:4px 10px;font-size:12px;color:var(--sub);line-height:1.7;word-break:break-all}
.sideinfo b{color:var(--text);font-weight:600}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--amber);margin-inline-end:6px}
.dot.ok{background:var(--green)}
#side .spacer{flex:1}
#lang{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
border-radius:8px;padding:6px 8px;font-size:13px;outline:0}
.sidefoot{font-size:11px;color:var(--sub);padding:10px 10px 0;line-height:1.5}
.sidebtn{display:block;width:100%;text-align:start;padding:6px 10px;border-radius:7px;
font-size:13px;color:var(--link)}
.sidebtn:hover{background:var(--hover)} .sidebtn:disabled{color:var(--sub)}
#main{flex:1;overflow-y:auto;display:flex;flex-direction:column}
.page{max-width:980px;width:100%;margin:0 auto;padding:36px 44px 64px;animation:fade .18s ease}
@keyframes fade{from{opacity:0}to{opacity:1}}
h1{font-size:32px;font-weight:700;letter-spacing:-.02em}
.lede{color:var(--sub);font-size:15px;margin-top:6px;line-height:1.55}
section{margin-top:30px}
.sec-head{border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:6px;
display:flex;align-items:baseline;gap:12px}
.sec-head h2{font-size:21px;font-weight:700;letter-spacing:-.01em}
.sec-head .hint{color:var(--sub);font-size:12px}
.banner{display:none;background:var(--pill);border-radius:12px;padding:12px 16px;
margin-top:20px;font-size:13px;align-items:center;gap:12px}
.banner.show{display:flex} .banner b{flex:1}
.note{color:var(--sub);font-size:13px;padding:26px 2px;text-align:center;line-height:1.6}
.get{flex:0 0 auto;background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
border-radius:999px;padding:6px 20px;min-width:78px}
.get:hover{background:var(--hover)} .get:disabled{color:var(--sub)}
.get.big{background:var(--blue);color:#fff;padding:9px 32px;font-size:14px}
.get.big:hover{opacity:.88}
.ghost{border:1px solid var(--line);border-radius:999px;padding:7px 18px;font-size:13px;font-weight:500}
.ghost:hover{background:var(--hover)}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.tab{padding:6px 15px;border-radius:999px;background:var(--pill);font-size:13px;font-weight:500}
.tab.on{background:var(--text);color:var(--bg)}
.actions{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:16px}
textarea{width:100%;border:1px solid var(--line);background:var(--card);color:var(--text);
border-radius:12px;padding:14px;font:inherit;font-size:14px;line-height:1.6;outline:0;resize:vertical}
textarea:focus{border-color:var(--blue)}
input[type=text],input[type=number],select.f{border:1px solid var(--line);background:var(--card);
color:var(--text);border-radius:9px;padding:9px 12px;font:inherit;font-size:14px;outline:0;width:100%}
input:focus,select.f:focus{border-color:var(--blue)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.chip{background:var(--pill);border-radius:999px;padding:5px 13px;font-size:12.5px;font-weight:500}
.chip b{font-weight:700}
.chip.high{color:var(--red)} .chip.medium{color:var(--amber)} .chip.low{color:var(--sub)}
.status{margin-top:14px;font-size:13.5px;line-height:1.6}
.status .ok{color:var(--green);font-weight:600}
.status .warn{color:var(--amber);font-weight:600}
.status .bad{color:var(--red);font-weight:600}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:24px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}
.card .k{font-size:12px;color:var(--sub);font-weight:600}
.card .v{font-size:30px;font-weight:700;letter-spacing:-.02em;margin-top:4px}
.card .s{font-size:12px;color:var(--sub);margin-top:4px}
.row{display:flex;align-items:center;gap:14px;padding:12px 2px;border-bottom:1px solid var(--line);width:100%}
.row .rmid{flex:1;min-width:0}
.rname{font-size:14.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rmeta{font-size:12.5px;color:var(--sub);margin-top:2px;line-height:1.5}
.rval{font-weight:700;font-size:14.5px}
.bar{height:6px;background:var(--pill);border-radius:99px;overflow:hidden;margin-top:8px}
.bar i{display:block;height:100%;background:var(--blue);border-radius:99px}
.bar i.warn{background:var(--amber)} .bar i.over{background:var(--red)}
.form{display:grid;grid-template-columns:1fr 1fr;gap:14px 18px;margin-top:20px;max-width:720px}
.form label{font-size:12px;font-weight:600;color:var(--sub);display:block;margin-bottom:6px}
#toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,16px);
background:rgba(29,29,31,.92);color:#fff;font-size:13px;padding:10px 18px;border-radius:999px;
opacity:0;pointer-events:none;transition:.22s;max-width:82vw;text-align:center;z-index:30}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:820px){#side{display:none}.page{padding:24px 20px 48px}
.cards,.form{grid-template-columns:1fr}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="brand"><div class="bicon">__ICON_SVG__</div>
      <div><b id="btitle"></b><span id="bsub"></span></div></div>
    <div id="nav"></div>
    <div class="sideinfo" id="sideinfo"></div>
    <button class="sidebtn" id="updsw"></button>
    <div class="spacer"></div>
    <select id="lang" aria-label="language"></select>
    <div class="sidefoot" id="sidefoot"></div>
  </aside>
  <main id="main"></main>
</div>
<div id="toast"></div>
<script>
const UI = __UI_JSON__;
const LANG_NAMES = {"zh-CN":"简体中文","en":"English","ja":"日本語","ko":"한국어",
"es":"Español","fr":"Français","de":"Deutsch","pt":"Português","ru":"Русский","ar":"العربية"};
let lang = localStorage.getItem("__LS_KEY__") || "__DEFAULT_LANG__";
if (!UI[lang]) lang = "zh-CN";
let state = null, updateInfo = null, autoChecked = false;
const $ = s => document.querySelector(s);
const ui = () => UI[lang];
const esc = s => String(s ?? "").replace(/[&<>\"']/g, c =>
  ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("show"),3400); }
async function api(path, body){
  const r = await fetch(path, body ? {method:"POST",
    headers:{"Content-Type":"application/json"}, body:JSON.stringify(body)} : {});
  const data = await r.json().catch(()=>({}));
  if (!r.ok) throw new Error(data.error || r.status);
  return data;
}
function bannerHTML(){
  const u = ui();
  return updateInfo && updateInfo.update
    ? `<div class="banner show"><b>${esc(u.new_version)} ${esc(updateInfo.latest)}</b>
       <button class="get" id="dlupd">${esc(u.download_update)}</button></div>` : "";
}
function bindBanner(){
  const dl = $("#dlupd"); if (!dl) return;
  dl.onclick = async ()=>{ dl.disabled = true; dl.textContent = ui().updating;
    try{ const r = await api("/api/download-update", {}); toast(r.path || ui().up_to_date); }
    catch(e){ toast(String(e.message||e)); }
    dl.disabled = false; dl.textContent = ui().download_update; };
}
async function autoUpdate(){
  try{ updateInfo = await api("/api/check-update", {});
    if (updateInfo.update) render();
  }catch(e){ /* offline: stay quiet, app keeps working */ }
}
function renderSideCommon(navHTML, infoHTML){
  const u = ui();
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = u.title;
  $("#btitle").textContent = u.title; $("#bsub").textContent = u.sub;
  $("#nav").innerHTML = navHTML;
  $("#sideinfo").innerHTML = infoHTML;
  const us = $("#updsw"); us.textContent = "↓ " + u.check_update;
  us.onclick = async ()=>{ us.disabled = true; us.textContent = u.updating;
    try{ updateInfo = await api("/api/check-update", {});
      if (updateInfo.update){ render(); toast(u.new_version + " " + updateInfo.latest); }
      else toast(updateInfo.error || u.up_to_date);
    }catch(e){ toast(String(e.message||e)); }
    us.disabled = false; renderSide(); };
  const sel = $("#lang");
  sel.innerHTML = Object.keys(UI).map(l =>
    `<option value="${l}" ${l===lang?"selected":""}>${LANG_NAMES[l]}</option>`).join("");
  sel.onchange = ()=>{ lang=sel.value; localStorage.setItem("__LS_KEY__",lang); load(); };
  $("#sidefoot").textContent = u.privacy;
}
setInterval(()=>fetch("/__ping").catch(()=>{}), 5000);


let view = "scrub", mode = "placeholder", lastMapping = null;
let inputText = "", resultText = "", detectInfo = null, replyText = "", mappingText = "";
async function load(){
  state = await api("/api/state?lang=" + encodeURIComponent(lang));
  renderSide(); render();
  if (!autoChecked){ autoChecked = true; autoUpdate(); }
  if (new URLSearchParams(location.search).get("demo") && !inputText){
    inputText = state.sample; await runScrub(); }
}
function renderSide(){
  const u = ui();
  const nav = [["scrub","◎"],["restore","↩"]].map(([k,ic]) =>
    `<button class="nav ${view===k?"on":""}" data-nav="${k}"><span>${ic}</span>${esc(u["nav_"+k])}</button>`).join("");
  const cats = state ? state.categories.map(c=>esc(c.label)).join(" · ") : "";
  const info = `<span class="dot ok"></span><b>${esc(u.ready)}</b><br>` +
    `<div class="sidehead" style="padding-inline:0">${esc(u.cats_head)}</div>${cats}` +
    (state ? `<br>${esc(u.version_label)} ${esc(state.version)}` : "");
  renderSideCommon(nav, info);
  document.querySelectorAll("[data-nav]").forEach(b=>b.onclick=()=>{
    view = b.dataset.nav; renderSide(); render(); });
}
function chipsHTML(info){
  if (!info || !info.counts.length) return "";
  return `<div class="chips">` + info.counts.map(c =>
    `<span class="chip ${esc(c.risk)}">${esc(c.label)} <b>×${c.count}</b></span>`).join("") + `</div>`;
}
function statusHTML(info){
  const u = ui();
  if (!info) return "";
  if (!info.total) return `<div class="status"><span class="ok">${esc(u.found_none)}</span></div>`;
  return `<div class="status"><span class="${info.has_high?"bad":"warn"}">` +
    esc(u.found_n.replace("{n}", info.total)) + `</span>` +
    (info.has_high ? `<br><span class="bad">${esc(u.high_warn)}</span>` : "") + `</div>`;
}
let detectTimer = null;
function scheduleDetect(){
  clearTimeout(detectTimer);
  detectTimer = setTimeout(async ()=>{
    try{ detectInfo = await api("/api/detect", {text: inputText, lang});
      const el = $("#detectbox"); if (el) el.innerHTML = statusHTML(detectInfo) + chipsHTML(detectInfo);
    }catch(e){ /* keep typing; scrub will surface errors */ }
  }, 350);
}
async function runScrub(){
  const u = ui();
  if (!inputText.trim()){ toast(u.empty_input); return; }
  try{
    const r = await api("/api/scrub", {text: inputText, mode, lang});
    resultText = r.text; detectInfo = r;
    if (r.mapping && Object.keys(r.mapping).length){
      lastMapping = r.mapping; mappingText = JSON.stringify(r.mapping, null, 1); }
    render();
  }catch(e){ toast(u.failed + ": " + String(e.message||e)); }
}
function render(){
  const u = ui(), main = $("#main");
  if (!state){ main.innerHTML = `<div class="page"><div class="note">…</div></div>`; return; }
  if (view === "restore") return renderRestore(main);
  main.innerHTML = `<div class="page">
    <h1>${esc(u.title)}</h1>${bannerHTML()}
    <div class="lede">${esc(u.sub)} · ${esc(u.privacy)}</div>
    <div class="actions">
      <button class="get big" id="paste">${esc(u.paste_clip)}</button>
      <button class="ghost" id="sample">${esc(u.try_sample)}</button>
      <button class="ghost" id="clear">${esc(u.clear)}</button>
    </div>
    <section><textarea id="input" rows="7" placeholder="${esc(u.input_ph)}">${esc(inputText)}</textarea>
    <div id="detectbox">${statusHTML(detectInfo)}${chipsHTML(detectInfo)}</div></section>
    <div class="tabs">${[["mask",u.mode_mask],["placeholder",u.mode_ph],["fake",u.mode_fake]]
      .map(([k,label])=>`<button class="tab ${mode===k?"on":""}" data-mode="${k}">${esc(label)}</button>`).join("")}
    </div>
    <div class="actions"><button class="get big" id="scrub">${esc(u.scrub_btn)}</button></div>
    <section><div class="sec-head"><h2>${esc(u.result)}</h2></div>
      <textarea id="result" rows="7" readonly placeholder="${esc(u.result_ph)}">${esc(resultText)}</textarea>
      <div class="actions"><button class="get big" id="copy">${esc(u.copy)}</button></div>
    </section></div>`;
  bindBanner();
  const input = $("#input");
  input.oninput = ()=>{ inputText = input.value; scheduleDetect(); };
  $("#paste").onclick = async ()=>{
    try{
      const text = await navigator.clipboard.readText();
      if (!text){ toast(u.clip_empty); return; }
      inputText = text; render(); scheduleDetect();
    }catch(e){ toast(u.paste_failed); input.focus(); }
  };
  $("#sample").onclick = ()=>{ inputText = state.sample; render(); runScrub(); };
  $("#clear").onclick = ()=>{ inputText = ""; resultText = ""; detectInfo = null; render(); };
  document.querySelectorAll("[data-mode]").forEach(b=>b.onclick=()=>{
    mode = b.dataset.mode; render(); if (inputText.trim()) runScrub(); });
  $("#scrub").onclick = runScrub;
  $("#copy").onclick = async ()=>{
    if (!resultText){ toast(u.empty_input); return; }
    try{ await navigator.clipboard.writeText(resultText); toast(u.copied); }
    catch(e){ const r = $("#result"); r.select();
      try{ document.execCommand("copy"); toast(u.copied); }
      catch(_){ toast(u.copy_failed); } }
  };
}
function renderRestore(main){
  const u = ui();
  main.innerHTML = `<div class="page">
    <h1>${esc(u.nav_restore)}</h1>${bannerHTML()}
    <div class="lede">${esc(u.restore_sub)}</div>
    <section><textarea id="reply" rows="6" placeholder="${esc(u.reply_ph)}">${esc(replyText)}</textarea></section>
    <section><textarea id="mapping" rows="5" placeholder="${esc(u.mapping_ph)}">${esc(mappingText)}</textarea>
    <div class="actions">
      <button class="get big" id="restore">${esc(u.restore_btn)}</button>
      <button class="ghost" id="uselast">${esc(u.use_last)}</button>
    </div><div class="status" id="restorestatus"></div></section></div>`;
  bindBanner();
  $("#reply").oninput = e=>replyText = e.target.value;
  $("#mapping").oninput = e=>mappingText = e.target.value;
  $("#uselast").onclick = ()=>{
    if (!lastMapping){ toast(u.no_mapping); return; }
    mappingText = JSON.stringify(lastMapping, null, 1); render(); };
  $("#restore").onclick = async ()=>{
    let mapping = lastMapping;
    if (mappingText.trim()){
      try{ mapping = JSON.parse(mappingText); }
      catch(e){ toast(u.failed + ": JSON"); return; } }
    if (!mapping || !Object.keys(mapping).length){ toast(u.no_mapping); return; }
    try{
      const r = await api("/api/restore", {text: replyText, mapping});
      replyText = r.text; render();
      $("#restorestatus").innerHTML =
        `<span class="ok">${esc(u.restored_n.replace("{n}", r.restored))}</span>`;
    }catch(e){ toast(u.failed + ": " + String(e.message||e)); }
  };
}
load().catch(e=>{ $("#main").innerHTML =
  `<div class="page"><div class="note">${esc(String(e))}</div></div>`; });

</script>
</body>
</html>
"""
