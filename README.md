# dev6-2 · 노트 관리 웹 서비스

브라우저에서 노트를 등록하고 목록·상세를 보고 수정하거나 삭제하는 FastAPI 웹 앱입니다. Jinja2로 화면을 만들고 SQLAlchemy와 SQLite로 데이터를 저장합니다.

## 쉽게 이해하기

브라우저가 요청하면 라우터가 주소와 입력을 받습니다. 서비스는 제목과 내용을 검사하고 저장소는 SQLite를 읽고 씁니다. 라우터가 템플릿을 렌더링하거나 다른 화면으로 이동시킵니다.

## 준비물

- Python 3.10 이상과 PowerShell이 필요합니다.
- `py -3 --version`으로 버전을 확인하세요.
- 최초 실행 때 패키지를 설치할 인터넷 연결이 필요합니다.

## 따라 하기

### 1. 가상환경과 패키지 준비

~~~powershell
cd C:\dev\dev6-2
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

가상환경의 Python을 직접 실행하므로 PowerShell 활성화 스크립트를 실행할 필요가 없습니다.

### 2. 서버 시작

~~~powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
~~~

터미널에 서버 시작 메시지가 나오면 브라우저에서 [http://localhost:8000](http://localhost:8000)을 엽니다. 서버 창은 실행 중에 열어 둡니다.

### 3. 화면 실습

1. 홈에서 **노트 등록하기**를 누릅니다.
2. 제목과 내용을 비워 저장해 안내 문구가 나오는지 확인합니다.
3. 제목에 `첫 노트`, 내용에 `오늘의 기록`을 넣고 저장합니다.
4. 목록에서 제목을 검색하고 노트를 눌러 상세 화면을 봅니다.
5. 수정 화면에서 내용을 바꿔 저장합니다. 상세에서 삭제하면 목록으로 돌아갑니다.
6. 서버 창에서 Ctrl+C를 눌러 종료합니다.

데이터는 폴더의 `notes.db`에 저장됩니다. 서버를 다시 시작해도 파일이 남아 있으면 기록을 볼 수 있습니다.

## 처리 흐름

~~~mermaid
flowchart LR
 A[브라우저] --> B[FastAPI Router]
 B --> C[Service 입력 검증]
 C --> D[Repository]
 D --> E[SQLite]
 B --> F[Jinja2 화면]
 F --> A
~~~

등록·수정·삭제는 POST 뒤에 303으로 이동합니다. 브라우저가 이동한 GET 화면을 새로고침하므로 같은 폼을 다시 제출하지 않습니다.

## 화면과 주소

| 주소 | 동작 |
| --- | --- |
| `GET /` | 홈 |
| `GET /notes` | 목록과 제목 검색 |
| `GET /notes/new` | 등록 폼 |
| `POST /notes/new` | 등록 |
| `GET /notes/{id}` | 상세 |
| `GET /notes/{id}/edit` | 수정 폼 |
| `POST /notes/{id}/edit` | 수정 |
| `POST /notes/{id}/delete` | 삭제 |

없는 노트를 열면 목록의 안내 화면으로 이동합니다. 제목은 120자 이하여야 하고 제목과 내용은 비어 있을 수 없습니다.

## 파일 구성

| 경로 | 역할 |
| --- | --- |
| `main.py` | 앱 생성과 홈 화면 |
| `routers/notes.py` | 요청, 템플릿, 리다이렉트 |
| `services/notes.py` | 입력 검증과 저장 규칙 |
| `repositories/notes.py` | DB 조회와 변경 |
| `models/note.py` | 노트 테이블 정의 |
| `database.py` | SQLite 연결과 요청별 세션 |
| `templates/` | 홈·목록·폼·상세 화면 |

## 보너스 기능

- 목록의 검색창은 GET의 `q` 값으로 제목을 필터링합니다.
- 빈 제목이나 내용은 서버에서 검사하고 입력 안내를 표시합니다.
- 상세 화면에 수정과 삭제를 배치해 다음 작업으로 이동할 수 있습니다.

## 검증

~~~powershell
.\.venv\Scripts\python.exe -X utf8 check_web.py
~~~

검증은 임시 SQLite 파일과 로컬 HTTP 서버를 사용합니다. 홈, 빈 입력, 등록, 검색, 상세, 수정, 삭제와 없는 노트의 이동을 검사합니다. [실행 기록](verification.md)을 참고하세요.

## 용어

SSR은 서버가 HTML 화면을 만들어 보내는 방식입니다. CRUD는 등록·조회·수정·삭제입니다. ORM은 테이블을 Python 객체로 다루는 도구입니다. PRG는 POST 뒤에 리다이렉트하고 GET으로 화면을 여는 흐름입니다.

AI 도움으로 코드와 문서 초안을 작성했습니다. 제출 전 화면과 구조 선택 이유를 직접 확인하세요.
