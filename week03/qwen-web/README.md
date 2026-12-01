# Qwen 웹 실습

## 구성

- 기본 모델은 `qwen3:0.6b`다.
- 웹 서버의 기본 포트는 `8000`이다.
- Ollama 응답은 `http://127.0.0.1:11434/api/generate`에서 받는다.
- `WEB_PORT`, `MODEL`, `APP_NAME`으로 실행 설정을 바꿀 수 있다.

## 시작 스크립트

로컬 실습의 `chat.py`와 같은 폴더에 아래 시작 스크립트를 둔다.

```bash
#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
exec python3 chat.py
```

Ollama를 실행하고 `ollama pull qwen3:0.6b`로 모델을 받은 후 스크립트를 실행한다. `http://localhost:8000`에서 웹 화면을 열어 질문과 응답을 확인한다. 현재 원격 저장소에는 실습 코드나 응답 캡처가 없으므로 이 문서는 실행 흐름을 기록한다.
