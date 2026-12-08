# Photonic and Quantum Engineering Group website

서울대학교 광자·양자 공학 연구실 웹사이트 (구 유기전자·나노광학 연구실, OEN Lab). 주소: https://pqe.snu.ac.kr/ (예전 주소 https://ckim3h.github.io/pqe/ 는 자동으로 넘어감). GitHub Pages로 바로 게시할 수 있는 정적 사이트입니다.

## 폴더 구성

- `*.html` : 게시되는 페이지 (직접 고치지 말고 아래 원본을 고친 뒤 다시 빌드)
- `assets/css/site.css` : 글꼴, 색, 간격 등 사이트 전체 디자인
- `assets/` : 사진, 논문 그림, 동영상, 강의노트 그림
- `_src/data/journals.yaml` : 논문 목록 (맨 위에 한 항목 추가하면 끝)
- `_src/data/conferences.yaml` : 학회 발표 목록
- `_src/data/people.yaml` : 학생, 졸업생 목록
- `_src/pages/` : 각 페이지 본문
- `_src/notes/` : 강의노트 (MathJax, LaTeX 수식)
- `_src/build.py` : 위 원본으로 html 파일을 만드는 스크립트

## 수정 후 다시 만들기

```
python3 _src/build.py
```

(Python 3에 `pyyaml`, `jinja2`가 필요합니다: `pip install pyyaml jinja2`)

## 게시

GitHub 저장소에 이 폴더 전체를 올리고 Settings > Pages에서 main 브랜치 루트를 선택하면 됩니다.
`pqe.snu.ac.kr`은 학교 DNS의 `CNAME ckim3h.github.io`와 저장소의 `CNAME` 파일로 연결되어 있습니다(2026년 12월). `CNAME` 파일을 지우면 연결이 끊깁니다. `googlec5c2c946fe6d7cbb.html`은 Google Search Console 소유권 확인 파일이니 지우지 마세요. 옛 주소 `oenl.snu.ac.kr`과 `www.oenl.snu.ac.kr`은 별도의 작은 저장소에서 새 주소로 넘겨 줍니다.

## 그림 크기 (Publications, Lecture Notes)

- `journals.html?size`나 강의노트 페이지 주소 뒤에 `?size`를 붙여 열면 그림마다 크기 슬라이더가 나타납니다. 화면에서만 바뀌고 저장되지는 않습니다.
- 맞춘 뒤 아래쪽의 "fig-sizes.json 내용 복사" 버튼을 누르면 전체 설정이 복사됩니다.
- GitHub에서 `assets/data/fig-sizes.json`을 열어 연필 아이콘으로 내용을 통째로 바꾸고 Commit 하면, 1~2분 뒤 모든 방문자에게 반영됩니다. 빌드는 필요 없습니다.
- Publications 그림은 최대 높이(px, 기본 320), 강의노트 그림은 폭(px, 기본은 원래 지정된 폭)입니다. 한 파일에 모든 페이지의 그림이 함께 들어 있고, 복사 버튼은 다른 페이지 그림의 값도 그대로 포함합니다.
