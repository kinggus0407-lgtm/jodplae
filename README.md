# จดแปล — English → Thai handwriting dictionary (iPad PWA)

## ติดตั้งบน iPad (ผ่าน GitHub Pages ฟรี)

1. สร้าง repository ใหม่บน GitHub เช่น `jodplae` (Public หรือ Private ก็ได้ถ้าใช้ GitHub Pro)
2. อัปโหลดไฟล์ทั้งหมดในโฟลเดอร์นี้ขึ้นไปที่ root ของ repo
3. ไปที่ **Settings → Pages** → Source: `Deploy from a branch` → Branch: `main` / `(root)` → Save
4. รอประมาณ 1 นาที จะได้ลิงก์ `https://<username>.github.io/jodplae/`
5. เปิดลิงก์นั้นใน **Safari** บน iPad → ปุ่มแชร์ → **Add to Home Screen**
6. เปิดแอปจากไอคอนหนึ่งครั้งขณะออนไลน์ ระบบจะเก็บคลังคำศัพท์ไว้ในเครื่อง หลังจากนั้นใช้งานออฟไลน์ได้

ต้องเปิด Scribble ไว้ด้วย: Settings → Apple Pencil → Scribble

## อัปเดตแอป
แก้ไฟล์แล้วเปลี่ยนค่า `VERSION` ใน `sw.js` (เช่น `jodplae-v2`) ทุกครั้ง ไม่อย่างนั้น iPad จะยังใช้ไฟล์เก่าที่เก็บไว้ในเครื่อง

## Files
- `index.html` — the whole app (UI + lookup logic)
- `data.json` — 53k English headwords → Thai, CEFR level, inflection → lemma map
- `sw.js` — service worker for offline use
- `build_data.py` — regenerates `data.json` (needs Yaitron ndjson, `pip install cefrpy lemminflect`)

## Credits / license
This product is created by the adaptation of LEXiTRON developed by NECTEC (http://www.nectec.or.th/).
Data via Yaitron (github.com/veer66/Yaitron). CEFR levels are estimates from cefrpy; inflections from LemmInflect.
Personal, non-commercial use.
