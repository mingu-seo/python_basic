# AI·데이터 분석을 위한 파이썬 기초 — 실습 코드

강의 「AI·데이터 분석을 위한 파이썬 기초」의 **챕터별 실습 소스** 저장소입니다.
강의자료(노션)의 하위 페이지 하나가 노트북 파일 하나에 대응합니다.

> 문법 암기가 아니라 **데이터 흐름과 구조 이해**가 목표입니다.
> 파일 → DB → API → pandas로 이어지는 "데이터를 다루는 감각"을 만드는 데 초점을 둡니다.
> 선형대수·확률·통계는 별도 과정(「머신러닝·AI·데이터분석을 위한 파이썬 수학·통계」)에서 다룹니다.

---

## 실습 환경

- **Python 3.12** (Miniconda 가상환경 `pybasic` 기준)
- **VS Code** + Jupyter 확장
- Google Colab은 2장에서 소개만 하고, GPU가 필요한 후속 과정에서 다시 다룹니다.

```bash
# 가상환경 생성 및 활성화
conda create -n pybasic python=3.12
conda activate pybasic

# 패키지 설치
pip install jupyter ipykernel pandas requests beautifulsoup4 \
            pymysql sqlalchemy openpyxl xlsxwriter fastapi uvicorn
```

각 노트북은 **저장소 루트를 작업 디렉터리로 삼아** 실행하세요.
`iphone.csv`, `gapminder.tsv`, `./매출내역/` 등을 상대경로로 읽습니다.

---

## 커리큘럼

| PART | 장 | 파일 | 다루는 내용 |
|---|---|---|---|
| **1 · 왜 파이썬인가** | 1 | *(이론)* | 데이터와 프로그래밍, 그리고 파이썬 |
| | 2 | [02. 실습 환경 만들기](<02. 실습 환경 만들기 — 미니콘다 + VS Code.ipynb>) | 미니콘다 + VS Code, 첫 실행 |
| **2 · 데이터를 다루는 문법** | 3 | [03. 변수와 기본 자료형](<03. 데이터를 담는 그릇 — 변수와 기본 자료형.ipynb>) | 변수, 자료형, `type()` |
| | 4 | [04. 연산자](<04. 계산과 판단 — 연산자.ipynb>) | 산술·복합대입·비교·논리 |
| | 5 | [05. 문자열과 f-string](<05. 텍스트 다루기 — 문자열과 f-string.ipynb>) | 슬라이싱, `%`/`format`/f-string, 문자열 메서드 |
| | 6 | [06. 리스트·딕셔너리·튜플·세트](<06. 여러 데이터를 묶어 다루기 — 리스트·딕셔너리·튜플·세트.ipynb>) | 4대 자료구조와 용도 구분 |
| | 7 | [07. 조건문·반복문·컴프리헨션](<07. 데이터를 훑고 걸러내기 — 조건문·반복문·컴프리헨션.ipynb>) | `if`/`for`/`while`, 리스트·딕셔너리 컴프리헨션 |
| | 8 | [08. 예외 처리](<08. 에러를 읽는 법과 예외 처리.ipynb>) | `try`/`except`, 사용자 정의 예외 |
| | 9 | [09. 함수](<09. 코드를 재사용하는 단위 — 함수.ipynb>) | 인자·반환값, 기본값, `*args`/`**kwargs`, 람다, `filter`/`map`/`reduce` |
| | 10 | [10. 모듈·패키지·라이브러리](<10. 남의 코드를 가져다 쓰기 — 모듈·패키지·라이브러리.ipynb>) | `import` 형태, 표준 라이브러리, 직접 만든 패키지(`sample/`) |
| | 11 | [11. 타입 힌트](<11. 타입 힌트로 의도를 드러내기.ipynb>) | 어노테이션, `list[str]`, `str \| None`, 힌트의 한계 |
| | 12 | [12. 클래스 최소 이해](<12. 객체를 ‘쓰는’ 법 — 클래스 최소 이해.ipynb>) | 인스턴스/클래스 변수, 상속, 매직 메서드, `pickle` |
| **3 · 데이터 가져오기** | 13 | [13. 파일 읽고 쓰기](<13. 파일에서 데이터 읽고 쓰기 — 텍스트·CSV.ipynb>) | `open`/`with`, `csv` 모듈, pandas와 비교 |
| | 14 | [14. 웹 스크래핑](<14. 웹에서 데이터 긁어오기 — 스크래핑.ipynb>) | `requests` + BeautifulSoup, CSS 선택자 |
| | 15 | [15. API와 JSON](<15. API와 JSON으로 데이터 받기.ipynb>) | `json`, REST API 호출, 응답 → DataFrame |
| | 16 | [16. 데이터베이스](<16. 데이터베이스에서 데이터 꺼내기 — SQLite · MariaDB.ipynb>) | `sqlite3`, `pymysql`, SQLAlchemy + `read_sql` |
| **4 · 표 데이터 다루기** | 17 | [17. pandas 기초](<17. pandas 기초.ipynb>) | DataFrame, `loc`/`iloc`, 조건 인덱싱, 정렬, 기술통계, `groupby` |
| | 18 | [18. pandas 전처리](<18. pandas 전처리.ipynb>) | `concat`/`merge`, 결측치, 타입 변환, `apply`/`map`, 원-핫 인코딩, 다중 엑셀 취합 |
| **5 · 결과 내보내기** | 19 | [`main.py`](main.py) | FastAPI로 내 함수를 API로 만들기 |

---

## 저장소 구성

```
.
├── 02. ~ 18. *.ipynb      # 챕터별 실습 노트북
├── main.py                # 19장 · FastAPI 예제
├── test.ipynb             # 전체 실습을 한 파일에 모아둔 원본
├── hello.py               # 2장 · 첫 실행 스크립트
├── sample/
│   └── module_test.py     # 10장 · 직접 만든 패키지
├── 매출내역/
│   ├── 월별매출내역_*.xlsx # 18장 · 다중 파일 취합용 (12개월)
│   └── 상품가격.xlsx
└── (데이터 파일)
    ├── iphone.csv         # 17장 · loc/iloc 실습
    ├── gapminder.tsv      # 17장 · 기술통계·groupby 실습
    ├── korean-idol.csv    # 18장 · 결측치·병합·인코딩 실습
    ├── korean-idol-2.csv
    ├── concat_1~3.csv     # 18장 · concat 실습
    ├── score.csv          # 13장 · csv 모듈 실습
    ├── products.csv       # 19장 · FastAPI 데이터
    ├── test.txt / test2.txt   # 13장 · 텍스트 파일 입출력 결과
    ├── test.db            # 16장 · SQLite 데이터베이스
    ├── board.pkl          # 12장 · pickle 저장 결과
    └── result.xlsx        # 18장 · 최종 집계 결과
```

`test.txt`, `test2.txt`, `board.pkl`, `result.xlsx`, `test.db`는 노트북 **실행 결과물**입니다.
지우고 다시 실행해도 그대로 만들어집니다.

---

## 실행 방법

### 노트북

```bash
conda activate pybasic
jupyter lab        # 또는 VS Code에서 .ipynb 열고 커널을 pybasic으로 선택
```

### 19장 FastAPI

```bash
uvicorn main:app --reload
```

- 문서(Swagger UI): http://127.0.0.1:8000/docs
- 엔드포인트: `GET /products`, `GET /products/search`, `POST /predict`

---

## 실행 전 확인이 필요한 부분

일부 실습은 **외부 환경에 의존**해서 그대로 실행하면 실패할 수 있습니다.

| 장 | 내용 |
|---|---|
| 14 | 대상 뉴스 페이지의 HTML 구조가 바뀌면 CSS 선택자를 다시 찾아야 합니다. |
| 15 | 네이버 검색 API의 **본인 Client ID / Secret**으로 교체해야 합니다. |
| 16 | MariaDB 실습은 로컬에 서버와 `python_db` 데이터베이스가 있어야 합니다. SQLite 부분은 그대로 실행됩니다. |

---

## 이 강의 이후

scikit-learn · 머신러닝 · 딥러닝 · LLM · 데이터 파이프라인으로 넘어갈 수 있는 기반을 만드는 것이 목표입니다.
"언어를 깊게 아는 것"이 아니라 **"데이터를 자유롭게 다룰 수 있는 수준"**까지입니다.
