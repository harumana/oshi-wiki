# sources — 방송 원자료 메모

`articles/<id>.json`과 `data_members.json`의 `src`가 가리키는 근거를 모아 둔 폴더입니다.

- `<id>-all-talks.md` : 그 멤버 방송 자막에서 뽑은 사담·타임스탬프·발언 원문
- `<id>-YYYY-MM-DD.md` : 특정 회차를 정독한 기록
- `<id>-profile-patch.json` : 프로필 항목 보강 패치(적용 후보)

새 근거를 모을 때는 회차 번호·날짜·타임스탬프를 남기고, 일본어 발언은 원문과 한국어 풀이를 함께 적습니다.
위키 본문(`articles/`)에는 이 폴더에서 확인한 내용만 `src`와 함께 반영합니다.
