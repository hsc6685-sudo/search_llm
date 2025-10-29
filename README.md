# FastMCP 간단한 예제

이 프로젝트는 FastMCP를 사용한 간단한 MCP (Model Context Protocol) 서버 예제입니다.

## 기능

이 서버는 다음과 같은 기능을 제공합니다:

### 도구 (Tools)
- `add(a, b)` - 두 숫자를 더합니다
- `multiply(a, b)` - 두 숫자를 곱합니다
- `greet(name)` - 주어진 이름으로 인사말을 생성합니다

### 리소스 (Resources)
- `info://server` - 서버 정보를 제공합니다

### 프롬프트 (Prompts)
- `calculation_helper` - 계산 작업을 위한 도움말을 제공합니다

## 설치

1. Python 가상환경 생성 (선택사항):
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 또는
venv\Scripts\activate  # Windows
```

2. 의존성 설치:
```bash
pip install -r requirements.txt
```

## 실행

서버를 실행하려면:

```bash
python server.py
```

## 사용 예제

서버가 실행되면 MCP 클라이언트를 통해 다음과 같이 사용할 수 있습니다:

- 덧셈: `add(5, 3)` → 8
- 곱셈: `multiply(4, 7)` → 28
- 인사: `greet("철수")` → "안녕하세요, 철수님!"

## FastMCP란?

FastMCP는 Model Context Protocol (MCP) 서버를 쉽게 구축할 수 있게 해주는 Python 프레임워크입니다.
MCP는 AI 모델이 외부 도구와 데이터에 접근할 수 있도록 하는 표준 프로토콜입니다.

## 참고 자료

- [FastMCP GitHub](https://github.com/jlowin/fastmcp)
- [Model Context Protocol](https://modelcontextprotocol.io/)
