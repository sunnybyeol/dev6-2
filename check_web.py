"""임시 SQLite 파일과 실제 HTTP 서버로 화면 흐름을 확인한다."""
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main():
    with tempfile.TemporaryDirectory() as folder:
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        env = os.environ.copy()
        env['NOTE_DB_PATH'] = str(Path(folder) / 'test.db')
        process = subprocess.Popen(
            [sys.executable, 'test_server.py', str(port)],
            cwd=Path(__file__).parent, env=env, stdin=subprocess.PIPE,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        opener = urllib.request.build_opener(NoRedirect)
        base = f'http://127.0.0.1:{port}'
        def request(path, data=None):
            encoded = None if data is None else urllib.parse.urlencode(data).encode()
            try:
                with opener.open(base + path, encoded, timeout=2) as response:
                    return response.status, response.read().decode('utf-8'), response.headers
            except urllib.error.HTTPError as error:
                return error.code, error.read().decode('utf-8'), error.headers
        try:
            for _ in range(100):
                try:
                    status, page, _ = request('/')
                    break
                except urllib.error.URLError:
                    if process.poll() is not None:
                        raise RuntimeError('서버가 종료되었습니다')
                    time.sleep(.1)
            else:
                raise RuntimeError('서버 시작 시간 초과')
            assert status == 200 and '노트 관리' in page
            print('홈:', status)
            status, page, _ = request('/notes/new', {'title': '', 'body': '내용'})
            assert status == 400 and '제목과 내용을' in page
            print('빈 제목 검증:', status)
            status, _, headers = request('/notes/new', {'title': '첫 노트', 'body': '내용'})
            assert status == 303 and headers['Location'] == '/notes'
            print('등록:', status, headers['Location'])
            status, page, _ = request('/notes?' + urllib.parse.urlencode({'q': '첫'}))
            assert status == 200 and '첫 노트' in page
            status, page, _ = request('/notes/1')
            assert status == 200 and '내용' in page
            print('검색 및 상세:', status)
            status, _, headers = request('/notes/1/edit', {'title': '수정 노트', 'body': '새 내용'})
            assert status == 303 and headers['Location'] == '/notes/1'
            print('수정:', status)
            status, _, headers = request('/notes/1/delete', {})
            assert status == 303 and headers['Location'] == '/notes'
            print('삭제:', status)
            status, _, headers = request('/notes/1')
            assert status == 303 and headers['Location'].startswith('/notes')
            print('없는 노트:', status)
            print('웹 검증 통과')
        finally:
            if process.poll() is None:
                try:
                    process.stdin.write(b'stop\n')
                    process.stdin.flush()
                except BrokenPipeError:
                    pass
                finally:
                    process.stdin.close()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.terminate()
                    process.wait(timeout=10)


if __name__ == '__main__':
    main()
