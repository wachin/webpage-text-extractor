<?xml version='1.0' encoding='utf-8'?>
<TS version="2.1">
  <context>
    <name>AboutWidget</name>
    <message>
        <location filename="..\extract_text_gui.py" line="961" />
        <source>Turns a GitHub repository — or a web page saved with Ctrl + S in Chrome — into a single clean .txt report for an AI agent. It walks the folder recursively, extracts text files, lists binaries by name only, and lets you exclude folders or filter by extension, exact file name and development files.</source>
        <translation>เปลี่ยนที่เก็บโค้ด GitHub หรือหน้าเว็บที่บันทึกด้วย Ctrl + S ใน Chrome ให้เป็นรายงาน .txt ที่สะอาดเพียงไฟล์เดียวสำหรับเอเจนต์ AI โปรแกรมจะเดินผ่านโฟลเดอร์แบบซ้ำซ้อน สกัดไฟล์ข้อความ แสดงไฟล์ไบนารีเฉพาะชื่อ และให้คุณยกเว้นโฟลเดอร์หรือกรองตามนามสกุล ชื่อไฟล์ที่ตรงกันทุกประการ และไฟล์สำหรับการพัฒนา</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="971" />
        <source>Copyright:</source>
        <translation>ลิขสิทธิ์:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="973" />
        <source>Email:</source>
        <translation>อีเมล:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="976" />
        <source>License:</source>
        <translation>ใบอนุญาต:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="978" />
        <source>Website:</source>
        <translation>เว็บไซต์:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="981" />
        <source>Technologies used:</source>
        <translation>เทคโนโลยีที่ใช้:</translation>
    </message>
</context><context>
    <name>ExtractionWorker</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1214" />
        <source>[cannot read this folder]</source>
        <translation>[ไม่สามารถอ่านโฟลเดอร์นี้ได้]</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1238" />
        <source>… (listing truncated)</source>
        <translation>… (รายการย่อ)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1249" />
        <source>Extraction failed: {error}</source>
        <translation>สกัดล้มเหลว: {error}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1256" />
        <source>The input folder does not exist: {path}</source>
        <translation>โฟลเดอร์อินพุตไม่มีอยู่: {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1304" />
        <source>[tree folder — contents not extracted] {path}</source>
        <translation>[โฟลเดอร์ต้นไม้ — ไม่ได้สกัดเนื้อหา] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1310" />
        <source>[excluded directory] {path}</source>
        <translation>[ไดเรกทอรีที่ยกเว้น] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1317" />
        <source>[skipped, development folder] {path}</source>
        <translation>[ข้าม, โฟลเดอร์สำหรับการพัฒนา] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1336" />
        <source>[excluded] {path}</source>
        <translation>[ยกเว้น] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1341" />
        <source>[skipped, development file] {path}</source>
        <translation>[ข้าม, ไฟล์สำหรับการพัฒนา] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1350" />
        <source>[ignored by extension filter] {path}</source>
        <translation>[ถูกละเว้นโดยตัวกรองนามสกุล] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1358" />
        <source>[mentioned only] {path}</source>
        <translation>[ระบุเฉพาะเส้นทาง] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1371" />
        <source>[text] {path}</source>
        <translation>[ข้อความ] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1380" />
        <source>[error] {path}: {error}</source>
        <translation>[ข้อผิดพลาด] {path}: {error}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1388" />
        <source>[skipped, not text] {path}</source>
        <translation>[ข้าม, ไม่ใช่ข้อความ] {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1400" />
        <source>Extraction cancelled. The partial report was kept at {path}</source>
        <translation>ยกเลิกการสกัดแล้ว รายงานบางส่วนถูกเก็บไว้ที่ {path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1409" />
        <source>Extraction completed: {text} text files, {binary} non-text/skipped, {excluded} excluded. Report saved to {path}</source>
        <translation>สกัดเสร็จสิ้น: {text} ไฟล์ข้อความ, {binary} ไม่ใช่ข้อความ/ข้าม, {excluded} ยกเว้น รายงานถูกบันทึกที่ {path}</translation>
    </message>
</context><context>
    <name>MainWindow</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1569" />
        <source>Extraction</source>
        <translation>สกัด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1570" />
        <source>Exclusions</source>
        <translation>การยกเว้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1572" />
        <source>Extension filter</source>
        <translation>ตัวกรองนามสกุล</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1575" />
        <source>Development files</source>
        <translation>ไฟล์สำหรับการพัฒนา</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1578" />
        <source>Ready</source>
        <translation>พร้อม</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1584" />
        <source>Source and destination</source>
        <translation>ต้นทางและปลายทาง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1593" />
        <source>Folder to analyze</source>
        <translation>โฟลเดอร์ที่จะวิเคราะห์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1594" />
        <source>&amp;Input folder:</source>
        <translation>&amp;โฟลเดอร์อินพุต:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1875" />
        <location filename="..\extract_text_gui.py" line="1653" />
        <location filename="..\extract_text_gui.py" line="1621" />
        <location filename="..\extract_text_gui.py" line="1608" />
        <location filename="..\extract_text_gui.py" line="1596" />
        <source>Browse…</source>
        <translation>เรียกดู…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1605" />
        <source>Folder for the report</source>
        <translation>โฟลเดอร์สำหรับรายงาน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1606" />
        <source>&amp;Output folder:</source>
        <translation>&amp;โฟลเดอร์เอาต์พุต:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1617" />
        <source>Report file name, e.g. page_src.txt</source>
        <translation>ชื่อไฟล์เอาต์พุต, เช่น page_src.txt</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1619" />
        <source>Output &amp;file:</source>
        <translation>&amp;ไฟล์เอาต์พุต:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1631" />
        <source>Source and destination tree</source>
        <translation>ต้นไม้ต้นทางและปลายทาง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1634" />
        <source>The contents of these folders are written at the beginning of the output file, like the tree command (names only), and the files inside them are not extracted.</source>
        <translation>เนื้อหาของโฟลเดอร์เหล่านี้ถูกเขียนที่ต้นของไฟล์เอาต์พุต เช่น คำสั่ง tree (เฉพาะชื่อ) และไฟล์ภายในจะไม่ถูกสกัด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1648" />
        <source>Input folder {n}:</source>
        <translation>โฟลเดอร์อินพุต {n}:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1651" />
        <source>Folder to list</source>
        <translation>โฟลเดอร์ที่จะแสดงรายการ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1667" />
        <source>Extract text</source>
        <translation>สกัดข้อความ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1669" />
        <source>Cancel</source>
        <translation>ยกเลิก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1682" />
        <source>Log:</source>
        <translation>บันทึก:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1684" />
        <source>Clear log</source>
        <translation>ล้างบันทึก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1692" />
        <source>The execution log will be shown here.</source>
        <translation>บันทึกการทำงานจะแสดงที่นี่</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1712" />
        <source>Decide what happens to files by extension or by exact file name. These rules apply to the whole input folder.</source>
        <translation>กำหนดว่าจะจัดการไฟล์อย่างไรตามนามสกุลหรือชื่อไฟล์ที่ตรงกันทุกประการ กฎเหล่านี้ใช้กับโฟลเดอร์นำเข้าทั้งหมด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1721" />
        <source>File extension filter</source>
        <translation>ตัวกรองนามสกุลไฟล์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1725" />
        <source>Rules are matched by extension or by exact file name. “Mention only” writes the path without extracting the code (useful for .svg icons, source maps or lock files); “Ignore completely” leaves the file out of the report. These rules override the built-in binary detection.</source>
        <translation>กฎจะจับคู่ตามนามสกุลหรือชื่อไฟล์ที่ตรงกันทุกประการ «ระบุเฉพาะเส้นทาง» จะเขียนเส้นทางโดยไม่สกัดโค้ด (มีประโยชน์สำหรับไอคอน .svg, source map หรือไฟล์ล็อก) «ละเว้นทั้งหมด» จะไม่รวมไฟล์ไว้ในรายงาน กฎเหล่านี้จะแทนที่การตรวจจับไฟล์ไบนารีที่มีอยู่</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1737" />
        <source>Examples: .svg → Mention only · .map → Ignore completely · package-lock.json → Mention only</source>
        <translation>ตัวอย่าง: .svg → ระบุเฉพาะเส้นทาง · .map → ละเว้นทั้งหมด · package-lock.json → ระบุเฉพาะเส้นทาง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1747" />
        <source>Extension or file</source>
        <translation>นามสกุลหรือไฟล์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1747" />
        <source>Action</source>
        <translation>การดำเนินการ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1771" />
        <source>Add rule</source>
        <translation>เพิ่มกฎ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1773" />
        <source>Add an empty rule and type an extension or file name</source>
        <translation>เพิ่มกฎเปล่าแล้วพิมพ์นามสกุลหรือชื่อไฟล์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1779" />
        <source>Add common rules</source>
        <translation>เพิ่มกฎทั่วไป</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1782" />
        <source>Add common web and repository rules without changing the rules that are already listed</source>
        <translation>เพิ่มกฎทั่วไปสำหรับเว็บและที่เก็บโค้ด โดยไม่เปลี่ยนกฎที่มีอยู่</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2117" />
        <location filename="..\extract_text_gui.py" line="1792" />
        <source>Remove selected</source>
        <translation>ลบที่เลือก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1798" />
        <source>Clear all rules</source>
        <translation>ล้างกฎทั้งหมด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1821" />
        <source>Select up to {count} files or directories to exclude from the extraction. When a directory is excluded, everything inside it is skipped. Empty selectors are ignored.</source>
        <translation>เลือกไฟล์หรือไดเรกทอรีสูงสุด {count} รายการเพื่อยกเว้นจากการสกัด เมื่อไดเรกทอรีถูกยกเว้น ทุกสิ่งภายในจะถูกข้าม เซレクターว่างจะถูกละเว้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1833" />
        <source>Show hidden files and folders</source>
        <translation>แสดงไฟล์และโฟลเดอร์ที่ซ่อน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1836" />
        <source>Reveal entries such as .git so they can be excluded</source>
        <translation>เปิดเผยรายการเช่น .git เพื่อให้สามารถยกเว้นได้</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1847" />
        <source>Add multiple folders…</source>
        <translation>เพิ่มหลายโฟลเดอร์…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1849" />
        <source>Select several folders at once and fill the exclusion selectors automatically</source>
        <translation>เลือกหลายโฟลเดอร์พร้อมกันและเติมเซレクターการยกเว้นโดยอัตโนมัติ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1859" />
        <source>Files and directories to exclude</source>
        <translation>ไฟล์และไดเรกทอรีที่ต้องยกเว้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1872" />
        <source>Not selected</source>
        <translation>ไม่ได้เลือก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1873" />
        <source>Path that will be skipped in the extraction</source>
        <translation>เส้นทางที่จะถูกข้ามในการสกัด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1877" />
        <source>Exclude a directory…</source>
        <translation>ยกเว้นไดเรกทอรี…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1878" />
        <source>Exclude a file…</source>
        <translation>ยกเว้นไฟล์…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1887" />
        <source>Clear</source>
        <translation>ล้าง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1904" />
        <source>Clear All</source>
        <translation>ล้างทั้งหมด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1906" />
        <source>Clear all selectors at once</source>
        <translation>ล้างเซレクターทั้งหมดในครั้งเดียว</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1936" />
        <source>Extension starting with a dot (.svg) or exact file name (package-lock.json)</source>
        <translation>นามสกุลที่เริ่มด้วยจุด (.svg) หรือชื่อไฟล์ที่ตรงกันทุกประการ (package-lock.json)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1946" />
        <source>Extract content</source>
        <translation>สกัดเนื้อหา</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1947" />
        <source>Mention only (path)</source>
        <translation>ระบุเฉพาะเส้นทาง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1948" />
        <source>Ignore completely</source>
        <translation>ละเว้นทั้งหมด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1952" />
        <source>What to do with matching files</source>
        <translation>สิ่งที่ต้องทำกับไฟล์ที่ตรงกัน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2021" />
        <source>Folders and files that belong to a repository's tooling rather than to the project itself. They are matched by name, so nothing has to be selected by hand, and they are skipped wherever they appear in the tree.</source>
        <translation>โฟลเดอร์และไฟล์ที่เป็นส่วนหนึ่งของเครื่องมือของ repository ไม่ใช่ตัวโปรเจกต์เอง ระบบจับคู่ตามชื่อ จึงไม่ต้องเลือกเอง และจะข้ามทุกตำแหน่งที่ปรากฏในโครงสร้าง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2032" />
        <source>Skip development files and folders</source>
        <translation>ข้ามไฟล์และโฟลเดอร์สำหรับการพัฒนา</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2035" />
        <source>When checked, the names below are left out of the report. Uncheck it to extract everything again.</source>
        <translation>เมื่อทำเครื่องหมายแล้ว ชื่อด้านล่างจะถูกตัดออกจากรายงาน ยกเลิกเครื่องหมายเพื่อดึงข้อมูลทั้งหมดอีกครั้ง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2048" />
        <source>Folders and files to skip</source>
        <translation>โฟลเดอร์และไฟล์ที่จะข้าม</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2052" />
        <source>Each entry is skipped together with everything inside it. The directory tree of the report is still written; only the content of these entries is left out.</source>
        <translation>แต่ละรายการจะถูกข้ามพร้อมเนื้อหาทั้งหมด โครงสร้างไดเรกทอรีของรายงานยังคงเขียนอยู่ เฉพาะเนื้อหาของรายการเหล่านี้ที่ถูกตัดออก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2062" />
        <source>Tests are excluded by default. Uncheck the option above only when you want the AI to see expected behaviour, a failing test, or the project's test conventions.</source>
        <translation>การทดสอบถูกยกเว้นโดยค่าเริ่มต้น ยกเลิกการทำเครื่องหมายตัวเลือกด้านบนก็ต่อเมื่อต้องการให้ AI เห็นพฤติกรรมที่คาดหวัง การทดสอบที่ล้มเหลว หรือแนวทางการทดสอบของโปรเจกต์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2073" />
        <source>Name</source>
        <translation>ชื่อ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2073" />
        <source>Kind</source>
        <translation>ประเภท</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2097" />
        <source>Add entry</source>
        <translation>เพิ่มรายการ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2099" />
        <source>Add an empty entry and type a folder or file name</source>
        <translation>เพิ่มรายการว่างแล้วพิมพ์ชื่อโฟลเดอร์หรือไฟล์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2105" />
        <source>Restore default list</source>
        <translation>คืนค่ารายการเริ่มต้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2108" />
        <source>Replace the list with the default development entries</source>
        <translation>แทนที่รายการด้วยรายการสำหรับการพัฒนาเริ่มต้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2123" />
        <source>Clear all</source>
        <translation>ล้างทั้งหมด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2153" />
        <source>Folder or file name, matched where it appears in the tree (.git, .venv, LICENSE, debian/copyright)</source>
        <translation>ชื่อโฟลเดอร์หรือไฟล์ จับคู่ทุกตำแหน่งในโครงสร้าง (.git, .venv, LICENSE, debian/copyright)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2162" />
        <source>Folder</source>
        <translation>โฟลเดอร์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2163" />
        <source>File</source>
        <translation>ไฟล์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2166" />
        <source>Whether the name is a folder or a file</source>
        <translation>ระบุว่าชื่อเป็นโฟลเดอร์หรือไฟล์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2275" />
        <source>Select directory to exclude</source>
        <translation>เลือกไดเรกทอรีเพื่อยกเว้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2279" />
        <source>Select file to exclude</source>
        <translation>เลือกไฟล์เพื่อยกเว้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2281" />
        <source>All files (*)</source>
        <translation>ไฟล์ทั้งหมด (*)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2299" />
        <source>Select folders to exclude</source>
        <translation>เลือกโฟลเดอร์เพื่อยกเว้น</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2374" />
        <source>Selectors full</source>
        <translation>เซレクターเต็ม</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2375" />
        <source>{missing} of the {selected} selected folders could not be added: all {total} selectors are in use.</source>
        <translation>{missing} จาก {selected} โฟลเดอร์ที่เลือกไม่สามารถเพิ่มได้: เซレクターทั้งหมด {total} ถูกใช้งาน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2398" />
        <source>{used} of {total} selectors in use</source>
        <translation>{used} ของ {total} เซレクターที่ใช้งาน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2416" />
        <source>&amp;File</source>
        <translation>&amp;ไฟล์</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2417" />
        <source>&amp;Quit</source>
        <translation>&amp;ออก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2423" />
        <source>&amp;View</source>
        <translation>&amp;มุมมอง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2424" />
        <source>&amp;Theme</source>
        <translation>&amp;ธีม</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2426" />
        <source>&amp;Light</source>
        <translation>&amp;สว่าง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2427" />
        <source>&amp;Dark</source>
        <translation>&amp;มืด</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2438" />
        <source>&amp;Help</source>
        <translation>&amp;ช่วยเหลือ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2440" />
        <source>&amp;About {name}…</source>
        <translation>&amp;เกี่ยวกับ {name}…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2460" />
        <source>About {name}</source>
        <translation>เกี่ยวกับ {name}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2475" />
        <source>Select input folder</source>
        <translation>เลือกโฟลเดอร์นำเข้า</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2483" />
        <source>Select output folder</source>
        <translation>เลือกโฟลเดอร์ส่งออก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2493" />
        <source>Select output file</source>
        <translation>เลือกไฟล์ส่งออก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2495" />
        <source>Text files (*.txt);;All files (*)</source>
        <translation>ไฟล์ข้อความ (*.txt);;ไฟล์ทั้งหมด (*)</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2526" />
        <source>Select folder to list</source>
        <translation>เลือกโฟลเดอร์เพื่อแสดงรายการ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2579" />
        <source>Quick setup applied: input folder {folder}</source>
        <translation>การตั้งค่าด่วนถูกนำไปใช้: โฟลเดอร์อินพุต {folder}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2606" />
        <source>Invalid input folder</source>
        <translation>โฟลเดอร์อินพุตไม่ถูกต้อง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2607" />
        <source>The input folder does not exist:
{path}</source>
        <translation>โฟลเดอร์อินพุตไม่มีอยู่:
{path}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2617" />
        <source>Missing output folder</source>
        <translation>ไม่พบโฟลเดอร์เอาต์พุต</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2618" />
        <source>Please choose an output folder for the report.</source>
        <translation>กรุณาเลือกโฟลเดอร์เอาต์พุตสำหรับรายงาน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2626" />
        <source>Missing output file</source>
        <translation>ไม่พบไฟล์เอาต์พุต</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2627" />
        <source>Please enter an output file name.</source>
        <translation>กรุณาป้อนชื่อไฟล์เอาต์พุต</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2640" />
        <source>Output inside the input folder</source>
        <translation>ส่งออกอยู่ภายในโฟลเดอร์นำเข้า</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2641" />
        <source>The report cannot be saved inside the input folder:
{path}

Choose an output folder outside the input folder so that the files being analyzed are never overwritten.</source>
        <translation>ไม่สามารถบันทึกรายงานไว้ภายในโฟลเดอร์นำเข้าได้:
{path}

เลือกโฟลเดอร์ส่งออกที่อยู่ภายนอกโฟลเดอร์นำเข้า เพื่อไม่ให้ไฟล์ที่กำลังวิเคราะห์ถูกเขียนทับ</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2651" />
        <source>Extraction started: {source} → {target}</source>
        <translation>เริ่มการสกัด: {source} → {target}</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2655" />
        <source>Extracting…</source>
        <translation>กำลังสกัด…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="2682" />
        <source>Cancelling…</source>
        <translation>กำลังยกเลิก…</translation>
    </message>
</context><context>
    <name>QuickSetupDialog</name>
    <message>
        <location filename="..\extract_text_gui.py" line="1068" />
        <location filename="..\extract_text_gui.py" line="1001" />
        <source>Quick setup</source>
        <translation>การตั้งค่าด่วน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1007" />
        <source>The program was opened from a new location:</source>
        <translation>โปรแกรมถูกเปิดจากตำแหน่งใหม่:</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1017" />
        <source>Select the input folder among the folders of this location. The output file will be named &lt;folder&gt;_src.txt and the output folder will be this location itself.</source>
        <translation>เลือกโฟลเดอร์อินพุตจากโฟลเดอร์ในตำแหน่งนี้ ไฟล์เอาต์พุตจะถูกตั้งชื่อว่า &lt;folder&gt;_src.txt และโฟลเดอร์เอาต์พุตจะเป็นตำแหน่งนี้เอง</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1029" />
        <source>Input folder: not selected</source>
        <translation>โฟลเดอร์อินพุต: ไม่ได้เลือก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1030" />
        <source>Select input folder…</source>
        <translation>เลือกโฟลเดอร์อินพุต…</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1041" />
        <source>Apply</source>
        <translation>ใช้งาน</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1044" />
        <source>Cancel</source>
        <translation>ยกเลิก</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1059" />
        <source>Select input folder</source>
        <translation>เลือกโฟลเดอร์นำเข้า</translation>
    </message>
    <message>
        <location filename="..\extract_text_gui.py" line="1069" />
        <source>Select the input folder first, or cancel the setup.</source>
        <translation>เลือกโฟลเดอร์อินพุตก่อน หรือยกเลิกการตั้งค่า</translation>
    </message>
</context></TS>