"""
LangChain이 내 컴퓨터에서 정상적으로 작동하는지 확인하는 간단한 테스트 파일입니다.

이 파일은 아래 순서대로 동작합니다.
1. 필요한 패키지(LangChain 등)가 설치되어 있는지 확인합니다.
2. .env 파일에서 OpenAI API Key를 불러옵니다.
3. OpenAI 모델에 아주 간단한 질문 1개를 보냅니다.
4. 응답이 정상적으로 돌아오면 성공 메시지를 출력합니다.
"""

import os
import sys


def print_error_guide(error_message: str) -> None:
    """오류가 발생했을 때 입문자도 이해할 수 있도록 원인과 해결 방법을 안내합니다."""
    print("================================")
    print("오류가 발생했습니다.")
    print("LangChain 실행 중 문제가 생겨 작업을 완료하지 못했습니다.")
    print("")
    print("[예상 원인]")
    print("1. .env 파일이 없음")
    print("2. OPENAI_API_KEY가 잘못됨 (오타, 공백, 만료된 키 등)")
    print("3. 패키지 설치가 안 됨 (langchain, langchain-openai, python-dotenv)")
    print("4. 인터넷 연결 문제 (와이파이 끊김, 방화벽 차단 등)")
    print("5. API 사용량 또는 결제 설정 문제 (크레딧 부족, 결제 수단 미등록 등)")
    print("")
    print("[해결 방법]")
    print("1. .env.example 파일을 복사해서 .env 파일을 만들었는지 확인해 주세요.")
    print("2. .env 파일 안의 OPENAI_API_KEY 값이 정확한지, 앞뒤에 불필요한 공백이 없는지 확인해 주세요.")
    print("3. 터미널에서 아래 명령어로 필요한 패키지를 다시 설치해 주세요.")
    print("   pip install -r requirements.txt")
    print("4. 인터넷 연결이 정상인지 확인해 주세요.")
    print("5. OpenAI 사이트(https://platform.openai.com)에서 결제 설정과 남은 사용량(크레딧)을 확인해 주세요.")
    print("")
    print(f"[상세 오류 내용] {error_message}")
    print("================================")


def main() -> None:
    # 1단계: 필요한 패키지(LangChain, OpenAI 연동 도구, .env 읽기 도구)가 설치되어 있는지 확인합니다.
    try:
        import langchain  # LangChain 본체 설치 여부 확인
        from dotenv import load_dotenv  # .env 파일을 읽기 위한 도구
        from langchain_openai import ChatOpenAI  # LangChain에서 OpenAI를 쓰기 위한 도구
    except ImportError as error:
        print_error_guide(f"필요한 패키지를 찾을 수 없습니다: {error}")
        sys.exit(1)

    print(f"1. LangChain 설치 확인 완료! (버전: {langchain.__version__})")

    # 2단계: .env 파일에 적어둔 환경 변수(OPENAI_API_KEY 등)를 불러옵니다.
    load_dotenv()

    # 불러온 환경 변수에서 OPENAI_API_KEY 값을 꺼냅니다.
    api_key = os.getenv("OPENAI_API_KEY")

    # API Key가 없거나, 예시 문구를 그대로 둔 경우 친절하게 안내하고 종료합니다.
    placeholder = "여기에_본인의_API_KEY를_입력하세요"
    if not api_key or api_key.strip() == "" or api_key.strip() == placeholder:
        print("================================")
        print("OPENAI_API_KEY를 찾을 수 없습니다.")
        print("")
        print("[해결 방법]")
        print("1. .env.example 파일을 복사해서 같은 폴더에 .env 파일을 만들어 주세요.")
        print("2. .env 파일을 열고 아래처럼 본인의 OpenAI API Key를 입력해 주세요.")
        print("   OPENAI_API_KEY=sk-본인의_실제_키")
        print("3. 파일을 저장한 뒤 다시 실행해 주세요: python test_langchain.py")
        print("================================")
        sys.exit(1)

    print("2. OPENAI_API_KEY 불러오기 완료!")

    # 3단계: LangChain을 통해 OpenAI 모델에 간단한 질문을 보냅니다.
    try:
        # 프로젝트에서 사용할 수 있는 모델(gpt-6-luna)을 사용합니다.
        llm = ChatOpenAI(model="gpt-6-luna")

        # 테스트용으로 아주 간단한 질문을 준비합니다.
        question = "LangChain이 무엇인지 초등학생도 이해할 수 있게 한 문장으로 설명해줘."
        print("3. OpenAI에 질문을 보내는 중입니다...")

        # AI에게 질문을 보내고 답변을 받아옵니다.
        response = llm.invoke("자율주행의 핵심기술은 무엇인가요?")

        # 4단계: 응답이 정상적으로 도착하면 성공 메시지와 AI의 답변을 출력합니다.
        print("================================")
        print("LangChain 정상 작동 확인 완료!")
        print("AI 응답:")
        print(response.content)
        print("================================")

    except Exception as error:
        # 실행 중 어떤 오류든 발생하면 입문자용 안내 메시지를 출력합니다.
        print_error_guide(str(error))
        sys.exit(1)


# 이 파일을 직접 실행했을 때만 main() 함수를 실행합니다.
if __name__ == "__main__":
    main()
