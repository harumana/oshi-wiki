# 최애 위키 (oshi-wiki)

니지산지 최애 9인(하루 · 마나 · 타이가 · 써니 · 카나에 · 카나토 · 세라프 · 뤼에르 · 로뷔스트)의
프로필·방송 사담·관계 마인드맵·비교표·방송 해설을 한 화면에서 보는 정적 위키입니다.
백엔드 없이 GitHub Pages에서 바로 열립니다.

- 사이트: <https://harumana.github.io/oshi-wiki/>
- 원본 미니앱: 피클 `최애 위키` (같은 데이터를 씁니다)

## 폴더 구조

| 경로 | 내용 | 고쳐도 되나 |
| --- | --- | --- |
| `data_members.json` | 9인 프로필(항목별 값·출처) | ✅ 여기를 고친다 |
| `data_episodes.json` | 방송 회차 목록·해설 본문 | ✅ |
| `data_glossary.json` | 니지산지 용어 사전 + 관계 마인드맵(`relations`) | ✅ |
| `articles/<id>.json` | 인물별 장문 문서(개요·방송·밈·에피소드·관계·의상·음악) | ✅ |
| `sources/<id>-all-talks.md` | 방송 자막에서 뽑은 원자료 메모(근거) | ✅ |
| `app.html` | 화면(HTML/CSS/JS). 손대지 않는 것이 원칙 | ⚠️ UI 개편은 따로 |
| `build.py` · `oshi-static.js` | 정적 번들 빌드 스크립트 | ⚠️ |
| `docs/` | **자동 생성 결과**(Pages가 서비스하는 폴더) | ❌ 직접 수정 금지 |

`app.html`은 피클 미니앱의 `index.html`과 같은 화면입니다. `docs/index.html`은 `app.html`에
초기 데이터와 `oshi-static.js`(피클 백엔드의 `api/...` 호출을 `data/...` JSON으로 바꿔 주는 로더)를
붙여 `build.py`가 만듭니다.

## 고치는 방법

1. `data_members.json` · `data_episodes.json` · `data_glossary.json` · `articles/*.json` · `sources/*.md` 중
   해당 파일을 고칩니다. 값에는 가능하면 `src`(방송 회차·날짜·타임스탬프)를 함께 남깁니다.
   확인되지 않은 값은 추측하지 말고 `기록 없음`으로 둡니다.
2. `python3 build.py` — `docs/`가 다시 만들어집니다.
3. `docs/`까지 같이 커밋합니다. (main에 소스가 push되면 GitHub Actions가 `docs/`를 자동으로 다시 빌드합니다.)

### PR로 보낼 때

- 브랜치 하나에 한 사람(또는 한 회차)씩: 예) `mana/asakatsu-38`, `haru/talks-1116`
- 소스 파일과 `docs/` 빌드 결과를 같은 PR에 넣으면 머지 후 바로 사이트에 반영됩니다.
- 파일 형식은 기존 파일을 그대로 따르면 됩니다(아래 표).
- 긴 논의는 Issue에 남깁니다.

### 파일 형식

`data_members.json` — `{"members": [...]}`, 멤버 객체:
`id`(파일 이름과 같은 영문 키) · `name_ko` · `name_ja` · `name_en` · `call`(부르는 이름) · `emoji` ·
`color` · `unit` · `tagline` · `one_line` · `intro` · `keywords[]` · `regular_shows[]` ·
`profile[]` → `{group, items[] → {k(항목), v(값), src(출처)}}`

`articles/<id>.json` — 인물 장문 문서:
`updated` · `lead` · `overview[] → {h, p}` · `quick[] → {k, v}` ·
`streaming → {lead, items[] → {h, p}}` · `memes[] → {term, ja, desc, origin}` ·
`episodes[] → {date, title, body, q, q_ko, src, url}` · `relations[] → {name, ja, role, desc}` ·
`visual → {lead, outfits[]}` · `music → {lead, original[], covers[], albums[], lives[]}` · `sources[] → {label, url}`

`data_episodes.json` — `{"episodes": [...]}`, 회차 객체:
`id` · `member`(멤버 id) · `show` · `no` · `date` · `weekday` · `title` · `title_ja` · `duration` ·
`videoId` · `status`(`full`/`partial`/`notes`/`index`/`none`) · `status_label` · `source` · `lead` ·
`sections[] → {h, body}` · `quotes[] → {ja, ko, note}` · `terms[] → {term, desc}` · `people[]`

`data_glossary.json` — `{"glossary": [...], "relations": {...}}`,
용어 `{term, ja, cat, desc}`, 관계도 `nodes[]` · `edges[] → {a, b, label}` · `legend[]`.

## 데이터 규칙

- 한국어 우선. 일본어 원문은 보조로 병기하고, 한자만 단독으로 두지 않습니다.
- 관계는 실제 합방·공식 유닛처럼 확인된 접점만 잇습니다.
- 출처는 방송 자막·공식 프로필을 1차로 하고, 외부 위키 번역만으로 채우지 않습니다.
- `build.py`는 공개에 부적절한 개인 표현을 중립 문장으로 바꿔 내보냅니다(`SCRUB` 목록).

## 로컬에서 보기

```bash
python3 build.py
cd docs && python3 -m http.server 8000
# http://localhost:8000
```

비공식 팬 위키입니다. 각 방송·이미지·캐릭터의 권리는 원 권리자에게 있습니다.
