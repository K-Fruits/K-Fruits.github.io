# 무료 호스팅 비교 및 선정 근거

확인일: 2026-12-16. 무료 정책과 한도는 향후 변경될 수 있으며 영구 무료를 보증하지 않습니다. 아래 기술적 적합성 평가는 이번 정적 연구자 포트폴리오 요구사항을 기준으로 한 판단입니다.

| 플랫폼 | 무료 주소·HTTPS | 콘텐츠 및 디자인 | 관리·이전 | 주요 무료 한도·주의 |
|---|---|---|---|---|
| GitHub Pages — 선택 | 계정명.github.io | HTML/CSS/JS 자유도 높음. 이미지·HTML5 영상·반응형·SEO 직접 구현 | 공개 Git 저장소에 원본·이력 보유. JSON 편집 후 자동 빌드 | 공개 사이트 최대 1GB, 월 대역폭 소프트 한도 100GB. 무료 계정 공개 저장소 사용. 서버 기능 없음 |
| Cloudflare Pages | 프로젝트.pages.dev | 정적 웹사이트 자유도 높음 | Git 기반 배포·정적 파일 이전 가능 | Free 월 500빌드, 20,000파일, 단일 파일 25MiB. 긴 영상에 불리 |
| Netlify Free | 프로젝트.netlify.app | 정적 웹사이트 자유도 높음 | Git 배포와 파일 이전 가능 | 월 300크레딧 hard limit, 자동 충전 없음. 배포·트래픽 등의 공용 크레딧 소비를 관리해야 함 |
| Vercel Hobby | 프로젝트.vercel.app | 정적 및 프레임워크 사이트 지원 | Git 배포·소스 이전 가능 | 개인 비상업적 용도. Fast Data Transfer 100GB, CDN 요청 100만 등 별도 한도. 초과 시 일시 제한 가능 |
| Google Sites | sites.google.com 주소 | 시각적 편집이 편함. 이미지·YouTube·HTML 임베드 가능. 외곽 디자인·전용 필터 UI 구성의 자유도는 상대적으로 낮음 | Git 소스 기반 배포보다 코드 이식 경로가 제한적. 외부 임베드 공유 권한 확인 필요 | 이번 확인에서 모든 계정에 적용되는 명확한 사이트 트래픽·저장 한도를 확인하지 못했으므로 무제한으로 표기하지 않음 |

모든 플랫폼에서 실제 자동재생 여부는 브라우저 정책에 좌우됩니다. 호스팅 지원만으로 모든 모바일 환경에서 자동재생이 보장되지는 않습니다. 검색엔진 최적화도 호스팅만으로 완료되지 않습니다. Google Sites를 제외한 네 플랫폼에서는 이번 표준 정적 소스를 이전하여 사용할 수 있습니다.

GitHub Pages를 선택한 이유는 사용자의 우선 선호, 기존 GitHub 연결, 버전 관리와 소스 소유권, 정적 구조의 장기 유지 편의입니다. JSON과 관리용 편집기를 제공하여 직접 코드를 수정하는 부담을 줄였습니다. 사용자 저장소에서 GitHub Actions로 빌드하므로 자체 서버 관리와 유료 구독이 필요 없습니다. 기본 GitHub 도메인을 사용하고 구매 도메인을 등록하지 않았습니다. 공개 저장소에는 소스와 원본 JSON도 공개됩니다.

예를 들어 5MB 영상이 캐시 없이 10,000회 완전히 내려받히면 영상만 약 50GB의 전송량이 발생할 수 있습니다. 실제 전송량은 캐시·재생 범위 등에 따라 달라집니다. 영상은 짧고 작게 유지하고 저장소의 비공개 백업 수단으로 Pages를 사용하지 마세요. 한도를 넘으면 유료 전환을 자동 수행하지 말고 미디어 크기·트래픽을 줄이거나 무료 대안을 검토하세요.

## 공식 출처

- GitHub Pages 한도: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- GitHub Pages 개요: https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages
- Cloudflare Pages 한도: https://developers.cloudflare.com/pages/platform/limits/
- Netlify Free 크레딧: https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/
- Vercel Hobby: https://vercel.com/docs/plans/hobby
- Vercel 요금·용도: https://vercel.com/pricing
- Google Sites 임베드: https://support.google.com/sites/answer/90569
- Google Sites 공개: https://support.google.com/sites/answer/6372880

이 문서에서는 공식 문서에서 확인하지 않은 플랫폼별 트래픽 한도를 추정하여 기재하지 않았습니다. 배포 계정별 실제 적용 한도는 각 서비스 대시보드에서 재확인해야 합니다.
