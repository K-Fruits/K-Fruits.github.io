# 백민우 연구자 홈페이지 관리 매뉴얼

2026-12-17 업데이트: 연구자 제공 CV를 기준으로 콘텐츠를 채웠습니다. 현재 직위는 선임연구원이며 시작일은 확인 전까지 표기하지 않습니다. 공개용 PDF는 원본의 휴대전화·혼인 여부·추천인 연락처와 이메일을 제외한 별도 문서입니다. 웹 콘텐츠 수정 시 PDF가 자동 재생성되지는 않으므로 PDF 갱신도 함께 요청하세요. 수상 국문명은 CV 영문 표기를 옮긴 번역입니다. 최근 참여과제는 기간만으로 진행·종료를 단정하지 않도록 별도 표시합니다. SCIE 등재 및 일부 공동저자 역할은 확인 전까지 표시하지 않습니다.

홈페이지: https://k-fruits.github.io/  
저장소: https://github.com/K-Fruits/K-Fruits.github.io  
콘텐츠 편집기: https://k-fruits.github.io/editor.html

## 1. 기본 운영 방식

HTML5, CSS, 브라우저 JavaScript와 Node.js 기본 모듈만 사용합니다. 외부 글꼴, 유료 플러그인, 서버, 데이터베이스, 분석 추적 서비스를 사용하지 않습니다. 화면은 단일 페이지의 10개 주요 메뉴와 최근 소식 영역으로 구성됩니다. 연구 분야는 펼치기 형식의 상세 설명을 제공합니다.

콘텐츠는 data/content.json, 입력 예시는 data/examples.json, 디자인은 styles.css, 페이지 생성은 build.mjs에 분리되어 있습니다. 콘텐츠를 수정하면 GitHub Actions가 HTML을 다시 생성하고 배포합니다. index.html을 직접 수정하면 다음 빌드에서 덮어써지므로 반드시 JSON을 수정하세요.

## 2. 코딩 없이 실적 추가하기

1. 콘텐츠 편집기를 엽니다. 공개 편집기지만 타인이 서버에 저장할 권한은 없습니다. 입력값은 브라우저에서만 처리됩니다.
2. 프로필, 논문, 특허, 과제 등 원하는 탭을 선택합니다.
3. 항목 추가를 누르고 실제 자료를 입력합니다. en은 영문, ko는 국문입니다. 논문 제목과 저자, 학술지명은 공식 표기를 사용합니다.
4. 내용을 확인한 실적만 verified를 체크합니다. 체크하지 않은 실적은 홈페이지에서 표시되지 않습니다. 단, JSON 자체는 공개 파일이므로 비공개 자료는 입력하지 마세요.
5. content.json 다운로드를 누릅니다. 브라우저 다운로드 폴더에 저장합니다. 편집기에는 자동 저장 기능이 없으므로 탭을 닫기 전에 다운로드하세요.
6. GitHub에 로그인하여 저장소의 data 폴더를 엽니다. Add file → Upload files에서 다운로드한 content.json을 올려 기존 파일을 교체합니다. 파일명이 content (1).json처럼 바뀌지 않도록 확인하세요.
7. Commit changes를 누릅니다. Actions 탭에서 Build and deploy academic website가 초록색 성공 상태가 되는지 확인합니다.
8. 홈페이지를 새로고침하여 반영을 확인합니다. 안 바뀌면 Ctrl+Shift+R로 새로고침합니다.

GitHub 화면에서 data/content.json의 연필 아이콘을 눌러 직접 수정할 수도 있습니다. 쉼표, 따옴표, 괄호가 틀리면 빌드가 실패합니다. 편집기를 이용하면 JSON 문법 오류를 줄일 수 있습니다.

## 3. 프로필, 학력, 경력, 연락처

profile의 name, degree, position, affiliation, intro, vision을 수정합니다. 학력 education과 경력 experience는 배열이며 편집기에서 JSON 형식으로 입력합니다. 아래 형식의 객체를 배열에 추가하세요.

```json
[{"title":{"en":"Verified position and institution","ko":"확인된 직위 및 기관"},"period":"YYYY–YYYY","description":{"en":"Description","ko":"설명"},"verified":true}]
```

profile.email에는 공개를 원하는 이메일만 입력합니다. 이메일 표시 버튼을 누르면 mailto 링크가 나타납니다. 단순 수집 완화 기능이며 소스와 JSON에서 이메일을 읽을 수 있으므로 스팸 차단을 보장하지 않습니다. 개인 전화번호, 주소, 생년월일, 서명, 주민번호는 게시하지 마세요. 외부 프로필은 본인의 공식 URL을 입력해야 링크가 나타납니다. ORCID와 Google Scholar는 동명이인 여부를 확인하세요.

## 4. 논문 관리

publications에는 공식 제목, 전체 저자, year(숫자), journal, volume, issue, pages(페이지 또는 논문번호), doi, url, roles, category, field, keywords, featured, verified, source를 입력합니다.

| 항목 | 입력 방법 |
|---|---|
| doi | https://doi.org/를 제외한 10.xxxx/… 형식 |
| roles | first, corresponding, coauthor 중 선택. 복수일 때 쉼표 구분 |
| category | SCIE 또는 Other. 해당 연도 등재 여부 확인 |
| field | postharvest, sensing, bioactives 또는 추가한 연구 분야 id |
| featured | 대표논문이면 체크 |
| verified | 공식 출판 정보와 본인 저자 여부 확인 후 체크 |
| source | 확인에 사용한 출판사 또는 DOI URL |

연도 내림차순으로 자동 정렬됩니다. 검색은 제목·저자·키워드를 대상으로 하며 연도·연구 분야·저자 역할·대표논문 필터가 함께 적용됩니다. DOI가 있으면 DOI 링크, 없으면 url을 사용합니다. 연구 분야 상세 카드에도 해당 field의 논문이 연결됩니다. Impact Factor, JCR, 인용 수는 현재 표시하지 않습니다. 추가할 때는 기준연도·확인일·공식 출처를 함께 관리해야 합니다.

## 5. 특허, 과제, 수상, 활동

특허는 inventors, applicationDate, applicationNumber, registrationDate, registrationNumber, country, status, field, url을 관리합니다. status는 registered(등록) 또는 applied(출원)입니다. KIPRIS 등 공식 자료로 확인하세요. 공개 전 출원 공개 여부도 확인하세요.

과제는 funder, period, institution, role, goal, description, outcomes를 입력하고 status에 ongoing 또는 completed를 사용합니다. 계획 중인 과제를 선정·참여 실적으로 게시하지 마세요. 연구비 공개 승인이 없으면 금액을 추가하지 마세요.

수상과 학술활동은 title, date, description, url, verified를 관리합니다. 최근 소식도 같은 형식이며 날짜 내림차순으로 표시됩니다.

## 6. 사진 및 이미지 교체

1. 본인이 사용 권한을 가진 이미지를 준비하고 공동연구자 얼굴, 기관 내부 정보, 미공개 결과가 포함되는지 확인합니다.
2. 사진은 WebP 또는 AVIF를 권장합니다. 긴 변 1600–2000px 정도, 가능하면 이미지당 100–300KB 수준으로 최적화합니다. 이 수치는 권장 목표이며 강제 제한이 아닙니다.
3. GitHub의 assets 폴더에 영문 소문자 파일명으로 업로드합니다. 예: profile.webp, conference-2026.webp.
4. profile.portrait에 assets/profile.webp를 입력합니다.
5. gallery에서 항목을 추가하고 src에는 원본 경로, thumbnail에는 작은 이미지 경로, type에는 image를 입력합니다. alt에는 내용이 전달되는 대체 설명을 언어별로 입력합니다. caption에는 날짜·장소·활동 설명을 입력하고 verified를 체크합니다.
6. 연구 분야의 image와 alt도 같은 방식으로 수정합니다.
7. 콘텐츠 JSON을 저장하고 배포를 확인합니다. 갤러리 이미지를 클릭하면 확대되며 닫기 버튼 또는 Esc로 닫습니다.

이미지는 화면 크기에 맞게 표시되고 갤러리·연구 분야 이미지는 지연 로딩됩니다. 현재 별도의 srcset 변환 파이프라인은 없습니다. 갤러리에는 작은 썸네일과 원본을 나누어 등록하세요. 초기 SVG는 개념 삽화이며 실제 사진·실험 데이터가 아닙니다.

## 7. 배경 영상 등록

1. 짧은 MP4(H.264)를 준비합니다. 권장 길이 10–20초, 720p 정도, 음성 트랙 제거, 목표 용량 3–8MB입니다. 사용자 자료를 대체하는 가짜 실험 영상은 만들지 않았습니다.
2. assets/hero.mp4로 업로드합니다.
3. profile.heroVideo를 assets/hero.mp4로 설정합니다.
4. build.mjs의 기본 포스터는 assets/plant.svg입니다. 실제 영상의 정지 이미지를 assets/hero-poster.webp로 준비했다면 생성기에서 포스터 경로와 대표 이미지 경로를 변경할 수 있습니다.
5. 무음·반복·인라인 재생을 지원합니다. 페이지에서 자동재생을 시도하고 재생/정지 버튼을 제공합니다. 자동재생이 차단돼도 포스터가 남습니다.
6. 동작 감소 설정 또는 브라우저 데이터 절약 설정이 감지되면 자동재생을 시도하지 않습니다. 사용자가 재생 버튼으로 시작할 수 있습니다. 동작 감소로 설정이 바뀌면 재생을 멈춥니다.
7. 모바일 절전 모드, 브라우저 정책, 네트워크 등에 따라 자동재생은 보장되지 않습니다. 실제 파일 등록 후 Safari와 iOS/Android에서 별도 확인하세요.

연구 카드 video 필드는 수동 재생 영상입니다. 갤러리는 type을 video로 설정하면 수동 재생 컨트롤이 나타납니다. 대사가 있는 영상에는 자막을 별도로 준비하고 코드에 track 요소를 추가하는 것이 필요합니다.

## 8. CV 다운로드

공개용 CV에서 개인 주소·전화번호·서명 등 불필요한 정보를 제거합니다. PDF를 assets/cv-minwoo-baek.pdf로 업로드하고 profile.cv에 같은 경로를 입력합니다. PDF를 직접 생성하거나 기존 학력을 임의로 채우지 않았습니다. 값이 비어 있으면 다운로드 버튼이 표시되지 않습니다.

## 9. 한영 관리와 SEO

영어가 기본이며 언어 버튼으로 한국어를 표시합니다. 언어 선택은 브라우저에 저장되어 다음 방문에도 적용됩니다. 영문과 국문은 같은 JSON에서 관리합니다. 제목·DOI·학술지명은 공식 표기를 유지합니다. CSS로 언어별 텍스트를 전환하고 html lang 속성도 변경합니다. 언어별 URL이 나뉜 구조는 아니므로 별도 hreflang 페이지는 없습니다.

기본 meta description, canonical, Open Graph, Person 구조화 데이터, favicon, sitemap.xml, robots.txt가 있습니다. 홈페이지 주소를 바꾸면 settings.url을 바꾸고 다시 빌드하세요. SNS 공유 이미지로 사용하는 SVG는 일부 서비스에서 미리보기가 지원되지 않으므로 실제 대표 사진을 준비하면 1200×630 JPEG 또는 PNG로 바꾸는 것을 권장합니다. Search Console 등록·검색엔진 색인·SNS 미리보기는 자동 보장되지 않습니다.

## 10. 로컬 실행

Node.js 22 이상을 설치한 컴퓨터에서 프로젝트 폴더를 열고 다음 명령을 순서대로 실행합니다. 패키지 설치는 필요 없습니다.

```text
node build.mjs
node check.mjs
node server.mjs
```

브라우저에서 http://127.0.0.1:4173 으로 접속합니다. 정지하려면 터미널에서 Ctrl+C를 누릅니다. Windows에서 외부 브라우저 환경이 이 주소에 접근하지 못할 수 있습니다. 실제 배포 URL 검증과 구분하세요.

## 11. 백업 및 복구

GitHub 저장소 → Code → Download ZIP으로 전체 소스를 주기적으로 보관합니다. 원본 사진·영상과 공개용 CV도 별도 디스크에 보관하세요. 콘텐츠 편집 전에 content.json을 다운로드하여 날짜별 백업을 남기세요.

오류가 생기면 Actions의 실패 단계와 로그를 확인합니다. JSON 구문 오류 또는 파일 경로 오류가 흔한 원인입니다. GitHub 파일 History에서 이전 정상 content.json을 열어 복사한 뒤 현재 파일에 되돌리는 새 커밋을 만들 수 있습니다. 기존 Git 이력을 강제로 덮어쓰지 마세요. 배포 실패 시 마지막 정상 배포를 확인하고 수정 후 새 커밋을 올리세요.

다른 무료 호스팅으로 이전할 때는 생성된 index.html, styles.css, app.js, editor.html, editor.js, assets, data, 404.html, sitemap.xml, robots.txt를 복사합니다. 새 URL에 맞춰 settings.url과 404.html의 루트 링크를 확인하세요.

## 12. 필요한 추가 자료

- 현재 소속기관·부서·직위의 공식 영문·국문 표기와 공개할 이메일
- 학위별 학교·학과·기간 및 경력·방문연구의 정확한 직위·기간
- 공개용 CV PDF, 프로필 사진, 연구 활동 사진·영상 및 사용 권한
- 논문별 DOI와 저자 역할, 해당 시점의 SCIE 여부
- 출원·등록번호, 날짜, 발명자 및 공개 가능한 특허 조회 URL
- 선정된 연구과제의 지원기관·기간·역할·공개 가능한 성과
- 수상 및 학술활동의 정확한 명칭·기관·날짜
- 본인 Google Scholar, ORCID, ResearchGate, LinkedIn 링크

실적 개수, 연구비, 인용 지표는 검증 전 표시하지 않습니다. 아직 확인하지 않은 신원별 연구성과를 인터넷 검색만으로 자동 병합하지 않습니다.

## 13. 파일 구조

| 경로 | 역할 |
|---|---|
| data/content.json | 실제 공개 콘텐츠 |
| data/examples.json | 입력 형식 예시, 실제 실적 아님 |
| build.mjs | 콘텐츠를 정적 HTML로 생성 |
| index.html | 생성된 홈페이지 |
| styles.css / app.js | 디자인 / 언어·필터·영상·확대 기능 |
| editor.html / editor.js | 브라우저 콘텐츠 편집기 |
| assets/ | 이미지·영상·CV |
| .github/workflows/pages.yml | 빌드·검사·배포 |
| check.mjs | 기본 구조·링크·메타데이터 검사 |
| server.mjs | 로컬 미리보기 |
| 404.html / sitemap.xml / robots.txt | 오류 페이지 / 색인 지원 |
| PLATFORM_COMPARISON.md | 플랫폼 비교와 무료 제한 |
| VERIFICATION.md | 실제 검증 결과 및 남은 항목 |

## 14. 향후 개선

실제 자료를 받아 프로필과 실적을 채우는 것이 우선입니다. 이후 실물 기기 영상 검증, 논문 DOI 정기 점검, srcset 이미지 생성, 한국어 별도 URL과 hreflang, JPEG 소셜 공유 이미지, 자막 지원, 공개용 CV 갱신을 진행할 수 있습니다.
