<?xml version='1.0' encoding='utf-8'?>
<TS version="2.1">
  <context>
    <name>AboutWidget</name>
    <message>
        <location filename="..\extract_text_gui.py" line="961" />
        <source>Turns a GitHub repository — or a web page saved with Ctrl + S in Chrome — into a single clean .txt report for an AI agent. It walks the folder recursively, extracts text files, lists binaries by name only, and lets you exclude folders or filter by extension, exact file name and development files.</source>
        <translation>GitHub リポジトリ、または Chrome で Ctrl + S して保存したウェブページを、AI エージェント向けの 1 つのクリーンな .txt レポートに変換します。フォルダーを再帰的にたどってテキストファイルを抽出し、バイナリファイルは名前だけを列挙します。フォルダーの除外や、拡張子・正確なファイル名・開発用ファイルによるフィルタリングもできます。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="971" />
        <source>Copyright:</source>
        <translation>著作権:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="973" />
        <source>Email:</source>
        <translation>メール:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="976" />
        <source>License:</source>
        <translation>ライセンス:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="978" />
        <source>Website:</source>
        <translation>ウェブサイト:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="981" />
        <source>Technologies used:</source>
        <translation>使用技術:</translation>
    </message>
</context><context>
    <name>ExtractionWorker</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1214" />
        <source>[cannot read this folder]</source>
        <translation>[このフォルダを読み取れません]</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1238" />
        <source>… (listing truncated)</source>
        <translation>…（リスト省略）</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1249" />
        <source>Extraction failed: {error}</source>
        <translation>抽出に失敗しました: {error}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1256" />
        <source>The input folder does not exist: {path}</source>
        <translation>入力フォルダが存在しません: {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1304" />
        <source>[tree folder — contents not extracted] {path}</source>
        <translation>[ツリーフォルダ — 内容は抽出されません] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1310" />
        <source>[excluded directory] {path}</source>
        <translation>[除外ディレクトリ] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1317" />
        <source>[skipped, development folder] {path}</source>
        <translation>[スキップ: 開発用フォルダー] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1336" />
        <source>[excluded] {path}</source>
        <translation>[除外済み] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1341" />
        <source>[skipped, development file] {path}</source>
        <translation>[スキップ: 開発用ファイル] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1350" />
        <source>[ignored by extension filter] {path}</source>
        <translation>[拡張子フィルターにより無視] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1358" />
        <source>[mentioned only] {path}</source>
        <translation>[パスのみ記載] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1371" />
        <source>[text] {path}</source>
        <translation>[テキスト] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1380" />
        <source>[error] {path}: {error}</source>
        <translation>[エラー] {path}: {error}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1388" />
        <source>[skipped, not text] {path}</source>
        <translation>[スキップ, テキストではありません] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1400" />
        <source>Extraction cancelled. The partial report was kept at {path}</source>
        <translation>抽出がキャンセルされました。部分レポートは {path} に保存されました。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1409" />
        <source>Extraction completed: {text} text files, {binary} non-text/skipped, {excluded} excluded. Report saved to {path}</source>
        <translation>抽出が完了: {text} テキストファイル, {binary} テキスト以外/スキップ, {excluded} 除外. レポートを {path} に保存しました。</translation>
    </message>
</context><context>
    <name>MainWindow</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1569" />
        <source>Extraction</source>
        <translation>抽出</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1570" />
        <source>Exclusions</source>
        <translation>除外</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1572" />
        <source>Extension filter</source>
        <translation>拡張子フィルター</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1575" />
        <source>Development files</source>
        <translation>開発用ファイル</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1578" />
        <source>Ready</source>
        <translation>準備完了</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1584" />
        <source>Source and destination</source>
        <translation>コピー元とコピー先</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1593" />
        <source>Folder to analyze</source>
        <translation>解析対象フォルダ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1594" />
        <source>&amp;Input folder:</source>
        <translation>&amp;入力フォルダ:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1875" />
        <location filename="..\extract_text_gui.py" line="1653" />
        <location filename="..\extract_text_gui.py" line="1621" />
        <location filename="..\extract_text_gui.py" line="1608" />
        <location filename="..\extract_text_gui.py" line="1596" />
        <source>Browse…</source>
        <translation>参照…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1605" />
        <source>Folder for the report</source>
        <translation>レポート保存フォルダ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1606" />
        <source>&amp;Output folder:</source>
        <translation>&amp;出力フォルダ:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1617" />
        <source>Report file name, e.g. page_src.txt</source>
        <translation>出力ファイル名, 例. page_src.txt</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1619" />
        <source>Output &amp;file:</source>
        <translation>出力&amp;ファイル:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1631" />
        <source>Source and destination tree</source>
        <translation>コピー元とコピー先のツリー</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1634" />
        <source>The contents of these folders are written at the beginning of the output file, like the tree command (names only), and the files inside them are not extracted.</source>
        <translation>これらのフォルダの内容は出力ファイルの先頭に書き込まれます（treeコマンド、名前のみ）、フォルダ内のファイルは抽出されません。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1648" />
        <source>Input folder {n}:</source>
        <translation>入力フォルダ {n}:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1651" />
        <source>Folder to list</source>
        <translation>リスト対象フォルダ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1667" />
        <source>Extract text</source>
        <translation>テキストを抽出</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1669" />
        <source>Cancel</source>
        <translation>キャンセル</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1682" />
        <source>Log:</source>
        <translation>ログ:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1684" />
        <source>Clear log</source>
        <translation>ログをクリア</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1692" />
        <source>The execution log will be shown here.</source>
        <translation>実行ログはここに表示されます。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1712" />
        <source>Decide what happens to files by extension or by exact file name. These rules apply to the whole input folder.</source>
        <translation>拡張子または正確なファイル名でファイルの扱いを決めます。これらの規則は入力フォルダー全体に適用されます。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1721" />
        <source>File extension filter</source>
        <translation>ファイル拡張子フィルター</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1725" />
        <source>Rules are matched by extension or by exact file name. “Mention only” writes the path without extracting the code (useful for .svg icons, source maps or lock files); “Ignore completely” leaves the file out of the report. These rules override the built-in binary detection.</source>
        <translation>規則は拡張子または正確なファイル名で照合されます。「パスのみ記載」はコードを抽出せずにパスだけを書き出します（.svg アイコン、ソースマップ、ロックファイルに便利です）。「完全に無視」はファイルをレポートから除外します。これらの規則は組み込みのバイナリ検出より優先されます。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1737" />
        <source>Examples: .svg → Mention only · .map → Ignore completely · package-lock.json → Mention only</source>
        <translation>例: .svg → パスのみ記載 · .map → 完全に無視 · package-lock.json → パスのみ記載</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1747" />
        <source>Extension or file</source>
        <translation>拡張子またはファイル</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1747" />
        <source>Action</source>
        <translation>操作</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1771" />
        <source>Add rule</source>
        <translation>規則を追加</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1773" />
        <source>Add an empty rule and type an extension or file name</source>
        <translation>空の規則を追加し、拡張子またはファイル名を入力します</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1779" />
        <source>Add common rules</source>
        <translation>一般的な規則を追加</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1782" />
        <source>Add common web and repository rules without changing the rules that are already listed</source>
        <translation>既存の規則を変更せずに、Web とリポジトリの一般的な規則を追加します</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2117" />
        <location filename="..\extract_text_gui.py" line="1792" />
        <source>Remove selected</source>
        <translation>選択した項目を削除</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1798" />
        <source>Clear all rules</source>
        <translation>すべての規則を削除</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1821" />
        <source>Select up to {count} files or directories to exclude from the extraction. When a directory is excluded, everything inside it is skipped. Empty selectors are ignored.</source>
        <translation>抽出から除外するファイルまたはディレクトリを最大 {count} 個選択してください。ディレクトリを除外すると、その中のすべてがスキップされます。空のセレクタは無視されます。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1833" />
        <source>Show hidden files and folders</source>
        <translation>隠しファイルとフォルダを表示</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1836" />
        <source>Reveal entries such as .git so they can be excluded</source>
        <translation>.gitなどのエントリを表示して除外できるようにする</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1847" />
        <source>Add multiple folders…</source>
        <translation>複数のフォルダを追加…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1849" />
        <source>Select several folders at once and fill the exclusion selectors automatically</source>
        <translation>複数のフォルダを一度に選択し、除外セレクタを自動的に入力</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1859" />
        <source>Files and directories to exclude</source>
        <translation>除外するファイルとディレクトリ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1872" />
        <source>Not selected</source>
        <translation>未選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1873" />
        <source>Path that will be skipped in the extraction</source>
        <translation>抽出でスキップされるパス</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1877" />
        <source>Exclude a directory…</source>
        <translation>ディレクトリを除外…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1878" />
        <source>Exclude a file…</source>
        <translation>ファイルを除外…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1887" />
        <source>Clear</source>
        <translation>クリア</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1904" />
        <source>Clear All</source>
        <translation>すべてクリア</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1906" />
        <source>Clear all selectors at once</source>
        <translation>すべてのセレクタを一度にクリア</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1936" />
        <source>Extension starting with a dot (.svg) or exact file name (package-lock.json)</source>
        <translation>ドットで始まる拡張子 (.svg) または正確なファイル名 (package-lock.json)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1946" />
        <source>Extract content</source>
        <translation>内容を抽出</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1947" />
        <source>Mention only (path)</source>
        <translation>パスのみ記載</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1948" />
        <source>Ignore completely</source>
        <translation>完全に無視</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1952" />
        <source>What to do with matching files</source>
        <translation>一致したファイルの処理方法</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2021" />
        <source>Folders and files that belong to a repository's tooling rather than to the project itself. They are matched by name, so nothing has to be selected by hand, and they are skipped wherever they appear in the tree.</source>
        <translation>リポジトリのツール類に属し、プロジェクト本体には含まれないフォルダーとファイルです。名前で判定するため手動で選択する必要はなく、ツリー内のどこにあってもスキップされます。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2032" />
        <source>Skip development files and folders</source>
        <translation>開発用ファイルとフォルダーをスキップ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2035" />
        <source>When checked, the names below are left out of the report. Uncheck it to extract everything again.</source>
        <translation>チェックすると、下の名前はレポートから除外されます。チェックを外すと再びすべて抽出します。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2048" />
        <source>Folders and files to skip</source>
        <translation>スキップするフォルダーとファイル</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2052" />
        <source>Each entry is skipped together with everything inside it. The directory tree of the report is still written; only the content of these entries is left out.</source>
        <translation>各項目はその中身ごとスキップされます。レポートのディレクトリツリーはそのまま出力され、これらの項目の内容だけが除外されます。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2062" />
        <source>Tests are excluded by default. Uncheck the option above only when you want the AI to see expected behaviour, a failing test, or the project's test conventions.</source>
        <translation>テストは既定では除外されます。AI に期待される動作、失敗したテスト、プロジェクトのテスト規約を見せたい場合のみ、上のオプションのチェックを外してください。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2073" />
        <source>Name</source>
        <translation>名前</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2073" />
        <source>Kind</source>
        <translation>種類</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2097" />
        <source>Add entry</source>
        <translation>項目を追加</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2099" />
        <source>Add an empty entry and type a folder or file name</source>
        <translation>空の項目を追加し、フォルダー名またはファイル名を入力します</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2105" />
        <source>Restore default list</source>
        <translation>既定のリストに戻す</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2108" />
        <source>Replace the list with the default development entries</source>
        <translation>リストを既定の開発用項目に置き換えます</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2123" />
        <source>Clear all</source>
        <translation>すべてクリア</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2153" />
        <source>Folder or file name, matched where it appears in the tree (.git, .venv, LICENSE, debian/copyright)</source>
        <translation>フォルダー名またはファイル名。ツリー内のどこでも一致します (.git, .venv, LICENSE, debian/copyright)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2162" />
        <source>Folder</source>
        <translation>フォルダー</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2163" />
        <source>File</source>
        <translation>ファイル</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2166" />
        <source>Whether the name is a folder or a file</source>
        <translation>名前がフォルダーかファイルかを指定します</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2275" />
        <source>Select directory to exclude</source>
        <translation>除外するディレクトリを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2279" />
        <source>Select file to exclude</source>
        <translation>除外するファイルを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2281" />
        <source>All files (*)</source>
        <translation>すべてのファイル (*)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2299" />
        <source>Select folders to exclude</source>
        <translation>除外するフォルダを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2374" />
        <source>Selectors full</source>
        <translation>セレクタがいっぱいです</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2375" />
        <source>{missing} of the {selected} selected folders could not be added: all {total} selectors are in use.</source>
        <translation>{selected}個の選択フォルダのうち{missing}個を追加できませんでした: すべての{total}セレクタが使用中です。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2398" />
        <source>{used} of {total} selectors in use</source>
        <translation>{used}/{total} セレクタ使用中</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2416" />
        <source>&amp;File</source>
        <translation>&amp;ファイル</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2417" />
        <source>&amp;Quit</source>
        <translation>&amp;終了</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2423" />
        <source>&amp;View</source>
        <translation>&amp;表示</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2424" />
        <source>&amp;Theme</source>
        <translation>&amp;テーマ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2426" />
        <source>&amp;Light</source>
        <translation>&amp;ライト</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2427" />
        <source>&amp;Dark</source>
        <translation>&amp;ダーク</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2438" />
        <source>&amp;Help</source>
        <translation>&amp;ヘルプ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2440" />
        <source>&amp;About {name}…</source>
        <translation>&amp;{name} について…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2460" />
        <source>About {name}</source>
        <translation>{name} について</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2475" />
        <source>Select input folder</source>
        <translation>入力フォルダーを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2483" />
        <source>Select output folder</source>
        <translation>出力フォルダーを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2493" />
        <source>Select output file</source>
        <translation>出力ファイルを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2495" />
        <source>Text files (*.txt);;All files (*)</source>
        <translation>テキストファイル (*.txt);;すべてのファイル (*)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2526" />
        <source>Select folder to list</source>
        <translation>リスト対象フォルダを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2579" />
        <source>Quick setup applied: input folder {folder}</source>
        <translation>クイックセットアップが適用されました: 入力フォルダ {folder}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2606" />
        <source>Invalid input folder</source>
        <translation>無効な入力フォルダ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2607" />
        <source>The input folder does not exist:
{path}</source>
        <translation>入力フォルダが存在しません:
{path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2617" />
        <source>Missing output folder</source>
        <translation>出力フォルダが不足しています</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2618" />
        <source>Please choose an output folder for the report.</source>
        <translation>レポートの出力フォルダを選択してください。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2626" />
        <source>Missing output file</source>
        <translation>出力ファイルが不足しています</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2627" />
        <source>Please enter an output file name.</source>
        <translation>出力ファイル名を入力してください。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2640" />
        <source>Output inside the input folder</source>
        <translation>出力先が入力フォルダー内にあります</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2641" />
        <source>The report cannot be saved inside the input folder:
{path}

Choose an output folder outside the input folder so that the files being analyzed are never overwritten.</source>
        <translation>レポートを入力フォルダー内に保存することはできません:
{path}

解析対象のファイルが上書きされないよう、入力フォルダーの外に出力フォルダーを選択してください。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2651" />
        <source>Extraction started: {source} → {target}</source>
        <translation>抽出開始: {source} → {target}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2655" />
        <source>Extracting…</source>
        <translation>抽出中…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2682" />
        <source>Cancelling…</source>
        <translation>キャンセル中…</translation>
    </message>
</context><context>
    <name>QuickSetupDialog</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1068" />
        <location filename="..\extract_text_gui.py" line="1001" />
        <source>Quick setup</source>
        <translation>クイックセットアップ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1007" />
        <source>The program was opened from a new location:</source>
        <translation>プログラムが新しい場所から開かれました:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1017" />
        <source>Select the input folder among the folders of this location. The output file will be named &lt;folder&gt;_src.txt and the output folder will be this location itself.</source>
        <translation>この場所のフォルダから入力フォルダを選択してください。出力ファイル名は &lt;folder&gt;_src.txt で、出力フォルダはこの場所自体です。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1029" />
        <source>Input folder: not selected</source>
        <translation>入力フォルダ: 未選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1030" />
        <source>Select input folder…</source>
        <translation>入力フォルダを選択…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1041" />
        <source>Apply</source>
        <translation>適用</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1044" />
        <source>Cancel</source>
        <translation>キャンセル</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1059" />
        <source>Select input folder</source>
        <translation>入力フォルダーを選択</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1069" />
        <source>Select the input folder first, or cancel the setup.</source>
        <translation>まず入力フォルダを選択するか、セットアップをキャンセルしてください。</translation>
    </message>
</context></TS>