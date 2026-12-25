# LangChain 정상 작동 확인 프로젝트

## 1. 이 프로젝트의 목적

이 프로젝트는 **내 컴퓨터에 LangChain이 잘 설치되었는지, 그리고 OpenAI API와 정상적으로 연결되는지** 가장 간단한 방법으로 확인하기 위해 만들어졌습니다.

복잡한 기능 없이 딱 한 번 간단한 질문을 보내고, AI의 답변이 잘 돌아오는지만 확인합니다.

### 파일 구성

- `requirements.txt`: 설치해야 할 파이썬 패키지 목록
- `.env.example`: OpenAI API Key를 적는 예시 파일
- `test_langchain.py`: LangChain 작동 여부를 확인하는 실행 파일
- `README.md`: 따라 하기 설명서 (현재 보고 있는 파일)

---

## 2. 설치 방법

먼저 이 프로젝트 폴더에서 터미널을 열고, 아래 명령어를 입력해 필요한 패키지를 설치합니다.

```bash
pip install -r requirements.txt
```

> 파이썬(Python)이 미리 설치되어 있어야 합니다.

---

## 3. `.env.example`을 복사해서 `.env` 파일 만들기

OpenAI API Key는 비밀번호처럼 중요한 정보이기 때문에 코드에 직접 적지 않고 `.env` 파일에 따로 보관합니다.

아래 방법 중 편한 방법 하나를 골라 `.env` 파일을 만들어 주세요.

### 방법 A: 터미널에서 복사하기

- **Windows (PowerShell 또는 명령 프롬프트)**
  ```bash
  copy .env.example .env
  ```

- **Mac / Linux**
  ```bash
  cp .env.example .env
  ```

### 방법 B: 파일 탐색기에서 직접 복사하기

1. `.env.example` 파일을 복사해서 같은 폴더에 붙여넣습니다.
2. 복사된 파일의 이름을 `.env`로 바꿉니다.

---

## 4. OpenAI API Key 넣는 위치

방금 만든 `.env` 파일을 열면 아래와 같은 내용이 들어 있습니다.

```env
OPENAI_API_KEY=여기에_본인의_API_KEY를_입력하세요
```

`여기에_본인의_API_KEY를_입력하세요` 부분을 지우고, 본인의 실제 OpenAI API Key로 바꿔서 저장해 주세요.

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
```

- 등호(`=`) 앞뒤에 띄어쓰기를 넣지 마세요.
- 따옴표(`"` 또는 `'`) 없이 키 값만 그대로 적어 주세요.
- OpenAI API Key는 [OpenAI 플랫폼 페이지](https://platform.openai.com/api-keys)에서 발급받을 수 있습니다.

---

## 5. 실행 명령어

설치와 `.env` 설정이 끝났다면 아래 명령어로 실행합니다.

```bash
pip install -r requirements.txt
python test_langchain.py
```

(이미 2단계에서 `pip install -r requirements.txt`를 실행했다면 `python test_langchain.py`만 실행해도 됩니다.)

현재 `test_langchain.py`는 LangChain을 통해 OpenAI 모델 `gpt-6-luna`에 간단한 질문을 보냅니다.

---

## 6. 성공했을 때 보이는 결과 예시

정상적으로 작동하면 터미널에 아래와 비슷한 결과가 출력됩니다.

```text
1. LangChain 설치 확인 완료! (버전: 1.5.2)
2. OPENAI_API_KEY 불러오기 완료!
3. OpenAI에 질문을 보내는 중입니다...
================================
LangChain 정상 작동 확인 완료!
AI 응답:
LangChain은 인공지능이 책이나 도구를 찾아보고 기억도 활용해 더 똑똑하게 대답하도록 도와주는 연결 도구예요.
================================
```

> AI 응답 문장은 실행할 때마다 조금씩 달라질 수 있습니다.

---

## 7. 자주 발생하는 오류와 해결 방법

### 1) `.env` 파일이 없거나 `OPENAI_API_KEY`를 찾을 수 없다는 메시지가 나올 때
- **원인**: `.env` 파일을 만들지 않았거나, 파일 이름이 잘못되었거나(`.env.txt` 등), API Key를 아직 입력하지 않은 경우입니다.
- **해결 방법**: 프로젝트 폴더에 파일 이름이 정확히 `.env`인지 확인하고, `OPENAI_API_KEY=` 뒤에 실제 키를 입력한 뒤 저장해 주세요.

### 2) `OPENAI_API_KEY`가 잘못되었다는 오류가 나올 때 (401 AuthenticationError 등)
- **원인**: API Key에 오타가 있거나, 복사할 때 앞뒤 공백이 들어갔거나, 이미 삭제/만료된 키를 사용한 경우입니다.
- **해결 방법**: OpenAI 사이트에서 새 API Key를 발급받아 `.env` 파일에 다시 붙여넣고 저장해 주세요.

### 3) 패키지 설치가 안 되어 오류가 날 때 (`ModuleNotFoundError` 등)
- **원인**: `langchain`, `langchain-openai`, `python-dotenv` 패키지가 설치되지 않았거나, 설치한 파이썬 환경과 실행한 파이썬 환경이 다른 경우입니다.
- **해결 방법**: 터미널에서 `pip install -r requirements.txt`를 다시 실행해 주세요. 가상환경(`.venv` 등)을 사용 중이라면 가상환경을 활성화한 상태에서 설치하고 실행해 주세요.

### 4) 인터넷 연결 문제가 발생할 때 (ConnectionError, Timeout 등)
- **원인**: 인터넷이 끊겨 있거나, 회사/학교 네트워크의 방화벽이나 VPN 때문에 OpenAI 서버에 접속하지 못하는 경우입니다.
- **해결 방법**: 인터넷 연결 상태를 확인하고, VPN이나 방화벽 설정을 점검한 뒤 다시 시도해 주세요.

### 5) API 사용량 또는 결제 설정 문제가 발생할 때 (429 InsufficientQuotaError 등)
- **원인**: OpenAI 계정에 결제 수단이 등록되어 있지 않거나, 충전해 둔 API 크레딧이 모두 소진된 경우입니다. (ChatGPT 유료 구독과 OpenAI API 크레딧은 별개입니다.)
- **해결 방법**: [OpenAI Billing 페이지](https://platform.openai.com/settings/organization/billing/overview)에서 결제 수단과 남은 크레딧을 확인하고 충전해 주세요.

### 6) 특정 모델에 접근 권한이 없다는 오류가 나올 때 (403 등)
- **원인**: API Key와 결제는 정상이어도, 해당 OpenAI 프로젝트가 코드에 적힌 모델을 사용할 권한이 없는 경우입니다.
- **해결 방법**: `test_langchain.py`에서 호출하는 모델 이름을, 현재 프로젝트가 사용할 수 있는 모델로 바꿔 주세요. 이 프로젝트에서는 `gpt-4o-mini` 대신 `gpt-6-luna`를 사용하도록 수정했습니다.

---

## 8. 지금까지의 작업 내용

### 8-1. 프로젝트 준비

- LangChain 설치와 OpenAI API 연결을 확인하는 최소 예제를 구성했습니다.
- 필요한 패키지는 `requirements.txt`에 정리했습니다.
  - `langchain`
  - `langchain-openai`
  - `python-dotenv`
- API Key는 코드에 직접 넣지 않고 `.env`에서 불러오도록 `test_langchain.py`를 작성했습니다.
- `python test_langchain.py`를 실행하면 아래 순서로 동작합니다.
  1. LangChain 등 필요한 패키지가 설치되어 있는지 확인
  2. `.env`의 `OPENAI_API_KEY` 불러오기
  3. OpenAI 모델에 간단한 질문 1개 보내기
  4. 응답이 오면 성공 메시지와 AI 답변 출력

### 8-2. 처음 실행에서 발생한 문제

설치와 API Key 불러오기는 성공했지만, 모델 호출 단계에서 아래 오류가 발생했습니다.

```text
[상세 오류 내용] Error code: 403 - Project `proj_K68ytHpyfrDkWAZAQCehbxeB` does not have access to model `gpt-4o-mini`
```

- **의미**: 현재 OpenAI 프로젝트가 `gpt-4o-mini` 모델을 사용할 권한이 없다는 뜻입니다.
- **당시 상태**: LangChain 설치 확인과 API Key 불러오기는 완료되었고, 3단계에서 질문을 보낸 뒤 실패했습니다.

### 8-3. 해결 작업

`test_langchain.py`에서 호출 모델을 `gpt-4o-mini`에서 `gpt-6-luna`로 변경했습니다.

변경 전:

```python
llm = ChatOpenAI(model="gpt-4o-mini")
```

변경 후:

```python
llm = ChatOpenAI(model="gpt-6-luna")
```

### 8-4. 수정 후 재실행 결과

같은 명령어로 다시 실행한 결과, LangChain 설치 확인, API Key 불러오기, 모델 응답까지 정상적으로 완료되었습니다.

```text
1. LangChain 설치 확인 완료! (버전: 1.5.2)
2. OPENAI_API_KEY 불러오기 완료!
3. OpenAI에 질문을 보내는 중입니다...
================================
LangChain 정상 작동 확인 완료!
AI 응답:
LangChain은 인공지능이 책이나 도구를 찾아보고 기억도 활용해 더 똑똑하게 대답하도록 도와주는 연결 도구예요.
================================
```

### 8-5. 현재 상태 요약

| 항목 | 상태 |
| --- | --- |
| 패키지 설치 | 완료 (`langchain` 1.5.2) |
| `.env`의 `OPENAI_API_KEY` | 정상 로드 |
| 사용 모델 | `gpt-6-luna` |
| `python test_langchain.py` | 성공 |
