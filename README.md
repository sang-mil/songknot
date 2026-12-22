# 노래매듭 (SONG KNOT) 소개 사이트

국민대학교 창의공과대학 밴드동아리 노래매듭의 소개 페이지입니다. 파일 하나(`index.html`)로 동작하는 정적 사이트입니다.

## 구조
- `index.html` : 배포되는 최종 파일 (빌드 결과)
- `src/template.html` : 수정하는 원본
- `src/hero.png`, `src/nav.png` : 로고 이미지 (첫 화면용, 상단바용)
- `assets/logo-transparent.png` : 배경을 지운 원본 로고
- `build.py` : 원본에서 `index.html`을 만드는 스크립트

## 내용 고치는 법
`src/template.html`을 열어서 아래를 찾아 고칩니다.
- 활동 연혁: `id="history"` 구역
- 활동 계획, 지원비·연습·멘토 멘티: `id="plan"`, `id="support"` 구역 (아직 "예시 내용" 표시가 붙어 있음)
- 영상 목록: `const VIDEOS=[` 배열에 `{url, title, meta}` 추가. `url`에는 유튜브 주소나 영상 ID를 그대로 넣습니다.
- 입부 지원서 주소: `const FORM_URL=` 값
- 모집 기간 등 신청 안내: `id="apply"` 구역

- 기타 케이블 매듭: `/* ---------- 기타 케이블` 주석 아래 코드. 색과 굵기는 `.cable` 스타일

## 빌드
```
python3 build.py
```
Python 3만 있으면 됩니다. 실행하면 `index.html`이 새로 만들어집니다.

## 배포 (Cloudflare Pages)
이 저장소를 Cloudflare Pages에 연결하면 `main`에 올릴 때마다 자동 배포됩니다.
- 프레임워크 사전 설정: 없음
- 빌드 명령: 비워 둠 (`index.html`을 이미 커밋해 둠)
- 빌드 출력 디렉터리: `/`

수정 순서: `src/template.html` 수정 → `python3 build.py` → `index.html`까지 같이 커밋.

## 주의
- 이 저장소는 공개입니다. 비밀번호, 토큰, 개인정보(신청자 명단 등)를 올리지 마세요.
- 신청 내용은 구글 폼과 구글 시트에만 저장되고, 이 저장소에는 들어 있지 않습니다.
