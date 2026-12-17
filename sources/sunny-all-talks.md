# 써니 브리스코(Sonny Brisko) — 전 채널 방송 사담 추출 노트 (2026-12-06)

이 문서는 **유튜브 방송 자막(스크립트 패널) 원문**에서 직접 읽은 사담·일화·취향·말버릇·관계 발언을 모은 1차 사료 모음이다.
영어 방송은 영어 원문을 그대로 두고 한국어를 붙였다. 자동 자막(ASR)의 오인식·오탈자는 원문에 그대로 두었고, 뜻이 분명한 것만 옮겼다. 추측으로 메우지 않았다.

---

## 0. 조사 범위와 자막 확보 경로

### 0-1. 채널 전체 목록 (2026-12-06 수집)

| 구분 | 편수 | 비고 |
|---|---|---|
| 스트림(/streams) | 850 | 2022-02 데뷔(첫 방송) ~ 2026-12-05, 제목·길이 전량 수집 (합계 약 3,728시간) |
| 그중 잡담·기념성 | 43 | 제목에 ZATSU/ZATSUDAN/ZATSUWAN/YAP/TALK/CHAT/ANNIVERSARY/BIRTHDAY/日本語雑談 포함 |
| 가장 오래된 스트림 | `Tt6RAjao8xs` | 【DEBUT STREAM】BREACH【NIJISANJI EN | Sonny Brisko】(1436초) |

- 목록 원본: `handoffs/🌞-써니-카나에-방송-사담-추출/work/SonnyBrisko_streams.txt` (videoId·길이·제목 850줄)
- 채널의 절반 이상이 게임 방송이고, 잡담은 `ZATSU`·`ZATSUDAN`·`YAPYAP`·`日本語雑談`이라는 제목으로 따로 나간다. 2022년에는 거의 매주 `ZATSUDAN`, 2024년 이후에는 `日本語雑談`과 기념 잡담이 늘었다.
- 2026년 11월에는 `#DistrictV2`라는 이름으로 연속 방송을 했다. 목록에서 DAY 2·3·4·5·6·7·8·10·11·12 제목을 확인했고(제목마다 'smile' 포함), DAY 1·9는 번호가 붙은 제목이 보이지 않았다.

### 0-2. 자막 확보 경로 (실측)

- `yt-dlp`는 **목록(flat playlist)만** 성공. 개별 영상 메타데이터는 `Sign in to confirm you're not a bot`으로 막힌다.
- **성공 경로**: 로그인된 원격 브라우저 → `watch?v={ID}` → 설명 `더보기` → **`스크립트 표시`** → `.ytwTranscriptSegmentViewModelHost` 세그먼트 읽기. 3시간 방송은 약 1,300세그먼트로 전문이 한 번에 렌더된다.
- 날짜는 같은 페이지의 `실시간 스트리밍 시작일`로 확인했다.

### 0-3. 이번에 판독한 방송

| 날짜 | 방송 | 길이 | videoId | 판독 |
|---|---|---|---|---|
| 2022-09-07 | 【日本語雑談】お話しようよ | 3:16:03 | ymuB-73MTKY | 대부분(일본어 자동자막) |
| 2023-03-01 | 【ZATSUDAN】celebrating 1 year together | 2:29:34 | ccyZMRcVhaw | 앞 1/4 + 결말 + 중간 일부 |
| 2025-02-26 | BIG 3 YEAR ANNIVERSARY + OTSU OVERTURE | 3:04:33 | ujK44RKjM-A | 앞 1/4 + 결말 |
| 2024 | 【TADAIMA】RETURN of ZATSU | 2:53:42 | GdU7Msukxec | 목록만 |
| 2026-02-24 | 【#NOCTYX4thAnniversary】backseat knockers | 2:49:48 | OrsuSLoW-Q8 | 목록만(게임 합방) |

---

## 1. 2023-03-01 1주년 ZATSUDAN — 데뷔 전의 삶과 데뷔 무대

`ccyZMRcVhaw` · 2:29:34 · 조회 36,374 · 설명 "do you remember"

### 1-1. 니지산지에 오기 전 — 「가장 좋은 상태가 아니었다」
- **12:36~13:18** 「before I joined niji Sanji um I was looking for an opportunity just like the one given to me by Niji Sanji. I gotta be real, wasn't in the best place, in a lot of ways, you know emotionally, financially, uh mentally, all these things」
  → "니지산지에 오기 전에, 니지산지가 준 것 같은 기회를 찾고 있었어. 솔직히 말하면 가장 좋은 상태가 아니었어. 여러 면에서 — 정서적으로, 경제적으로, 정신적으로, 다." https://youtu.be/ccyZMRcVhaw?t=756
- **13:24~13:52** 「it was looking for something that would allow me to express myself to more people and create something and share something, and in doing that have a community that would support me」
  → "더 많은 사람에게 나를 표현하고, 뭔가를 만들고 나누고, 그러면서 나를 지지해 줄 커뮤니티를 갖게 해 줄 무언가를 찾고 있었어." https://youtu.be/ccyZMRcVhaw?t=804
- **14:00~14:27** 「I didn't get this emotionally in my interview. I was very upfront and I had my necktie on. I said yes I am here to do exactly what you want for me, Mr. [ASR: tasmi]. I'm here to take orders. This necktie, consider it a leash chaining me to your company for as long as you need me, and when you're done with me I'm ready to be disposed of like the dog I am」
  → "면접에서는 이렇게 감정적이지 않았어. 아주 단도직입적이었고 넥타이도 매고 있었지. '네, 저는 당신이 원하는 걸 정확히 하러 왔습니다. 명령을 받으러 왔습니다. 이 넥타이는 목줄이라고 생각하세요, 필요하신 동안 회사에 저를 묶어 두는. 그리고 다 쓰시면 저는 개처럼 처분될 준비가 되어 있습니다.'" (농담) https://youtu.be/ccyZMRcVhaw?t=840
- **14:35~15:01** 「I wasn't doing so hot before I came into Niji Sanji for like a few years, and then I was looking for something just like this. I wanted to have a platform where I could express myself and create」
  → "니지산지에 오기 전 몇 년은 그렇게 잘 풀리지 않았어. 그래서 딱 이런 걸 찾고 있었어. 나를 표현하고 만들 수 있는 플랫폼을 갖고 싶었어." https://youtu.be/ccyZMRcVhaw?t=875

### 1-2. 데뷔 무대 — 「가장 열심히 만든 영상」
- **17:56~18:26** 「my debut stream, there was a lot of work put into that. The little movie that we made — I was putting so much work into that, I'd never worked on something so hard maybe in my whole life」
  → "데뷔 방송에는 정말 많은 작업이 들어갔어. 우리가 만든 그 짧은 영화에 엄청난 공을 들였는데, 아마 인생에서 그렇게 열심히 한 일이 없었을 거야." https://youtu.be/ccyZMRcVhaw?t=1076
- **18:35~18:57** 「I had friends and my wavemates helping me with various things, and I thought it turned out really well … I was really proud of it and I still am」
  → "친구들과 웨이브메이트들이 여러 가지로 도와줬고, 정말 잘 나왔다고 생각해. 자랑스러웠고 지금도 그래." https://youtu.be/ccyZMRcVhaw?t=1115
- **20:11~21:46** 「when I came in I thought, what if I don't want it to be easily digestible? What if I did something really crazy and I didn't even introduce myself … then in a meeting before debut they gave us a flowchart, this is how we would like your debut streams to go … and when I saw that I thought, maybe I'll just do what they want me to do and follow the path that's laid out for me. It'll be a lot easier that way. So I did that」
  → "데뷔할 때 '쉽게 소화되는 소개'를 하기 싫으면 어떡하지, 나를 소개조차 안 하는 미친 짓을 하면 어떡하지 하고 생각했어. 그런데 데뷔 전 미팅에서 '이렇게 진행해 주세요' 하는 흐름도를 받았고, 그걸 보니 '그냥 시키는 대로 하자, 놓인 길을 따르자, 그게 훨씬 쉽겠다' 싶어서 그렇게 했어." https://youtu.be/ccyZMRcVhaw?t=1211
- **21:55~22:30** 「I still to this day think, what if … there's not really any point at this point, it's too late. It's like saying 'I could have got that hole in one if I had moved my golf club slightly to the left'」
  → "지금도 '만약에'를 생각해. 하지만 이 시점에 의미는 없어, 이미 늦었으니까. '골프채를 조금만 왼쪽으로 휘둘렀으면 홀인원이었는데' 하는 것과 같아." https://youtu.be/ccyZMRcVhaw?t=1315
- **22:37~23:07** 「what isn't pointless is taking that same sort of passion and idea and implementing it some other way … after debut I tried to sort of impart some of those ideas in other ways」
  → "의미 있는 건, 같은 열정과 아이디어를 다른 방식으로 구현하는 거야. 데뷔 후에 그런 아이디어를 다른 방식으로 전하려고 했어." https://youtu.be/ccyZMRcVhaw?t=1357

### 1-3. 마무리 — 「내 인생 최고의 해」
- **2:26:15~2:26:41** 「it's been a wild year. A lot of things happened, a lot of good things, a few bad things, but it's mostly been all good things, and for all the bad things it's still the best year of my life so far」
  → "정신없는 한 해였어. 좋은 일도 많고 나쁜 일도 조금 있었지만 대부분 좋았어. 나쁜 일까지 다 합쳐도, 지금까지 내 인생 최고의 해야." https://youtu.be/ccyZMRcVhaw?t=8775
- **2:27:01~2:27:42** 「I don't want to make anyone seem like they need to commit themselves to being a viewer … if you could even drop in for just a little bit when you have free time, that's already a lot」
  → "꼭 시청자가 되겠다고 결심해야 하는 것처럼 만들고 싶지는 않아. 시간이 날 때 잠깐 들러 주는 것만으로도 충분히 큰 일이야." https://youtu.be/ccyZMRcVhaw?t=8821

---

## 2. 2025-02-26 3주년 + OVERTURE 후기 — 「3년, 그리고 무대」

`ujK44RKjM-A` · 3:04:33 · 조회 33,909 · 설명 "phew!"

### 2-1. 데뷔 기대와 실제 — 「이렇게 큰일이 될 줄 몰랐다」
- **10:16~10:57** 「there's a big shoe to fill, the expectations. I didn't think it would be that big of a deal when I first debuted … I love Niji Sanji since a long time ago, I'm gonna join Niji Sanji and see how that goes … probably have a very small but hopefully dedicated audience. I come in the first stream, there's so many people. I just never expected the kind of reception that we got」
  → "기대치라는 큰 신발을 신어야 했어. 데뷔할 때는 그렇게 큰일이 될 줄 몰랐어. '나는 니지산지를 오래 좋아했으니까 들어가서 해 보자, 아마 작지만 충실한 시청자층이 있겠지' 했는데, 첫 방송에 사람이 엄청 많더라. 그런 반응은 전혀 예상 못 했어." https://youtu.be/ujK44RKjM-A?t=616
- **11:06~12:10** 「I could not keep up with it mentally and physically … I never ever knew what to say ever for the first maybe half a year」
  → "정신적으로도 신체적으로도 따라갈 수 없었어. 처음 반년쯤은 무슨 말을 해야 할지 전혀 몰랐어." https://youtu.be/ujK44RKjM-A?t=666
- **12:33~13:04** 「I feel like I'm more nervous coming into the stream today than I was going out to the live crowd of a thousand people to perform songs and dance … that was a show, we had it structured and I knew what my role was. Right now I don't know what I'm supposed to say exactly」
  → "오늘 방송이, 천 명 관객 앞에서 노래하고 춤춘 라이브보다 더 떨려. 그건 쇼였고 구조가 있었고 내 역할을 알고 있었으니까. 지금은 정확히 무슨 말을 해야 할지 모르겠어." https://youtu.be/ujK44RKjM-A?t=753
- **15:27~16:06** 「I never thought that I would be this into the singing part of it … I never thought it would be such a huge part of my workload」
  → "노래 쪽에 이렇게 빠질 줄 몰랐어. 내 일과에서 이렇게 큰 비중을 차지할 줄은." https://youtu.be/ujK44RKjM-A?t=927
- **17:07~17:15** 「I just almost feel like a fraud … I don't think I could compare it to someone like Marine and Ike Eveland … their passion for it」
  → "거의 사기꾼이 된 기분이야. 마린이나 아이크 에벌랜드 같은 사람들과 비교할 수 없어. 그 사람들의 열정에는." https://youtu.be/ujK44RKjM-A?t=1027

### 2-2. OVERTURE 무대 뒤 — 호텔 3일, 동료들
- **2:50:22~2:50:55** 「locked in the hotel for 3 days but I was still able to see some of the boys in the hotel … saw Luca and Dopey for the first time in a while … we had some good times in the hotel, playing Smash Brothers, getting rowdy, having some boy time」
  → "호텔에 3일 갇혀 있었는데 그래도 호텔에서 동료들을 만났어. 루카와 도피오를 오랜만에 봤고, 스매시브라더스를 하면서 떠들고 '남자들 시간'을 보냈어." https://youtu.be/ujK44RKjM-A?t=10222
- **2:51:02~2:51:49** 「it's kind of sad that I didn't really have anything going on in NijiFes … I thought I would be too busy and too nervous, dying from OVERTURE preparation … but I'm kind of regretting it now」
  → "니지페스에서 내가 할 게 별로 없었던 건 좀 아쉬워. 오버추어 준비로 너무 바쁘고 떨려서 다른 기획은 못 할 거라 생각했는데, 지금은 좀 후회해." https://youtu.be/ujK44RKjM-A?t=10262
- **2:52:53~2:53:35** 「I think we got to see Voltaction actually the night before … they said it was great, they sang their hearts out and they danced their hearts out … I thought, damn, I can't wait to get up there myself」
  → "전날 볼텍션 공연을 봤어. 정말 좋았다고, 마음껏 노래하고 춤췄다고 하더라. '나도 빨리 저 무대에 서고 싶다'고 생각했어." https://youtu.be/ujK44RKjM-A?t=10373
- **2:54:21~2:56:01** 「I finally got to do Mass Destruction … we actually were thinking about doing Mass Destruction for Summer Jam but we weren't able to get the okay … I invited [동료] to sing for Mass Destruction … the visuals looked like it came straight out of Persona 3, the Velvet Room」
  → "드디어 'Mass Destruction'을 했어. 서머잼 때도 하려 했는데 허가가 안 났었거든. 이번에 동료를 초대해 함께 불렀어. 영상이 페르소나 3에서 나온 것 같았어, 벨벳룸처럼." https://youtu.be/ujK44RKjM-A?t=10461
- **2:57:04~2:58:34** 「another one I was really happy about was [空想ルンバ] with Rosemi … we had our cover of Ringo Mogi-re Beam, which is the third OP of Sayonara Zetsubou Sensei, so we had to bring it back with the second OP … as we were rehearsing the performance sort of evolved into a little bit of a story … I'd be a little creepy, spread it on a little thick, and she would reject me and be disgusted. It's all an act」
  → "로제미와 함께한 곡도 정말 기뻤어. 우리가 '사과 따기 빔'(절망선생 3기 OP)을 커버했으니 2기 OP로 이어 가야 했어. 리허설하면서 공연이 자연히 작은 이야기가 됐어. 내가 살짝 creepy하게 다가가면 그녀가 '싫어' 하고 물러나는. 물론 다 연기야." https://youtu.be/ujK44RKjM-A?t=10624
  (자막의 곡명은 `kuso Roomba`로 잡히는데, 절망선생 2기 OP '空想ルンバ'를 가리키는 것으로 보인다 — **추정**.)

### 2-3. 게임 취향 — 「모든 적을 한 번씩은」
- **45:07~49:05** 「the thing about Souls games is that you don't actually need to defeat every single enemy … but even though you can avoid them, I want to defeat them at least once … I only want to defeat the final boss after I've completed everything else in the game」
  → "소울류는 모든 적을 잡을 필요는 없어. 피할 수 있는데도 나는 최소 한 번은 잡고 싶어. 모든 걸 다 끝낸 뒤에야 최종 보스를 잡고 싶어." https://youtu.be/ujK44RKjM-A?t=2707
- **45:54~46:28** 「I want to check out every area at least once … makes me want to scour every inch of the map」
  → "모든 지역을 한 번씩은 봐야 해. 지도의 구석구석을 다 훑고 싶어져." https://youtu.be/ujK44RKjM-A?t=2754
- **33:31~33:48** 「Bug Fables … I think we really squeezed out as much as we could out of that game … close to 40 hours」 → "버그 파블스는 그 게임에서 뽑아낼 걸 다 뽑았어. 40시간 가까이 했어." https://youtu.be/ujK44RKjM-A?t=2011
- **35:41~36:06** 「my voice acting hasn't been going anywhere recently … I don't want to say that it's not an interest or a passion of mine anymore, but I feel like it hasn't been very fruitful … I definitely want to keep working at it」 → "요즘 성우 연기가 나아가고 있지 않아. 흥미가 아니라거나 열정이 아니라거나 그런 말은 하고 싶지 않지만, 결실이 별로 없다고 느껴. 그래도 계속 해 나가고 싶어." https://youtu.be/ujK44RKjM-A?t=2141

### 2-4. 일본어·일상 디테일
- **34:02~34:17** 「I'm never in one place … I sort of all over the place lately」 → "요즘은 한 곳에 머무는 일이 없어, 정신이 사방에 흩어져 있어." https://youtu.be/ujK44RKjM-A?t=2042
- **27:18~27:28** 「do you get cold when you're anxious, is that a real thing?」 → "긴장하면 몸이 추워지는 거, 진짜 그런 거야?" — 방송 중 몸이 추워 겉옷을 꺼내 입는 장면(26:45~27:03). https://youtu.be/ujK44RKjM-A?t=1638
- **25:23~26:04** 후지Q의 귀신의 집에 **건물을 통째로 빌려** 들어간 이야기 「when we got to go to the haunted house at Fuji-Q we had the whole place by ourselves … no distractions, at our own pace」 → "후지Q 귀신의 집은 우리만 쓸 수 있었어. 방해도 없고 우리 속도로." https://youtu.be/ujK44RKjM-A?t=1523
- **40:23~41:09** 지난 1년 커버 정리 「Sandong(サンドリヨン), Ringo Mogi-re Beam, Bling-Bang-Bang-Born … three covers right」 → "상드리용, 사과 따기 빔, 블링뱅뱅본. 세 곡이네." https://youtu.be/ujK44RKjM-A?t=2423

---

## 3. 2022-09-07 일본어 잡담 — 「일본어로 이야기하자」

`ymuB-73MTKY` · 3:16:03 · 조회 138,519 · 제목 원문 「【日本語雑談】お話しようよ」 · 설명 "サニーはおしゃべりが大好きなんだ"

이 방송은 대부분 일본어로 진행됐고, 자동 자막도 일본어로 잡혔다. 아래 원문은 자동 자막 그대로다(오인식 많음).

### 3-1. 일본어가 녹슬었다는 고백
- **5:08~5:17** 「久しぶりに日本語でしゃべりますので、すごく緊張しておりますが」
  → "오랜만에 일본어로 이야기하니까 엄청 긴장됩니다." https://youtu.be/ymuB-73MTKY?t=308
- **6:56~7:20** 「最近はですね、俺の日本語能力が非常に低下している感じがします」「この通りにうまく日本語が話せません状態になってますので、久しぶりに日本語雑談をしようかなと」
  → "요즘 제 일본어 능력이 아주 떨어진 느낌이에요. 보시다시피 일본어를 잘 못 하는 상태라서, 오랜만에 일본어 잡담을 해 볼까 하고요." https://youtu.be/ymuB-73MTKY?t=416
- **14:11~14:43** 「別に日本語を話す必要がないけど、俺は話したいです。日本の方々と仲良くしたいです。配信上でもこれからの人生でも仲良くしていきたいから、日本語もっと勉強しなくてはと思っています。思ってるのに最近は全然勉強してないので」
  → "딱히 일본어를 말할 필요는 없지만, 나는 말하고 싶어요. 일본 사람들과 친해지고 싶어요. 방송에서도 앞으로의 인생에서도 친하게 지내고 싶으니까 일본어를 더 공부해야겠다고 생각해요. 그렇게 생각하면서도 요즘은 전혀 안 하고 있어서." https://youtu.be/ymuB-73MTKY?t=851
- **15:03~16:26** 「ニジサンジデビューする前は、ほぼ毎日ではないかな、毎週何回くらいは、日本のアニメやら日本語配信だとか、いろいろな形で日本語を吸収していたのですが、最近はあんまり」「配信してない時はほぼ配信に関する何かをやってるし、それか休憩とかリアルのことで体がいっぱいなんだよ」
  → "니지산지 데뷔 전에는 거의 매일은 아니어도 매주 몇 번씩 일본 애니나 일본어 방송 같은 걸로 일본어를 흡수했는데, 요즘은 별로예요. 방송하지 않을 때는 거의 방송 관련된 걸 하고 있거나, 쉬거나 현실 일로 몸이 꽉 차 있어서." https://youtu.be/ymuB-73MTKY?t=903

### 3-2. 호주 생활 — 생선이 비싼 이유
- **30:16~32:27** 「こちらの生の魚ってさ、手に入りづらいよね」「オーストラリア、値段としても結構高いし」「日本はいいんだね、魚の市場がいっぱいある」
  → "이쪽 생선은 구하기 어렵지. 호주는 값도 꽤 비싸고. 일본은 좋네, 생선 시장이 많아서." https://youtu.be/ymuB-73MTKY?t=1816
- **36:25~37:27** 「オーストラリアは魚の消費がそんなにないから、魚が国に入らないのです。むしろオーストラリアが捕まえたお魚は日本に行くのです」「オーストラリアの魚を日本に送ってます」
  → "호주는 생선 소비가 그렇게 많지 않아서 생선이 나라에 잘 안 들어와요. 오히려 호주가 잡은 생선이 일본으로 가요. 호주의 생선을 일본에 보내고 있어요." https://youtu.be/ymuB-73MTKY?t=2185
- **1:01:59~1:07:20** 가족과 일본에 여러 번 갔다는 이야기, 백화점·유니클로에서 점원에게 「何点ですか」라고 물어 당황한 일화 "ちょっとパニックになっちゃったよね"
  → "아주 당황했어." (자막에서 '몇 점(何点)'인지 알아듣지 못한 일화로 읽힌다 — **해석**) https://youtu.be/ymuB-73MTKY?t=3719
- **1:07:20~1:10:23** 「語学力よりはコミュニケーション能力のほうが大事なんだよね」「言葉というのはね、道具なのです」「道具の使い方がわからないと何の役にも立たない」
  → "어학력보다 커뮤니케이션 능력이 더 중요하구나. 말이라는 건 도구예요. 도구 쓰는 법을 모르면 아무 쓸모가 없어요." https://youtu.be/ymuB-73MTKY?t=4400
- **1:12:35~1:13:35** 「発音を重視してるよね、俺。日本語でも英語でも」「本当は発音てより単語の方が大事なんだよ」
  → "나는 발음을 중시해. 일본어든 영어든. 그런데 사실 발음보다 단어가 더 중요해." https://youtu.be/ymuB-73MTKY?t=4355

### 3-3. 요리 — 알리오 올리오와 연어
- **28:12~29:41** 「料理配信ちょっと挑戦してみたいけどね」「自分の家の環境とか、カメラで晒して自分の手の動きとか知られるのが怖い」「最近ちょっと料理に力入れてるから。パスタとか、唐揚げとか、とんかつとかカレーとか」「アーリオ・オーリオ、これお気に入りです」「食べるのもそうだけど、名前を言うのがちょっとハマっています」
  → "요리 방송도 좀 해 보고 싶은데, 집 환경이나 손 움직임이 카메라에 드러나는 게 무서워. 요즘 요리에 좀 힘을 쓰고 있어. 파스타, 가라아게, 돈카츠, 카레 같은 거. 알리오 올리오, 이게 마음에 들어요. 먹는 것도 그렇지만 이름을 말하는 게 좀 재밌어요." https://youtu.be/ymuB-73MTKY?t=1692
- **40:04~44:34** 「サーモンはあのオリーブオイル煮に入って…ハーブを乗せて焼きます」「天ぷら作りたかったよね、俺」「マカダミア、ちょっと焼いたマカダミアを乗せて、すごく美味しいです」「気まぐれクックの動画にはまってて、魚料理に憧れてた」
  → "연어는 올리브오일에 넣고 허브를 올려 굽습니다. 덴푸라를 만들고 싶었어. 마카다미아, 살짝 구운 마카다미아를 올리면 아주 맛있어요. '기마구레 쿡' 영상에 빠져서 생선 요리에 동경했어." https://youtu.be/ymuB-73MTKY?t=2404
- **9:27~13:09** 「今日もカプチーノです」「ベーグルを半分に切って、クリームチーズを塗って」「サンドイッチプレスを使って焼きました」 → "오늘도 카푸치노. 베이글을 반으로 잘라 크림치즈를 바르고, 샌드위치 프레스로 구웠어요." https://youtu.be/ymuB-73MTKY?t=567

### 3-4. 성대모사·연기 — "선생님이 아니라 그냥 바보"
- **57:03~57:11** 「デビュー前は毎日のように練習してたんだけど」 (성대모사)
  → "데뷔 전에는 거의 매일 연습했는데." https://youtu.be/ymuB-73MTKY?t=3423
- **1:32:03~1:33:42** 「前は若本さん、小山さん、中田譲治さんの声マネが一番得意だったけど、最近はあんまり練習してないのになぜか杉田の声真似がちょっと上手くなって、若本さんがちょっと下手になった」「杉田さんの声真似をコツをつかんだ」「若本さんは常に練習しなければできない」
  → "예전엔 와카모토 씨, 코야마 씨, 나카타 조지 씨 성대모사를 제일 잘했는데, 요즘은 별로 연습 안 했는데도 왠지 스기타 성대모사가 좀 늘고 와카모토 씨가 좀 줄었어. 스기타 씨 성대모사의 요령을 잡았어. 와카모토 씨는 항상 연습하지 않으면 안 돼." https://youtu.be/ymuB-73MTKY?t=5523
- **1:10:42~1:10:59** 「先生ではないかな、俺は」「ただのバカです」「先生はね、頭が良くないと先生になれないんです」「俺は先生になれないんだ」
  → "선생님은 아닌 것 같아, 나는. 그냥 바보예요. 선생님은 머리가 좋아야 선생님이 될 수 있어요. 나는 선생님이 될 수 없어요." https://youtu.be/ymuB-73MTKY?t=4242
- **1:25:42~1:28:32** 「外郎売(ういろううり)、あれ覚えたいよね」「役者さんが発声練習で使ってる」「落語配信やりたいかも」「俺の滑舌の練習にもなるし」
  → "'우이로우우리' 그거 외우고 싶어. 배우들이 발성 연습에 쓰는 거야. 라쿠고 방송도 해 보고 싶어. 내 발음 연습도 되고." https://youtu.be/ymuB-73MTKY?t=5142
- **1:19:03~1:21:19** EN&JP 伝言게임에서 자기가 낸 영어 표현 때문에 판이 엉망이 된 일 「あの件は本当にすいませんでした」「俺の誤字でちょっとみんなに迷惑かけちゃいました」
  → "그 건 정말 죄송했습니다. 내 오타 때문에 다들에게 폐를 끼쳤어요." https://youtu.be/ymuB-73MTKY?t=4743

### 3-5. 말버릇·별명
- **48:43~49:34** 「ボイチャに入るとみんなが俺の名前をカタカナで言っちゃう」「特にマリアちゃんが、ボイチャに入ると必ず『サニー・ブリスコ』って言っちゃうんだけど、なぜだ」「自慢の名前だけど、なんで毎回カタカナなんだぞ」
  → "보이스챗에 들어가면 다들 내 이름을 가타카나로 말해. 특히 마리아가 들어오면 반드시 '서니 브리스코'라고 해. 왜 그럴까. 자랑스러운 이름인데 왜 매번 가타카나야." https://youtu.be/ymuB-73MTKY?t=2923
- **45:47~48:25** 「レッドデッドリデンプションって、スタンドの名前みたいじゃない?」「何かしらのタイトルをカタカナにしたらだいたいスタンドっぽくなるよね」
  → "레드 데드 리뎀션이 스탠드 이름 같지 않아? 어떤 제목이든 가타카나로 하면 대개 스탠드 같아져." https://youtu.be/ymuB-73MTKY?t=2747
- **16:41~23:00** 「プロメア見たけど結構面白かったよね」「色が綺麗だったね」「CGとか3次元のアニメーションはあんまり好きじゃないけど、今回はうまく2次元の作画と連動してて悪くはなかった」
  → "프로메어 봤는데 꽤 재밌었어. 색이 예뻤어. CG나 3D 애니메이션은 별로 좋아하지 않는데, 이번엔 2D 작화와 잘 연동돼서 나쁘지 않았어." https://youtu.be/ymuB-73MTKY?t=1001

---

## 4. 목록만 확인하고 자막을 열지 않은 주요 방송 (제목·날짜까지 확보)

| 날짜 | 방송 | videoId | 길이 | 비고 |
|---|---|---|---|---|
| 2022-02-27 | 【DEBUT STREAM】BREACH | Tt6RAjao8xs | 23:56 | 첫 방송 |
| 2024 | 【TADAIMA】RETURN of ZATSU | GdU7Msukxec | 2:53:42 | 복귀 잡담 |
| 2025-07-15 | 【日本語雑談】ハロー 외 7편 | NtEEfGWRkpE 등 | 2~3시간 | 일본어 잡담 시리즈 |
| 2026-02-24 | 【#NOCTYX4thAnniversary】backseat knockers | OrsuSLoW-Q8 | 2:49:48 | 녹틱스 4주년 합방(게임) · 조회 18,701 |
| 2026-11 | 【#DistrictV2 DAY 2~12】 | twdXtdoI-Z0 외 | 2~10시간 | 11월 연속 방송(제목 확인 10회차) |
| 2026-12-05 | 【PHANTOM BLADE ZERO】pure sauce | PRoWNoNFCqs | 5:41:51 | 최신 방송 |

---

## 5. 방송에서 확인된 취향·생활 (요약)

| 항목 | 확인된 내용 | 근거 |
|---|---|---|
| 일본어 | 스스로 '말하고 싶어서' 공부한다. 데뷔 전엔 애니·일본어 방송으로 매주 흡수, 지금은 시간이 없다 | 2022-09-07 14:11 · 15:03 |
| 요리 | 알리오 올리오가 대표. 연어 요리·덴푸라·오니기리·카레·가라아게·돈카츠 연습 중 | 2022-09-07 28:12~44:34 |
| 아침 | 카푸치노, 베이글에 크림치즈(샌드위치 프레스로 구움) | 2022-09-07 9:27~13:09 |
| 애니 | '프로메어' 호평 — 색, 2D 작화와 CG의 연동, 성우 연기까지 평가 | 2022-09-07 16:41~23:00 |
| 성대모사 | 와카모토·코야마·나카타 조지가 원래 주력, 최근 스기타가 늘고 와카모토가 줄었다 | 2022-09-07 1:32:03 |
| 게임 성향 | 모든 적을 최소 한 번, 최종 보스는 마지막에. 지도 구석구석 탐색 | 2025-02-26 45:07~49:05 |
| 호주 생활 | 생선이 비싸고 구하기 어렵다. 호주산 생선이 일본으로 간다 | 2022-09-07 30:16~37:27 |
| 술 | (이번 자막에서는 음주 장면 없음 — 기존 위키 '약함' 유지) | — |

## 6. 말버릇 (자막에 반복 등장)

- **"let me cook for a sec"** — 말하다 막히면 "잠깐 생각 좀 하자"로 쓰는 표현. 2025-02-26 11:20.
- **"we came out swinging"** — 데뷔·복귀를 말할 때 쓰는 자기 소개 문구. 2025-02-26 11:45.
- **"I AM. THE LAW."** — 채널 규칙 마지막 줄. 방송 설명란에서 매번 확인된다.
- **"my goodness", "Jesus Christ", "anyway guys"** — 감탄·화제 전환.
- **"pog / poggers"** — 채팅 반응에 맞장구. 2023-03-01 9:02.
- **"sani"** — 자기 지칭·닉네임. 2025-02-26 설명란의 채널명도 `sani`로 표기된 시기가 있다 (`【ZATSUWAN】…【NIJISANJI EN | sani】`).
- **"お互い飽きるまで"**는 카나에 쪽 말버릇이다. 써니는 한 해를 닫을 때 **"it's been a wild year"**(2023-03-01 2:26:15)를 쓴다.

## 7. 관계 — 자막으로 확인된 접점

- **녹틱스(우키·알반·풀거·유고)**: 2023-03-01 방송에서 "1년 릴레이"를 함께했다고 언급, 2025-02-26에는 OVERTURE 무대에 함께 섰다.
- **루카 카네시로·도피오 드롭사이스**: 2025-02-26 2:50:22 "호텔에서 루카와 도피를 오랜만에 봤다, 스매시브라더스를 하며 놀았다".
- **로제미 러브록**: 같은 해 '사과 따기 빔' 커버에 이어 절망선생 2기 OP로 무대에서 호흡. 리허설 중 즉흥 연기가 생겼다고 설명(2:57:04~2:58:34).
- **볼텍션**: 니지페스 전날 공연을 보고 "나도 저 무대에 서고 싶다"고 했다(2:52:53).
- **마리아(자막 표기 'マリアちゃん')**: 보이스챗에서 늘 '서니 브리스코'를 가타카나로 부른다(2022-09-07 48:43).
- **EN&JP 전언게임 참가자들**: 2022-09-07 방송에서 자기가 낸 영어 표현 때문에 판이 엉망이 된 일을 사과했다(1:17:29~1:19:03). 함께한 인물 이름은 자막에서 특정하지 않았다.
- **아이크 에벌랜드·마린(호로라이브)**: 2025-02-26 17:07 "그 사람들의 열정에는 비교할 수 없다"며 이름을 든다.

## 8. 확인되지 않아 **쓰지 않은** 것

- **본명**: 기존 위키의 '데뷔 방송에서 실수로 노출' 서술은 이번 자막 조사에서 확인하지 못했다. §1의 2023-03-01 방송에는 해당 장면이 없다. 기존 출처를 유지하되 새 근거로 보강하지 않았다.
- **코알라 혐오·반하다 전쟁**: 이번에 읽은 4편에서는 코알라 언급이 확인되지 않았다. 기존 위키 출처 유지.
- **Rice Purity 84점**: 이번 자막에서 확인되지 않았다.
- **4주년 합방(2026-02-24)·복귀 잡담(2024)**의 내용: 제목·날짜·길이만 확인했고 발언은 인용하지 않았다.
- **Mass Destruction 동반 가수**: 자막이 `AA`로만 잡혀 이름을 특정하지 않았다.
- **'空想ルンバ'**: 자막 `kuso Roomba`를 곡명으로 단정하지 않고 추정으로 표시했다.

## 9. 아직 비어 있는 구간 (다음 조사 후보)

- 2022년 데뷔 초 `ZATSUDAN` 연속 방송(거의 매주) — 초기 니지산지 적응기
- 2024년 `TADAIMA` 복귀 잡담(휴재 이유·호주→일본 이사 전후)
- `日本語雑談` 8편 전체 — 일본어 학습·일본 생활 에피소드
- 2026년 `#DistrictV2` 연속 방송의 오프닝 잡담
- 게임 방송 오프닝의 짧은 사담(수백 편)

## 10. 출처

- 채널: https://www.youtube.com/@SonnyBrisko
- 2022-09-07: https://youtu.be/ymuB-73MTKY
- 2023-03-01: https://youtu.be/ccyZMRcVhaw
- 2025-02-26: https://youtu.be/ujK44RKjM-A
- 2026-02-24 (목록): https://youtu.be/OrsuSLoW-Q8
