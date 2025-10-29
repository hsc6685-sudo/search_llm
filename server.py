"""
간단한 FastMCP 서버 예제
이 서버는 계산기 도구와 인사 리소스를 제공합니다.
"""

from fastmcp import FastMCP

# FastMCP 서버 생성
mcp = FastMCP("Simple Calculator Server")


# 도구(Tool) 정의: 두 숫자 더하기
@mcp.tool()
def add(a: float, b: float) -> float:
    """두 숫자를 더합니다."""
    return a + b


# 도구(Tool) 정의: 두 숫자 곱하기
@mcp.tool()
def multiply(a: float, b: float) -> float:
    """두 숫자를 곱합니다."""
    return a * b


# 도구(Tool) 정의: 인사말 생성
@mcp.tool()
def greet(name: str) -> str:
    """주어진 이름으로 인사말을 생성합니다."""
    return f"안녕하세요, {name}님!"


# 리소스(Resource) 정의: 서버 정보
@mcp.resource("info://server")
def get_server_info() -> str:
    """서버 정보를 반환합니다."""
    return """
    FastMCP 간단한 예제 서버
    ======================

    제공하는 기능:
    - 덧셈 (add)
    - 곱셈 (multiply)
    - 인사말 생성 (greet)

    버전: 1.0.0
    """


# 프롬프트(Prompt) 정의: 계산 도우미
@mcp.prompt()
def calculation_helper(operation: str) -> str:
    """계산 작업을 위한 도움말을 제공합니다."""
    return f"{operation} 연산을 수행하려면 해당 도구를 사용하세요."


if __name__ == "__main__":
    # 서버 실행
    mcp.run()
