# dev6-2 · 노트 관리 웹 서비스

FastAPI, Jinja2, SQLAlchemy와 SQLite를 사용한 노트 관리 화면입니다. 목록 검색, 필수값 검사, 상세 화면의 수정·삭제를 지원합니다.

## Windows 실행

~~~powershell
cd C:\dev\dev6-2
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
~~~

브라우저에서 http://localhost:8000 을 엽니다. 종료는 터미널에서 Ctrl+C입니다. 데이터는 폴더의 `notes.db`에 저장됩니다.

## 실습 순서

1. 홈에서 노트 등록하기를 누릅니다.
2. 제목과 내용을 입력하고 저장합니다. 빈 값은 안내 화면을 표시합니다.
3. 목록에서 제목으로 검색하고 상세 화면을 엽니다.
4. 상세에서 수정하거나 삭제합니다. POST 뒤에는 303으로 이동합니다.

## 처리 흐름

~~~mermaid
flowchart LR
 A[브라우저] --> B[Router]
 B --> C[Service]
 C --> D[Repository]
 D --> E[SQLite]
 B --> F[Jinja2 화면]
 F --> A
~~~

`routers/`는 요청과 화면 전환, `services/`는 입력 규칙, `repositories/`는 DB 접근, `models/`는 테이블 정의를 담당합니다. `templates/`에는 화면을 둡니다. 요청별 세션은 Depends로 전달합니다.

## 검증

~~~powershell
.\.venv\Scripts\python.exe -X utf8 check_web.py
~~~

검증은 임시 DB와 실제 로컬 HTTP 서버를 사용합니다. [실행 기록](verification.md)을 참고하세요.

AI 도움으로 코드와 문서 초안을 작성했습니다. 제출 전 화면과 설계 이유를 직접 확인하세요.
