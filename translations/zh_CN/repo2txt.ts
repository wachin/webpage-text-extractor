<?xml version='1.0' encoding='utf-8'?>
<TS version="2.1">
  <context>
    <name>AboutWidget</name>
    <message>
        <location filename="..\extract_text_gui.py" line="886" />
        <source>Turns a GitHub repository — or a web page saved with Ctrl + S in Chrome — into a single clean .txt report for an AI agent. It walks the folder recursively, extracts text files, lists binaries by name only, and lets you exclude folders or filter by extension, exact file name and development files.</source>
        <translation>将 GitHub 仓库（或用 Ctrl + S 在 Chrome 中保存的网页）转换为一个干净的 .txt 报告，供 AI 代理使用。它会递归遍历文件夹、提取文本文件、仅按名称列出二进制文件，并允许排除文件夹或按扩展名、精确文件名和开发文件进行过滤。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="896" />
        <source>Copyright:</source>
        <translation>版权:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="898" />
        <source>Email:</source>
        <translation>电子邮件:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="901" />
        <source>License:</source>
        <translation>许可证:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="903" />
        <source>Website:</source>
        <translation>网站:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="906" />
        <source>Technologies used:</source>
        <translation>使用的技术:</translation>
    </message>
</context><context>
    <name>ExtractionWorker</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1132" />
        <source>[cannot read this folder]</source>
        <translation>[无法读取此文件夹]</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1156" />
        <source>… (listing truncated)</source>
        <translation>…（列表已截断）</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1167" />
        <source>Extraction failed: {error}</source>
        <translation>提取失败: {error}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1174" />
        <source>The input folder does not exist: {path}</source>
        <translation>输入文件夹不存在: {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1222" />
        <source>[tree folder — contents not extracted] {path}</source>
        <translation>[树文件夹 — 内容未提取] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1228" />
        <source>[excluded directory] {path}</source>
        <translation>[排除的目录] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1235" />
        <source>[skipped, development folder] {path}</source>
        <translation>[已跳过，开发文件夹] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1254" />
        <source>[excluded] {path}</source>
        <translation>[已排除] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1259" />
        <source>[skipped, development file] {path}</source>
        <translation>[已跳过，开发文件] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1268" />
        <source>[ignored by extension filter] {path}</source>
        <translation>[已被扩展名过滤器忽略] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1276" />
        <source>[mentioned only] {path}</source>
        <translation>[仅列出路径] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1289" />
        <source>[text] {path}</source>
        <translation>[文本] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1298" />
        <source>[error] {path}: {error}</source>
        <translation>[错误] {path}: {error}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1306" />
        <source>[skipped, not text] {path}</source>
        <translation>[跳过，不是文本] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1318" />
        <source>Extraction cancelled. The partial report was kept at {path}</source>
        <translation>提取已取消。部分报告已保存在 {path}。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1327" />
        <source>Extraction completed: {text} text files, {binary} non-text/skipped, {excluded} excluded. Report saved to {path}</source>
        <translation>提取完成: {text} 个文本文件, {binary} 个非文本/跳过, {excluded} 个排除。报告已保存到 {path}。</translation>
    </message>
</context><context>
    <name>MainWindow</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1486" />
        <source>Extraction</source>
        <translation>提取</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1487" />
        <source>Exclusions</source>
        <translation>排除项</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1489" />
        <source>Extension filter</source>
        <translation>扩展名过滤器</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1492" />
        <source>Development files</source>
        <translation>开发文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1495" />
        <source>Ready</source>
        <translation>就绪</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1501" />
        <source>Source and destination</source>
        <translation>源和目标</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1510" />
        <source>Folder to analyze</source>
        <translation>要分析的文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1511" />
        <source>&amp;Input folder:</source>
        <translation>&amp;输入文件夹:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1792" />
        <location filename="..\extract_text_gui.py" line="1570" />
        <location filename="..\extract_text_gui.py" line="1538" />
        <location filename="..\extract_text_gui.py" line="1525" />
        <location filename="..\extract_text_gui.py" line="1513" />
        <source>Browse…</source>
        <translation>浏览…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1522" />
        <source>Folder for the report</source>
        <translation>报告文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1523" />
        <source>&amp;Output folder:</source>
        <translation>&amp;输出文件夹:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1534" />
        <source>Report file name, e.g. page_src.txt</source>
        <translation>输出文件名, 例如 page_src.txt</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1536" />
        <source>Output &amp;file:</source>
        <translation>输出&amp;文件:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1548" />
        <source>Source and destination tree</source>
        <translation>源和目标树</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1551" />
        <source>The contents of these folders are written at the beginning of the output file, like the tree command (names only), and the files inside them are not extracted.</source>
        <translation>这些文件夹的内容会写入输出文件的开头，类似 tree 命令（仅名称），其中的文件不会被提取。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1565" />
        <source>Input folder {n}:</source>
        <translation>输入文件夹 {n}:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1568" />
        <source>Folder to list</source>
        <translation>要列出的文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1584" />
        <source>Extract text</source>
        <translation>提取文本</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1586" />
        <source>Cancel</source>
        <translation>取消</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1599" />
        <source>Log:</source>
        <translation>日志:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1601" />
        <source>Clear log</source>
        <translation>清除日志</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1609" />
        <source>The execution log will be shown here.</source>
        <translation>执行日志将显示在此处。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1629" />
        <source>Decide what happens to files by extension or by exact file name. These rules apply to the whole input folder.</source>
        <translation>按扩展名或精确文件名决定文件的处理方式。这些规则适用于整个输入文件夹。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1638" />
        <source>File extension filter</source>
        <translation>文件扩展名过滤器</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1642" />
        <source>Rules are matched by extension or by exact file name. “Mention only” writes the path without extracting the code (useful for .svg icons, source maps or lock files); “Ignore completely” leaves the file out of the report. These rules override the built-in binary detection.</source>
        <translation>规则按扩展名或精确文件名匹配。“仅列出路径”只写入路径而不提取代码（适用于 .svg 图标、源映射或锁定文件）；“完全忽略”将文件从报告中排除。这些规则优先于内置的二进制文件检测。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1654" />
        <source>Examples: .svg → Mention only · .map → Ignore completely · package-lock.json → Mention only</source>
        <translation>示例：.svg → 仅列出路径 · .map → 完全忽略 · package-lock.json → 仅列出路径</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1664" />
        <source>Extension or file</source>
        <translation>扩展名或文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1664" />
        <source>Action</source>
        <translation>操作</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1688" />
        <source>Add rule</source>
        <translation>添加规则</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1690" />
        <source>Add an empty rule and type an extension or file name</source>
        <translation>添加一条空规则并输入扩展名或文件名</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1696" />
        <source>Add common rules</source>
        <translation>添加常用规则</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1699" />
        <source>Add common web and repository rules without changing the rules that are already listed</source>
        <translation>添加常见的网页和仓库规则，不更改已列出的规则</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2024" />
        <location filename="..\extract_text_gui.py" line="1709" />
        <source>Remove selected</source>
        <translation>删除所选</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1715" />
        <source>Clear all rules</source>
        <translation>清除所有规则</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1738" />
        <source>Select up to {count} files or directories to exclude from the extraction. When a directory is excluded, everything inside it is skipped. Empty selectors are ignored.</source>
        <translation>选择最多 {count} 个文件或目录从提取中排除。排除目录时，其中的所有内容都将跳过。空选择器将被忽略。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1750" />
        <source>Show hidden files and folders</source>
        <translation>显示隐藏文件和文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1753" />
        <source>Reveal entries such as .git so they can be excluded</source>
        <translation>显示如 .git 之类的条目以便排除</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1764" />
        <source>Add multiple folders…</source>
        <translation>添加多个文件夹…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1766" />
        <source>Select several folders at once and fill the exclusion selectors automatically</source>
        <translation>一次选择多个文件夹并自动填充排除选择器</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1776" />
        <source>Files and directories to exclude</source>
        <translation>要排除的文件和目录</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1789" />
        <source>Not selected</source>
        <translation>未选择</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1790" />
        <source>Path that will be skipped in the extraction</source>
        <translation>提取中将跳过的路径</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1794" />
        <source>Exclude a directory…</source>
        <translation>排除目录…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1795" />
        <source>Exclude a file…</source>
        <translation>排除文件…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1804" />
        <source>Clear</source>
        <translation>清除</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1821" />
        <source>Clear All</source>
        <translation>全部清除</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1823" />
        <source>Clear all selectors at once</source>
        <translation>一次清除所有选择器</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1853" />
        <source>Extension starting with a dot (.svg) or exact file name (package-lock.json)</source>
        <translation>以点开头的扩展名（.svg）或精确文件名（package-lock.json）</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1863" />
        <source>Extract content</source>
        <translation>提取内容</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1864" />
        <source>Mention only (path)</source>
        <translation>仅列出路径</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1865" />
        <source>Ignore completely</source>
        <translation>完全忽略</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1869" />
        <source>What to do with matching files</source>
        <translation>对匹配文件的处理方式</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1938" />
        <source>Folders and files that belong to a repository's tooling rather than to the project itself. They are matched by name, so nothing has to be selected by hand, and they are skipped wherever they appear in the tree.</source>
        <translation>属于仓库工具而非项目本身的文件夹和文件。它们按名称匹配，因此无需手动选择，在目录树中的任何位置都会被跳过。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1949" />
        <source>Skip development files and folders</source>
        <translation>跳过开发文件和文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1952" />
        <source>When checked, the names below are left out of the report. Uncheck it to extract everything again.</source>
        <translation>勾选后，下面的名称将不包含在报告中。取消勾选可重新提取所有内容。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1965" />
        <source>Folders and files to skip</source>
        <translation>要跳过的文件夹和文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1969" />
        <source>Each entry is skipped together with everything inside it. The directory tree of the report is still written; only the content of these entries is left out.</source>
        <translation>每一项都会连同其中的所有内容一起跳过。报告的目录树仍会写入，只省略这些项的内容。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1980" />
        <source>Name</source>
        <translation>名称</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1980" />
        <source>Kind</source>
        <translation>类型</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2004" />
        <source>Add entry</source>
        <translation>添加条目</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2006" />
        <source>Add an empty entry and type a folder or file name</source>
        <translation>添加一个空条目并输入文件夹或文件名</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2012" />
        <source>Restore default list</source>
        <translation>恢复默认列表</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2015" />
        <source>Replace the list with the default development entries</source>
        <translation>用默认开发条目替换当前列表</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2030" />
        <source>Clear all</source>
        <translation>全部清除</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2054" />
        <source>Folder or file name, matched where it appears in the tree (.git, .venv, LICENSE)</source>
        <translation>文件夹或文件名，在目录树中的任何位置都匹配（.git、.venv、LICENSE）</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2063" />
        <source>Folder</source>
        <translation>文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2064" />
        <source>File</source>
        <translation>文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2067" />
        <source>Whether the name is a folder or a file</source>
        <translation>指定该名称是文件夹还是文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2162" />
        <source>Select directory to exclude</source>
        <translation>选择要排除的目录</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2166" />
        <source>Select file to exclude</source>
        <translation>选择要排除的文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2168" />
        <source>All files (*)</source>
        <translation>所有文件 (*)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2186" />
        <source>Select folders to exclude</source>
        <translation>选择要排除的文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2261" />
        <source>Selectors full</source>
        <translation>选择器已满</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2262" />
        <source>{missing} of the {selected} selected folders could not be added: all {total} selectors are in use.</source>
        <translation>{selected} 个选定文件夹中有 {missing} 个无法添加: 所有 {total} 个选择器均在使用中。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2285" />
        <source>{used} of {total} selectors in use</source>
        <translation>{used}/{total} 个选择器在使用中</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2303" />
        <source>&amp;File</source>
        <translation>&amp;文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2304" />
        <source>&amp;Quit</source>
        <translation>&amp;退出</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2310" />
        <source>&amp;View</source>
        <translation>&amp;查看</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2311" />
        <source>&amp;Theme</source>
        <translation>&amp;主题</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2313" />
        <source>&amp;Light</source>
        <translation>&amp;浅色</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2314" />
        <source>&amp;Dark</source>
        <translation>&amp;深色</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2325" />
        <source>&amp;Help</source>
        <translation>&amp;帮助</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2327" />
        <source>&amp;About {name}…</source>
        <translation>&amp;关于 {name}…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2347" />
        <source>About {name}</source>
        <translation>关于 {name}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2362" />
        <source>Select input folder</source>
        <translation>选择输入文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2370" />
        <source>Select output folder</source>
        <translation>选择输出文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2380" />
        <source>Select output file</source>
        <translation>选择输出文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2382" />
        <source>Text files (*.txt);;All files (*)</source>
        <translation>文本文件 (*.txt);;所有文件 (*)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2413" />
        <source>Select folder to list</source>
        <translation>选择要列出的文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2466" />
        <source>Quick setup applied: input folder {folder}</source>
        <translation>快速设置已应用: 输入文件夹 {folder}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2493" />
        <source>Invalid input folder</source>
        <translation>无效的输入文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2494" />
        <source>The input folder does not exist:
{path}</source>
        <translation>输入文件夹不存在:
{path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2504" />
        <source>Missing output folder</source>
        <translation>缺少输出文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2505" />
        <source>Please choose an output folder for the report.</source>
        <translation>请为报告选择输出文件夹。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2513" />
        <source>Missing output file</source>
        <translation>缺少输出文件</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2514" />
        <source>Please enter an output file name.</source>
        <translation>请输入输出文件名。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2527" />
        <source>Output inside the input folder</source>
        <translation>输出位于输入文件夹内</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2528" />
        <source>The report cannot be saved inside the input folder:
{path}

Choose an output folder outside the input folder so that the files being analyzed are never overwritten.</source>
        <translation>报告无法保存在输入文件夹内：
{path}

请选择输入文件夹之外的输出文件夹，以免覆盖正在分析的文件。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2538" />
        <source>Extraction started: {source} → {target}</source>
        <translation>提取开始: {source} → {target}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2542" />
        <source>Extracting…</source>
        <translation>提取中…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2569" />
        <source>Cancelling…</source>
        <translation>取消中…</translation>
    </message>
</context><context>
    <name>QuickSetupDialog</name>
    <message>
        <location filename="..\extract_text_gui.py" line="992" />
        <location filename="..\extract_text_gui.py" line="926" />
        <source>Quick setup</source>
        <translation>快速设置</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="932" />
        <source>The program was opened from a new location:</source>
        <translation>程序从新位置打开:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="942" />
        <source>Select the input folder among the folders of this location. The output file will be named &lt;folder&gt;_src.txt and the output folder will be this location itself.</source>
        <translation>从此位置的文件夹中选择输入文件夹。输出文件将命名为 &lt;folder&gt;_src.txt，输出文件夹将是该位置本身。</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="954" />
        <source>Input folder: not selected</source>
        <translation>输入文件夹: 未选择</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="955" />
        <source>Select input folder…</source>
        <translation>选择输入文件夹…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="966" />
        <source>Apply</source>
        <translation>应用</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="969" />
        <source>Cancel</source>
        <translation>取消</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="983" />
        <source>Select input folder</source>
        <translation>选择输入文件夹</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="993" />
        <source>Select the input folder first, or cancel the setup.</source>
        <translation>先选择输入文件夹，或者取消设置。</translation>
    </message>
</context></TS>