"""검증 서버를 표준 입력 신호로 정상 종료한다."""
import sys
import threading
import uvicorn

server = uvicorn.Server(uvicorn.Config('main:app', host='127.0.0.1', port=int(sys.argv[1])))


def stop_on_input():
    sys.stdin.buffer.readline()
    server.should_exit = True


threading.Thread(target=stop_on_input, daemon=True).start()
server.run()
from database import engine
engine.dispose()
