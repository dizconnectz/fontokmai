# บันทึกที่ย้ายออกจาก AGENTS.md

AGENTS.md ต้องไม่เกิน 32 KiB จึงย้ายส่วนที่ไม่ได้ใช้งานแล้วมาเก็บที่นี่แบบไม่ตัดทอน (ห้ามลบประวัติ) · ใหม่สุดอยู่บน
ควรย้ายไป `private/handoffs/` เมื่อมีคนเข้าถึง private repo ได้ (Claude ในเครื่อง cloud เข้าไม่ได้)

## 2026-11-06 (Claude: ย้าย A6 เก่าสุดเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-17 16:05 ICT — README ของ repo ข้อมูล `fontokmai-data` (Claude, ผู้ใช้ขอ)
- repo ข้อมูลมีแค่ `gh-pages` → ผู้ใช้เลือกให้สร้าง `main` ว่าง (orphan) + [PR #1](https://github.com/dizconnectz/fontokmai-data/pull/1) เพิ่ม `README.md` แล้วสั่งให้รวมและตั้ง default branch เป็น `main` เอง · ไม่แตะ `gh-pages`/Pages (ตัวเผยแพร่ push แค่ `HEAD:refs/heads/gh-pages` ใน `publish/git_pages.py`)
- README: เริ่มที่ `data/v1/manifest.json`, ไม่มีประวัติ, มีแค่ `alerts.json` ที่เป็นประกาศ, ตารางแหล่ง 12 แถวจาก `docs/sources.md` + `credit_th` ของไฟล์จริง (ตรวจ 2026-10-17), ใบอนุญาตตาม NOTICE + notice ของ COD-AB/OSM/HydroSHEDS, แจ้งที่ Issues ของ repo หลัก · ผ่าน secret/IPv4/denylist · ลิงก์ 29 อันตอบ 200 · เครดิตที่มีชื่อเจ้าของให้ดูใน NOTICE ไม่พิมพ์ชื่อ
- `gh pr merge --rebase` ใส่อีเมลจริงของบัญชีเป็น committer (ee77fb4) → force-with-lease `main` กลับไป f36d1c7 (ไฟล์เหมือนกัน noreply ทั้งคู่) ee77fb4 ยังเปิดได้จาก PR · squash #19/#20 ของ repo หลักก็มีอีเมลจริงเป็น author → กติกาใหม่ใน A4 · `GITHUB_TOKEN` (fine-grained) เปิด/รวม PR และแก้ค่า repo นี้ไม่ได้ จึงใช้ login keyring ตามผู้ใช้อนุญาตเฉพาะงานนี้
- ตรวจหลังเปลี่ยน: หน้าแรก repo เปิดที่ `main` แสดง README · Pages `gh-pages/` built · รอบ `20261017T085710Z-vps` ลง `gh-pages` ปกติหลังเปลี่ยน default · manifest 200 · เว็บ 200

## 2026-11-02 (Claude: ย้าย A6 เก่าสุดเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-17 16:00 ICT — ใส่ Content-Security-Policy (Claude, ผู้ใช้ขอ)
- GitHub Pages ไม่ส่ง header (`public/_headers` ไม่มีผลที่นั่น) จึงใส่ CSP เป็น `<meta>`: ปลั๊กอิน `contentSecurityPolicy` ใน `vite.config.ts` ใส่ตอน `build` เท่านั้น (dev ต้องใช้ inline script) · สคริปต์ inline ของธีมอนุญาตด้วย hash · หน้า about/method/sources มี meta แบบ `default-src 'none'`
- ปลายทางที่อนุญาต: `dizconnectz.github.io` (ข้อมูล), `tiles.openfreemap.org` (แผนที่), `photon.komoot.io` (ค้นหาที่) · เปลี่ยน `DATA_BASE_URL` หรือพื้นหลังแผนที่ ต้องแก้รายการนี้ด้วย ไม่งั้นเบราว์เซอร์บล็อก
- ต้องใส่ `'unsafe-eval'` เพราะ Ajv ใน `data.ts` สร้างตัวตรวจด้วย `new Function` (พบตอนทดสอบ: ไม่มีแล้วไม่โหลดข้อมูลเลย) · ทางแก้ถ้าอยากตัดออก: คอมไพล์ schema ล่วงหน้าด้วย Ajv standalone ตอน build
- ทดสอบ: `npm run build`; Playwright chromium (desktop+mobile) 113/114 ผ่าน, ที่เหลือ (`a canal level says…`) ล้มตอนรันขนาน แต่ผ่านเมื่อรันเดี่ยว · เพิ่มเทสต์ `the built page carries a Content-Security-Policy…` (ไม่มี CSP violation ในคอนโซล) · webkit รันในเครื่องนี้ไม่ได้ (CI รัน)
- ข้อจำกัด: CSP ผ่าน meta ใช้ `frame-ancestors` ไม่ได้ (กันถูกฝังใน iframe ไม่ได้บน GitHub Pages) · ขั้นต่อไป: ผู้ใช้เปิด 2FA และตั้งกฎป้องกัน `main` ใน GitHub Settings

## 2026-10-17 (Claude: ย้าย A6 เก่าสุดเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-12 18:00 ICT — กด "ดูแผนที่น้ำท่วม" แล้วไม่เห็นอะไร (Claude, ผู้ใช้แจ้ง)
- สาเหตุ: GISTDA 12 ต.ค. เห็นน้ำแค่ 4 อำเภอ (นครพนม สกลนคร บึงกาฬ รวม 4.2 ตร.กม. ภาพ 10 ต.ค.) เป็นจุดฟ้าอ่อนเล็กตอนดูทั้งประเทศ · และ `.map-notice` (bottom 46px) อยู่ใต้แถบเวลา (z-index 4) ข้อความบนแผนที่ทุกอันจึงไม่เคยเห็นเมื่อมีแถบเวลา
- 8b0a46c: เปิดชั้นดาวเทียม → ข้อความ 8 วิ (`satelliteFoundWords`) + `fitBounds` ไปอำเภอที่มีน้ำเมื่อไม่มีอำเภอไหนในจอหรือจอห่างกว่ากรอบ >1 ซูม (เฉพาะตอนกดเปิด) · c35b1c5: CI consumer 390x844 ล้มเพราะข้อความถาวร "แผนที่บางส่วนโหลดไม่สำเร็จ" ที่เคยซ่อนอยู่บังปุ่ม "ย่อ" → notice `pointer-events: none` ไม่ทับปุ่มซูม และทุกข้อความหายเอง (ข้อผิดพลาด 10 วิ)
- ทดสอบ: vitest 170 · Playwright desktop+mobile chromium 112 (เทสต์ใหม่ล้มถ้าถอด CSS) · consumer 64 · ดูจริงด้วยข้อมูล live ผ่าน preview 1280/390px · CI ci/web/pages ของ c35b1c5 ผ่าน (รวม WebKit) · เว็บจริง 17:42 กดแล้วไป 4 อำเภอและข้อความขึ้นเหนือแถบเวลา
- ข้อจำกัด: ยังระบายทั้งอำเภอ ไม่ใช่ตำแหน่งน้ำจริง (H3 อยู่ในไอเดียของ `docs/apis/gistda.md`)

## 2026-10-12 (Claude: ย้าย A6 เก่าสุดเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-08 13:50 ICT — ตรวจระบบหลัง 4–7 ต.ค. และแก้ตัวตรวจแนวโน้มฝน (Claude)
- รวม edit ที่ Codex ค้างไว้ไม่ได้ commit (บันทึก 10-05 ด้านล่าง; `live-smoke.mjs` ใช้ฉบับ 84a337c ที่อยู่ใน main แล้ว) · f948e1f: data-watch เตือน “แนวโน้มฝน 14 วันไม่ครบ” ทุกรอบเพราะ ECMWF ไม่ถึงท้ายวันที่ 14 (GFS มี เว็บแสดงได้) → ตัดสินแบบเดียวกับเว็บ รายงานจริงตอนนี้ “ปกติ”
- VPS 8790b50 (ไม่มีโค้ด pipeline ใหม่หลังจากนั้น) รอบ 13:33 ok · ลบ `~/fontokmai/secrets/dxs_account` บน VPS ตามผู้ใช้ (ไม่ได้ใช้: `.env` ไม่ตั้ง `DXS_ACCOUNT` compose ต่อ /dev/null) · เรดาร์ 6 ต.ค. 11:48–14:03 DNS ล้ม แล้วภาพค้างที่ 09:15 ถึงราว 7 ต.ค. บ่าย = ต้นทางกรมอุตุฯ กลับมาเอง · ดิสก์ 72%

## 2026-10-09 (Claude: ย้าย A6 เก่าสุดเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-05 10:20 ICT — ทวนคลอง v6, deploy VPS, แก้ smoke M62 (Codex)
- M62: `live-smoke.mjs` รอ `.source-times` ที่ UX เอาออกแล้ว; เปลี่ยนเป็นรอแถบข้อมูลพ้นสถานะโหลด · production smoke ผ่าน desktop+มือถือ generation `20261005T031800Z-vps`, แผนที่พร้อม, ไม่มี request ล้มเหลวหรือ JS error
- ทดสอบ: `uv run pytest -q`, `uv run ruff check .`, `npm test -- --run` (167), `npm run build`, `npm audit --omit=dev` (0 ช่องโหว่) ผ่าน · `npm run test:e2e`: Chromium desktop/มือถือ 110 ผ่าน; WebKit 55 กรณีเปิด context ไม่ได้บน Windows นี้ และทดสอบ WebKit เปล่าก็ปิดก่อนสร้างหน้า · GitHub `web` workflow ที่ `8790b50` ผ่านรวม WebKit · Prettier บนเครื่องเจอไฟล์ `.cls` นอก Git; workflow ผ่าน
- deploy ด้วย `deploy/vps/deploy.sh` ถึง `8790b50`; รอบ `03:18Z` `ok=true`, เผยแพร่ generation ด้านบน · คลอง `canals-v6`: 56 เส้น, เฝ้าดู 3, ต่ำกว่าเกณฑ์ทดลอง 53, ข้อมูลไม่พอ 0 · container UID 1001, RAM 33/512 MiB, 2 PIDs, restart 0 · ดิสก์ 72% เหลือ 23 GB · ไม่แตะ container งานอื่น; พบ one-off `fontokmai-flood-freq` จบ `exit 0` แล้ว ปล่อยไว้
- สูตรคลองยังเป็นคะแนนปัจจัยทดลอง ไม่ใช่แบบจำลองไฮดรอลิก/ขอบเขตน้ำท่วมและยังไม่ backtest · ปั๊มนับจำนวนที่เดิน ไม่ได้วัดอัตราระบาย; DXS ไม่มีระดับตลิ่ง · C.35 JSON อนุญาตแล้วตาม D37 แต่ข้อมูลสำรองจะเปลี่ยนเมื่อผู้ใช้รัน `bkk-fetch` จากเครื่องในไทยเท่านั้น
- ข้อสังเกต: build ยังเตือน bundle `index` 606 KB + MapLibre 1,063 KB (gzip 176 + 286 KB); container ไม่ root และมีเพดานทรัพยากร ไม่มี port เปิด แต่ rootfs ยังเขียนได้และไม่ได้ drop capabilities — เป็น hardening ที่ทำเพิ่มได้ · รายละเอียดก่อนหน้าอยู่ใน `docs/agents-archive.md`

- **C.35 JSON/VPS**: อนุญาตใช้ตัวเลขที่หน้าเผยแพร่แสดงภายใต้ D35/D37 พร้อมเครดิตและลิงก์; `bkk-fetch` อ่านตอนผู้ใช้กดอัปเดตจากเครื่องในไทย ไม่มีการดึงอัตโนมัติ · VPS ใช้ไฟล์สำเนาล่าสุดถ้ายังไม่เกิน 36 ชั่วโมง · ตรวจระบบ/อัปเดต VPS แล้ว 2026-10-05 (ดู A6)
    // Wait for the current data chip to leave its loading state; the old `.source-times` element was removed when
    // the header was simplified (Codex M62).
    await expect(page.locator('.data-chip')).not.toContainText('กำลังโหลด…', { timeout: 30_000 });

## 2026-10-08 13:50 (Claude: ย้าย A6 เพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-04 21:15 ICT — คลอง กทม. + ลิงก์ Longdo Water (Claude, ผู้ใช้ให้อำนาจทำแทน Codex)
- `ref/canals.json` +50 คลอง กทม. (`bkk-*`, คลองที่มีสถานี DXS ≥2 · เส้น OSM จาก BBBike + OSM API ฝั่งตะวันออก, Overpass ใช้ไม่ได้จาก cloud) สร้างด้วย `ref_data/build_canals_bkk.py` (รันมือ) · canals-v6 เพิ่มปัจจัย `pumps` (สูบครบทุกเครื่อง +1) · ลิงก์ "ดูระยะถึงตลิ่งที่ Longdo Water ↗" ในหมุดระดับน้ำ กทม. และการ์ดหมุด (`longdo.ts`, ไม่ใส่ SDK เพราะเรียก API ThaiWater D27)
- ทดสอบ pytest/ruff/vitest167/tsc/prettier ผ่าน · consumer `test_archive_edges` ล้มในเครื่องทั้งบน main เดิม (สภาพเครื่อง) · ยังไม่ได้เห็นหน้าจอจริง (แผนที่ฐานไม่โหลดในเครื่อง cloud) · ต้อง deploy VPS เพื่อให้คลองขึ้นเว็บ
- **PC ผู้ใช้**: สคริปต์อัปเดต กทม. รันจาก clone แยก `~/.fontokmai/app` (pull ตาม main ทุกรอบ ห้ามแก้โค้ดในนั้น) · C.35 สำรอง D37 · ประวัติเต็ม `docs/agents-archive.md`
- ข้อจำกัด: DXS ไม่มีตลิ่ง คะแนนบอก "แรงกดดัน" ไม่ใช่ล้นจริง · คลองชื่อไม่ตรง OSM ไม่วาด (พระยาราชมนตรี คูน้ำวิภาวดี ฯลฯ)

#### 2026-10-04 19:54 ICT — กรองค่า C.35 และปิดรอบเว็บ/รีวิว (M61) (Codex)
- พบแถว Q ติดลบล่าสุดที่ไม่มีระดับน้ำอาจบังชั่วโมงเก่าที่ยังใช้ได้ · ปฏิเสธ Q ติดลบ/ไม่จำกัด/เกินช่วง float ก่อนเลือกชั่วโมง พร้อม regression tests · ยังไม่เรียก `bkk-fetch` ระหว่างรอผู้ใช้ตัดสินสิทธิ์ source (D27/D35)
- push `424844f`; CI `37202691126`, web `37202691149` (รวม WebKit/consumer E2E), Pages `37203235680` ผ่าน · production ไม่มี JS errors
- pipeline 324 tests, Vitest 166, Chromium regression 4 ผ่าน; `npm audit --omit=dev` 0 ช่องโหว่ · CLS production desktop แกว่ง 0.13–0.20, มือถือเครือข่ายช้า 0.042; main bundle 605 KB + MapLibre 1,063 KB
- VPS รอภายหลังตามผู้ใช้; ความแม่นยังไม่มี backtest · สิทธิ์ C.35 JSON ยังรอผู้ใช้ตัดสิน (C1)

#### 2026-10-04 18:56 ICT — แถบสรุป/CLS (M59–M60) (Codex)
- เว็บจริงก่อน M60: CLS desktop 0.277, มือถือ 0.083; แถบ 7 สถานะตัดบรรทัด และ feed ว่างถอดส่วนสูง 227 px · พับสถานะรองไว้ใต้ “ดูอีก N สถานะ”; ประกาศว่างยืนยันในพื้นที่คงที่ 84 px ไม่มีการ์ดซ้ำ
- M60 push `53e7843`; CI `37200918213`/web `37200918221`/Pages `37201527767` ผ่าน · พับสถานะรองแล้ว; M61 ปรับสถานะไม่มีประกาศเป็น 2 บรรทัดขั้นต่ำ 84 px และบอกขอบเขตข้อมูล ไม่สื่อว่าปลอดภัย
- ไม่เปลี่ยนสูตร; ความแม่นยังไม่มี backtest · รายละเอียด `private/handoffs/2026-10-04-codex-cls-m59.md`


## 2026-10-04 21:15 (Claude: ย้าย A6 เพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-04 18:45 ICT — GISTDA, M55, กล้อง DWR, C.35 ตัวเลขสำรอง (Claude)
- merged PR #3–#11: M55 สีนอกแถบสีไม่นับเป็นฝน · กล้อง DWR 128 ตัว `cctv/mjpeg/{code}` · GISTDA `floods/satellite.json` (สัญญา28) + ชั้นแผนที่ + การ์ดหมุด + "ที่ของฉัน" + overview `satellite_flood` · ท่วมซ้ำ `ref/flood_freq.json` (สัญญา29, `flood-freq` รันมือ) · คู่มือ `docs/apis/gistda.md` · DXS วันที่ พ.ศ. 29 ก.พ. · key GISTDA อยู่ VPS เท่านั้น
- C.35 ตัวเลขสำรอง: `bkk-fetch` ถามบริการ JSON ของหน้าศูนย์อุทกวิทยาฯ (ตอบเฉพาะในไทย, ต้องเปิดหน้าก่อนเพื่อคุกกี้ ไม่งั้น 401) → `bkk/rid_hydro.json` → `flow_backup_at` เมื่อรายงานไม่มีเลข (ดู `docs/sources.md`)
- **PC ผู้ใช้**: สคริปต์อัปเดต กทม. รันจาก clone แยก `~/.fontokmai/app` (`git pull --ff-only` ตาม main ทุกรอบ) ห้ามแก้โค้ดในนั้น · งานต่อ `docs/handoff-claude-2026-10-04.md`

## 2026-10-04 20:40 (Claude: ย้าย A6 เก่าสุดเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-04 11:47 ICT — ทวนสูตรและทยอยแก้ M52–M54 (Codex)
- M48/M49 เดิมแก้แล้ว; พบต่อ M52: ขึ้น9.6ซม.ถูกปัดเป็น10ก่อนให้คะแนน และไม่มีคู่ค่าวัดยังassessed=true → canals-v3 ใช้ค่าจริง/คู่เวลาเรียงถูก; testใหม่9กรณี ชุดคลอง17ผ่าน+ruff; สัญญา27/วิธีคิด/designแก้ตรงกัน ไม่เปลี่ยนschema
- M52 push446d766/CIผ่าน; M53 canals-v4 เพิ่มgapเมื่อข้อมูลบางส่วน/เวลาอนาคต ชุดคลอง21ผ่าน pushbfae8f5 · M54 ตรวจหน่วย/แกนเวลา/percentile ก่อนเผยแพร่ ทดสอบจำลอง13กรณี; รายงาน private/handoffs/2026-10-03-codex-formula-recheck.md (เก็บA6 21:32เดิม) · ความแม่นยังไม่ผ่านbacktest · รอCI/deploy

## 2026-10-04 (Claude ตามที่ผู้ใช้สั่ง: "ย้ายเฉพาะที่ไม่ได้ใช้งานแล้วจริงๆ")

### A6 บันทึก 2026-10-03 23:10 (Claude) งานเสร็จแล้ว ฉบับเต็มอยู่ใน private/handoffs/2026-10-03-claude-gates.md

#### 2026-10-03 23:10 ICT — ประตูน้ำ/คลอง D35 และปิดรีวิว M40–M51 (Claude)
- D35 9d9a6a8 + M48–M51 34d92e6 + 95103af (ฉบับเต็ม private/handoffs/2026-10-03-claude-gates.md) · M45 60d66e7 เรดาร์ล้มไม่ซ่อนประกาศ · M40 0120995 แถบสรุปไม่เขียวเมื่ออ่านสรุปไม่ได้ · M44 62ef3dd อำเภอจากกรอบ `areas.py` · M46 0b401e1 · M47 76c35bb sha/size (live) · M42 ef7d0b9 · M41 182282a CLS มือถือ 0.127→0.026
- **ทดสอบ** pytest/ruff, vitest161, consumer64/57, E2E108, consumer browser64 ผ่าน · CI ผ่าน · **Deploy** VPS 76c35bb, Pages · ทวนตามเกณฑ์: private/handoffs/2026-10-03-claude-review-fixes.md (M44 ไม่ตัดจุดใกล้เส้น มีเหตุผล)

### C2 ข้อ 1–15 รีวิว/งานที่ปิดแล้ว (M13–M39 และทวนงาน 1–2 ต.ค.)

- **ทำแล้ว 2026-09-27**: รีวิว DXS/หมุด/GloFAS/ภาษา/SEO/กล้อง/สิทธิ์ → M13–M22 (แก้แล้ว) · รายงาน `private/handoffs/2026-09-27-codex-*.md`
- **2026-09-28 ข้อ 1–5 รีวิวแล้ว** (สรุป เกณฑ์ สสน. M17–M22 การเข้าถึง แผนวัดความแม่น) → M23–M28 Claude แก้แล้ว `9d9d5d0` · รายงาน `private/handoffs/2026-09-28-codex-overview-review.md`
6–9. **ปิด M23–M34 ตามเกณฑ์เดิมแล้ว 30 ก.ย.** เครื่องสูบ/เรดาร์/restore/retention/backup/มือถือผ่าน ดูรายงาน29–30ก.ย.; งบรวมเพิ่มเติม M36 แก้แล้ว 1 ต.ค.
10. **รีวิวระบายน้ำ fdc301a แล้ว** เพิ่ม consumer ตรวจ baseline/เกณฑ์/null/วันที่/schema/summary/UI ผ่าน; เทียบรายวันตามรอบผู้ใช้กด ไม่ใช่แผนระบายหรือเวลาน้ำถึง
11. **M35 Codexแก้ตามD34** ถอด expected-failureแล้ว · **M36 Codexแก้ตามD34** งบรวมคลัง ผ่าน260tests; CCTV/ข้อมูลเส้นท้ายน้ำยังตามแผนใน `private/handoffs/2026-09-30-codex-review.md`, `docs/sources.md` §14

12. **M37 แก้แล้ว 1 ต.ค.** `live-smoke.mjs` ใช้ `map-surface` และรอ `aria-busy=false`; รันกับเว็บจริงdesktop/Pixel7ผ่าน
13. **ทวนงาน 1 ต.ค.**: กันข้อมูลค้าง (`950994a`, `8305881`: init, git ไม่ทำงานเบื้องหลัง, restart เมื่อ publish ล้ม 3 รอบ/pids ≥ 80%) · ลบข้อมูลเองตามขั้นดิสก์ 80/85/90% (`ebb9802`) · ตัดการ์ดสองใบ (`96a2673`) · M38 ที่ Claude commit แทนพร้อมแก้ test 2 จุด (`0f7e971`)

14. **ปิด M38/M39 แล้ว 1 ต.ค.** ทวน0f7e971/d016f56/d07ddbfและเพิ่มกันชุดเดิมว่าง/บางส่วน/วันที่สับสน; ผลโค้ด/ข้อมูลจริง/PagesในA6และhandoffเขื่อน

15. **ทวนงาน 1–2 ต.ค.** `04ba201`…`b392ff9`: สัญญาข้อ 20 (`kind`), 21 (`area_code`, `earlier`), 22 (`ref/boundaries.json`), 23 (`ref/river_lines.json`) · ที่ของฉันบรรทัดเดียวไม่บอก “ปลอดภัย” · ป้าย “ใหม่”/เพิ่ม-ลด นับจากที่การ์ดแสดง · หมุดร้ายแรงนอกกลุ่ม (popup/คีย์บอร์ด) · consumer specs ที่ Claude แก้ตามคำขอผู้ใช้

### C1 บรรทัดประวัติที่ทำแล้ว 2026-09-28

- ทำแล้ว 2026-09-28: Search Console/Bing ยืนยันและส่ง sitemap · กรมอุตุฯ ไม่ให้ token NWP (ตัดออกจากแผน)

### C1 ข้อความเดิมก่อนแก้ (GISTDA สมัครแล้ว)

- **เลือกสมัครเพิ่มได้ (Codex ตรวจ 2026-09-26)**: [Google Flood Forecasting API](https://developers.google.com/flood-forecasting) มีลิงก์ waitlist ทางการ ฟรี/CC BY 4.0 สำหรับพยากรณ์น้ำท่วมแม่น้ำรวมไทย; หรือ [GISTDA API Gateway](https://api-gateway.gistda.or.th) สำหรับ Disaster Platform (ต้องตรวจสิทธิ์เผยแพร่ที่อนุมัติ และไม่ถือว่าได้เช็คน้ำด้วย) · รายละเอียด `docs/sources.md` ข้อ 10.4–10.5; ผู้ใช้ตัดสินและสมัครเอง ไม่ผูกบริการเสียเงิน/บัตรตาม D12

### D ข้อที่เสร็จแล้ว

1. (เสร็จ) เว็บแผนที่เป็นหลักพร้อมประกาศ เรดาร์ กล้อง หมุด ค้นถนน และค้นหาสถานที่ (D29)

### D ข้อที่เสร็จแล้ว

2. (เสร็จ รอ Codex ทวน) แก้ M1–M3 และแถบเลื่อนเวลา + พยากรณ์ฝน 72 ชม./7 วัน (Open-Meteo)

### D ข้อที่เสร็จแล้ว (GISTDA ทำแล้ว 2026-10-04 PR #4–#6)

3. Claude: ชั้นพื้นที่น้ำท่วมจากดาวเทียม GISTDA ถ้าผู้ใช้สมัคร key

## 2026-10-17 (Claude: ย้าย A6 เก่าสุดเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-10-09 11:10 ICT — แก้ตัวเลขสำรอง C.35 ค้างเกิน 36 ชม. (Claude)
- `write_snapshot` เขียนไฟล์ที่เผยแพร่ลง `out` ที่รอบถัดไปอ่าน: เลขสำรองที่เติมครั้งเดียวจึงไม่หมดอายุ (เห็น C.35 เลข 7 ต.ค. 16:00 ค้าง 42 ชม.) · `with_backup` ถอดเลขสำรองเดิมก่อนตัดสินใหม่ทุกรอบ + test

#### 2026-10-09 15:00 ICT — เรดาร์: เริ่มรอบทันทีเมื่อกรมอุตุฯ ปล่อยภาพ (Claude, ผู้ใช้ขอ)
- วัด: กรมฯ ปล่อยภาพ 15 นาทีราว 12 นาทีหลังเวลาภาพ (5 ภาพ 11.8–12.0) แต่รอบ :03/:18/:33/:48 รอเพิ่ม ~6 นาที (7 วัน: 487/510 รอบได้ภาพอายุ 15–19 นาที) · b15fb85: `run_forever(ready=…)` ถามทุกนาที, `tmd_radar.new_frame_listed` อ่านรายการภาพเฉพาะ 10–30 นาทีหลังเวลาภาพถัดไป, รอบตามตารางที่ห่าง <10 นาทีถูกข้าม (ยังราว 4 รอบ/ชม.), เช็กล้ม = ไม่พร้อม, การรอนับเวลาที่หลับด้วย (เทสต์นาฬิกาหยุด)
- pytest ทั้งหมด + ruff + consumer 57 ผ่าน · CI ci ผ่าน · deploy VPS b15fb85 14:41: รอบ early 14:41:53 (ภาพ 14:30 อายุ 11 นาที) และ 14:57:08 (ภาพ 14:45 อายุ 12) ข้ามรอบ 14:48 · เว็บจริงเห็นภาพ 14:45 ตอน 14:57:47 (อายุ 12 นาที เดิม 18–35)

## 2026-12-25 (Claude: ย้าย A6 เก่าเพื่อให้ AGENTS.md ไม่เกิน 32 KiB)

#### 2026-11-02 18:30 ICT — script อัปเดต DXS ขึ้น error ทุกรอบ และอีเมล Pages ล้ม (Claude, ผู้ใช้ถาม)
- `getNews` ล้มทุกรอบตั้งแต่ 2026-10-28 (log บนเครื่องผู้ใช้: 10-28 "contract mismatch" แล้วตั้งแต่ 10-29 "Error in deserializing body of reply message for operation 'getNews'") · คำขอไม่มีพารามิเตอร์ ตรงกับ WSDL สาธารณะ จึงเป็นปัญหาในเซิร์ฟเวอร์ของ กทม. · ส่วนอื่นส่งครบ · เว็บแสดงสรุปสถานการณ์เฉพาะฉบับวันนี้ที่มีฝน ฉบับ 27 ต.ค. จึงไม่ขึ้น
- 58ebc6e: `bma_dxs.problem_th()` บอกส่วนที่ล้มเป็นคำไทย ระบุว่าเป็นฝั่ง กทม. หรือเน็ต และตัด "getNews: getNews" ซ้ำ · `bkk-fetch` ใช้ใน `message` (script บนเครื่องผู้ใช้ pull โค้ดทุกรอบจึงได้เอง) · pytest ทั้งหมด + ruff ผ่าน · CI ci ผ่าน
- 2026-11-06 ผู้ใช้ถามซ้ำ (getNews ยังล้ม): 867df29 `problem_kind`/`worth_retrying` · ส่วนที่เซิร์ฟเวอร์ กทม. ล้มเป็นหมายเหตุ "ไม่ต้องทำอะไร" ไม่มีรายละเอียดอังกฤษที่ถูกตัดกลางคำ · `bkk-fetch` exit 1 เฉพาะเมื่อรันใหม่อาจได้เพิ่ม (script จึงไม่ขึ้น "ดึงได้ไม่ครบทุกชุด") · `ok` ใน JSON ยังบอกว่าชุดไม่ครบ · pytest + ruff + CI ci ผ่าน
- อีเมล "Deployment request failed … in progress deployment" มาจาก pages build and deployment ของ repo ข้อมูล (เป็นของ GitHub เอง): 2026-11-01 15:13–16:58 ICT GitHub เริ่มงานช้าไปราว 1 ชม. งานเก่ากับใหม่จึงซ้อนกันและล้ม 3 ครั้ง (ก่อนหน้านี้ 10-04 และ 10-14 ครั้งละ 1) · VPS push รอบละครั้งตามปกติ ฝั่งเราไม่มีอะไรต้องแก้ · ปิดอีเมลได้ทางเดียวคือผู้ใช้ปิดอีเมลของ Actions ในการตั้งค่า GitHub
