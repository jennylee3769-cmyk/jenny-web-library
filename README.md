# 제니 출판사 studio

제니AI 스튜디오의 전자책과 동화를 한곳에 진열하고, 책장을 넘기듯 맛보기를 읽는 정적 웹 앱입니다.
외부 폰트·라이브러리·이미지 요청 없이 `index.html` 하나와 `assets/` 이미지만으로 동작합니다.

## 구성

- `index.html` — HTML·CSS·JS 전체. 책 정보는 `BOOKS`, 맛보기 쪽 제목은 `PAGES`에서 관리합니다.
- `assets/cover-N.jpg` — 표지 (폭 620px JPG). 표지가 없으면 서고 색상에 맞는 대체 표지를 사용합니다.
- `assets/strip-N.jpg` — 맛보기 스트립 (폭 780px, 8쪽 단위 세로 JPG). 플립북이 같은 높이로 잘라 한 쪽씩 보여줍니다.
- `build_strips.py` — 표지·스트립 JPG 변환 도구 (Pillow, PDF는 PyMuPDF 선택).
- `.nojekyll` — GitHub Pages에서 파일을 그대로 서빙하기 위한 표시.

## 3층 서고

- 1층 크몽 전자책: 표지·번호·가격·상태 표시. 판매중만 구매 버튼(새 탭), 승인 대기는 「승인 후 구매 가능」으로 막습니다.
- 2층 동화책: 무료 창작동화 《별빛 우체국》과 준비 중인 빈 책등.
- 3층 특강 교재: 예정 교재와 주제를 접었다 펼치는 목록.

## 읽기 기능

- 표지를 누르면 모바일 하단 시트 / PC 모달로 책 소개·가격·분량·상태를 보여줍니다.
- 맛보기 버튼을 누르면 플립북이 열립니다. 이전/다음, 쪽수·쪽 제목, 키보드 방향키, Esc를 지원합니다.
- `?book=1`은 책 소개, `?book=1&view=1`은 플립북을 바로 엽니다.

## 공개 범위

- 저자 실명과 특정 지역명은 화면·코드·이미지에 넣지 않습니다. 표기는 「제니샘」과 「제니AI 스튜디오」로 통일합니다.
- 유료 책은 전권 금지. 공개해도 되는 표지와 목차를 포함해 최대 8쪽만 넣습니다.
- 공개 허가된 원문이 없다면 새 예시를 작성하고 반드시 「판매본 발췌 아님」이라고 표시합니다.

## 책 추가 3단계

1. 표지와 맛보기를 만듭니다.
   - `python3 build_strips.py cover assets/cover-7.jpg 표지원본.png`
   - `python3 build_strips.py strip assets/strip-7.jpg 1쪽.jpg 2쪽.jpg ...` (최대 8장)
   - PDF라면 `python3 build_strips.py pdf assets/strip-7.jpg 책.pdf`
2. `index.html`의 `BOOKS`에 책 한 건을 추가하고, `PAGES`에 같은 번호로 쪽 제목 8개를 적습니다.
3. 커밋하고 배포합니다. (아래 배포 방법 참고)

## 배포 방법

### GitHub Pages

1. 이 폴더의 파일을 GitHub 저장소 루트에 커밋합니다. (`.nojekyll` 포함)
2. 저장소 Settings → Pages → Branch를 `main` / `(root)`로 선택하고 저장합니다.
3. 잠시 뒤 `https://<계정>.github.io/<저장소>/` 주소로 열립니다.

### Vercel

1. Vercel에서 New Project → GitHub 저장소를 선택합니다.
2. Framework Preset은 `Other`, Root Directory는 저장소 루트 그대로 둡니다. 빌드 명령은 비워 둡니다.
3. Deploy를 누르면 `https://<프로젝트>.vercel.app/` 주소가 발급됩니다.
4. 이후 `main` 브랜치에 커밋할 때마다 자동으로 다시 배포됩니다.

실제 배포나 유료 플랜 변경은 승인 없이 하지 않습니다.
