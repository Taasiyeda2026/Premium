"""Patch the ORIGINAL Premium generator, not SpaceTech's generator.
Usage: python adapt-premium-prompt.py '/path/Premium/premium web/promptpremium.html'
Writes in place only after all source anchors are verified. Keep original under version control.
"""
from pathlib import Path
import sys,re
if len(sys.argv)!=2: raise SystemExit(__doc__)
p=Path(sys.argv[1]);s=p.read_text(encoding='utf-8')
if 'premium-poster-format-v3' in s: raise SystemExit('Already adapted')
def change(old,new,n=1):
 global s
 count=s.count(old)
 if count!=n: raise SystemExit(f'Unexpected source anchor count {count}, expected {n}: {old[:120]!r}. No file written.')
 s=s.replace(old,new)
for field,maxlen in {'projectName':40,'audience':80,'description':135,'problem':100,'solution':150,'value':115}.items():
 pat=rf'(data-field="{field}" maxlength=")\d+(" )?'
 # preserve closing quote by replacing digits only
 pat=rf'(data-field="{field}" maxlength=")\d+'
 s,n=re.subn(pat,lambda m:m[1]+str(maxlen),s)
 if n!=1: raise SystemExit('Unexpected field '+field+'; no file written')
change('מה הבעיה שהמיזם פותר? <em>','מה הבעיה שזיהינו? <em>')
change('מה הפתרון שפותח? <em>','מהו הפתרון שפיתחנו? <em>')
change('קהל יעד <em>','קהל יעד — על מי הבעיה משפיעה? <em>')
# Keep Premium's existing questions and workflow; only output count, slot mapping and formats change.
change('const physicalSlots=', '''const activeScreenSlots=()=>productType==="website"?screenSlots.slice(0,2):screenSlots;
const physicalSlots=''')
change('screenSlots.map(', 'activeScreenSlots().map(',2)
change('for(const spec of screenSlots)', 'for(const spec of activeScreenSlots())')
change('מלאו שלושה עמודי אתר מרכזיים: עמוד בית/פתיחה, עמוד פעולה מרכזית ועמוד תוצאה או ערך.','מלאו שני עמודי אתר מרכזיים: עמוד פתיחה ועמוד פעולה או תוצאה, בהתאם לשתי תיבות התמונה בפוסטר.')
change('מלאו שלוש תצוגות מרכזיות של המוצר הדיגיטלי. לכל תצוגה בוחרים אם היא מיועדת למחשב, למובייל או לטאבלט.','מלאו שלוש תצוגות מרכזיות של המערכת הדיגיטלית בפורמט אופקי 16:9, בהתאם לפוסטר.')
change('["מסך מחשב / דפדפן","מסך מובייל","טאבלט"]','["מסך מחשב / דפדפן"]')
# Retain original function boundaries and call sites; prevent old saved mobile/tablet values changing output geometry.
a=s.index('function screenFormatBlock(card)');b=s.index('function physicalFormatBlock(spec)',a)
s=s[:a]+'''function screenFormatBlock(card){if(productType==="app")return lines(["Create a vertical mobile app interface, exactly 9:16, recommended 1080×1920px.","Show a single full screen, without device frame, with safe margins and no cropping."]);return lines(["Create a landscape website or digital-system interface, exactly 16:9, recommended 1600×900px.","Show a single full interface without a device frame, with safe margins and no cropping."]);}
'''+s[b:]
a=s.index('function digitalOutputLine(card)');b=s.index('function buildDigitalPrompt(spec)',a)
s=s[:a]+'''function digitalOutputLine(card){return productType==="app"?"Create a polished vertical mobile app interface.":"Create a polished landscape desktop/browser interface, not a mobile or tablet mockup.";}
'''+s[b:]
change('הפורמט נקבע לפי מחשב / מובייל / טאבלט שבחרתם לכל תמונה.','הפורמט אופקי 16:9, בהתאם לתיבות הפוסטר.')
change('מוצר דיגיטלי לפי סוג התצוגה','מערכת דיגיטלית בפורמט אופקי')
change('דשבורד, נתונים, טפסים, תהליכי עבודה','דשבורד, נתונים, טפסים, תהליכי עבודה (16:9)')
change('📦</span> מוצר פיזי','📦</span> מוצר פיזי / חכם')
change('physical:"מוצר פיזי"','physical:"מוצר פיזי / חכם"')
change('`Shared visual style: ${style}`','`Shared visual style: ${style}. Maintain the same product identity, proportions, colors, visual language and components across all generated images. No space motifs unless explicitly part of the project.`')
# slot labels explicitly match poster upload order; existing identifiers remain intact.
change('const screenSlots=[{id:"screen1",label:"תמונה 1"},{id:"screen2",label:"תמונה 2"},{id:"screen3",label:"תמונה 3"}];','const screenSlots=[{id:"screen1",label:"תמונה ראשית"},{id:"screen2",label:"תמונה נוספת 1"},{id:"screen3",label:"תמונה נוספת 2"}];')
change('const STORAGE_KEY="prompt_builder_single_product_v2";','const STORAGE_KEY="premium_poster_prompt_v3"; // premium-poster-format-v3')
# New year: no migration of legacy generator drafts.
change('const OLD_STORAGE_KEY="prompt_builder_single_product_v1";','const OLD_STORAGE_KEY="premium_poster_prompt_unused_legacy";')
# Keep the home link and back-to-top dependency from the existing site intact.
p.write_text(s,encoding='utf-8');print('Premium prompt adapted:',p)
