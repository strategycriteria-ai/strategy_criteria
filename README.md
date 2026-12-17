# <a name="strategy-is-criteria"></a>![Strategy Is Criteria](docs/images/logo.svg)

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Français](README.fr.md)

**사업 결정을 앞두고 보고서나 발표 자료가 필요할 때 쓰는 AI 스킬입니다.** 결정할 일과 판단 기준, 지금까지 확인한 수치를 알려 주세요. 100가지 분석 방법 중 필요한 것을 골라 결론과 근거를 정리합니다.

예를 들어 마케팅팀이 다음 달 광고비를 늘릴지 검토한다면, 같은 분석을 **팀장용 보고서 1쪽**이나 **임원회의용 PPT 5장**으로 받을 수 있습니다.

[설치와 사용법](#설치와-사용법) · [다른 사례 보기](#상황별-사용-예시) · [책 소개](#책-소개)

![이번 달 광고비를 첫 결제 고객 수로 나눕니다. 50명이면 1인당 6만 원, 60명이면 5만 원입니다. 10명 모두 첫 결제인지 확인할 때까지 증액을 보류한다는 결론은 보고서와 PPT에서 같습니다.](docs/images/report-or-slides.ko.svg)

**이렇게 물어보세요** · 설치 후 새 대화에 아래 예시를 붙여 넣으세요. 수치는 가상입니다.

```text
Strategy Is Criteria로 검토해 주세요.
다음 달 광고비를 늘려도 될까요?

이번 달 광고비는 300만 원입니다.
광고로 유치한 첫 결제 고객 한 명당
광고비가 5만 원 이하여야 증액합니다.
50명은 확인됐고, 10명은 첫 결제인지
아직 모릅니다. 금요일까지 결제 내역을
확인할 예정입니다.

지금 정보로 팀장에게 보낼
1쪽 보고서를 써 주세요.
```

**답변 예시 ① 팀장용 보고서 상단**

![보고서 상단 캡처. 광고비 증액을 보류합니다. 300만 원을 첫 결제 고객 수로 나누면 50명일 때 6만 원, 60명일 때 5만 원입니다.](docs/images/outputs/report.ko.png)

<details>
<summary>보고서 내용을 글로 읽기</summary>

> **다음 달 광고비 증액 보류 — 나머지 10명 모두 첫 결제 고객인지 확인 후 결정**

확인된 50명만 계산하면 1인당 광고비가 **6만 원**입니다. 나머지 10명도 모두 첫 결제 고객이라면 총 60명으로, 1인당 **5만 원**이 돼 증액 기준을 충족합니다.

금요일까지 결제 내역에서 나머지 10명의 첫 결제 여부를 확인해 주세요.

</details>

**답변 예시 ② 임원회의용 PPT의 네 번째 슬라이드**

보고서를 받은 대화에서 아래 문장을 보내세요. 제목을 확인하고 “이대로 5장 모두 작성해 주세요”라고 하면 각 장에 본문과 출처를 넣습니다.

```text
방금 보고서를 임원회의용 PPT 5장으로
바꿔 주세요. 결론과 수치는 유지하고
먼저 제목 5개만 보여 주세요.
```

![슬라이드 4 캡처. 10명 모두 첫 결제라면 1인당 50,000원으로 증액 기준을 충족합니다. 9명만 첫 결제라면 약 50,847원으로 기준을 넘습니다.](docs/images/outputs/slide-4.ko.png)

<details>
<summary>슬라이드 5장의 제목 보기</summary>

1. **다음 달 광고비 증액 보류 — 나머지 10명 모두 첫 결제 고객인지 확인 후 결정**
2. 증액 기준을 맞추려면 첫 결제 고객 60명이 필요합니다
3. 현재 확인된 50명 기준으로는 1인당 광고비가 6만 원입니다
4. 한 명이라도 재결제 고객이면 증액 기준을 넘습니다
5. 금요일까지 10명의 결제 내역을 확인합니다

</details>

**PPT만 필요하다면** 첫 질문의 마지막 문장을 “임원회의용 PPT 5장을 지금 모두 작성해 주세요”로 바꾸세요. 사용하는 AI 도구가 파일 생성을 지원하면 `.pptx`로, 그렇지 않으면 슬라이드별 원고로 받을 수 있습니다. 서식은 도구에 따라 달라집니다.

## 내 상황에 맞게 질문하기

**무엇을 결정할지, 어떤 조건을 지켜야 하는지, 지금까지 무엇을 확인했는지** 적어 주세요. 모르는 수치는 비워 두세요. 분석 방법을 직접 고를 필요는 없습니다.

> [결정할 일]을 [기한]까지 정해야 해요. 꼭 지켜야 할 조건은 [조건]이고, 지금 확인한 건 [사실]이에요. 지금 정보로 판단해 주고, 어떤 경우에 결론이 바뀌는지도 알려 주세요.

## 빠른 시작

이번에는 새 시장에 진출하려는 회사의 사례입니다. 이 문서의 예시는 모두 가상입니다.

> Strategy Is Criteria로 검토해 주세요. 고객사 네 곳이 구매의향서에 서명했지만 아직 주문을 확정한 곳은 없어요. 새 시장에서 6주 안에 판매를 시작하려면 협력사가 필요해요. 지금 정식 출시해도 될까요? 일단 아는 범위에서 답해 주세요.

![6월 30일 답변 예시. 구매의향서에 서명한 고객사는 4곳이지만 구매를 확정한 곳은 없습니다. 정식 출시는 미루고 협력사에 6주 안에 시범 판매를 시작할 수 있는지 확인하세요.](docs/images/decision-flow.ko.svg)

“일단 아는 범위에서 답해 주세요”라고 하면 현재 정보로 판단한 내용을 먼저 알려 줍니다. 이 말이 없으면 답하기 전에 필요한 정보를 물어볼 수 있습니다.

## 2주 뒤, 답이 달라진 이유

같은 대화에서 새로 확인한 내용을 알려 주세요.

> 오늘은 7월 14일이에요. 고객사 두 곳이 구매의향서를 철회했어요. 남은 28일 안에 판매를 시작할 수 있다는 확답을 받아야 해요. A사는 45일이 걸린다고 했고, B사는 30일 정도로 예상해요. 그래도 시범 판매를 해 볼까요? 지금 정보로 답해 주세요.

![7월 14일 답변 예시. 남은 28일보다 A사의 확정 일정은 17일, B사의 예상 일정은 2일 더 걸립니다. 시범 판매도 보류하는 편이 좋습니다.](docs/images/harborlight.ko.svg)

**언제 다시 검토할까요?** 협력사가 기한 안에 판매를 시작할 수 있다고 확답할 때입니다. [하버라이트의 전체 사례 보기(영어)](docs/use-case-market-entry.md)

## 프레임워크는 어떻게 고를까요?

스킬은 먼저 **무엇을 알면 결정이 달라질지** 따져 봅니다. 100개 프레임워크 중 지금 가진 자료로 그 질문에 답할 수 있는 방법만 고릅니다. 역할이 겹치면 하나만 쓰고, 한 번에 최대 세 가지를 사용합니다.

![시범 판매가 가능한지 검증하려고 가설 트리를 선택합니다. 사용자가 정한 조건은 28일 안에 판매를 시작한다는 확답입니다. A사는 45일이 걸리고 B사도 30일을 예상하므로 시범 판매를 보류합니다.](docs/images/framework-choice.ko.svg)

**왜 가설 트리를 썼을까요?** B사가 더 빠르더라도 28일을 넘기면 시범 판매를 시작할 수 없습니다. 그래서 두 회사를 비교하기 전에 ‘한 곳이라도 기한을 맞출 수 있다’는 가정부터 확인했습니다.

그림의 세 갈래는 각각 다른 질문에 쓰는 방법입니다. 비교 기준이나 근거가 부족하면 점수를 매기지 않고 무엇을 더 확인해야 할지 알려 줍니다.

## 사용 순서

새로운 사실이 확인되면 같은 대화에서 알려 주세요. 시범 판매 사례라면 “처음에는 소규모 시범 판매를 검토했는데 지금은 왜 보류하는 건가요?”라고 물어보세요. 발표가 필요하면 근거와 결론은 그대로 두고 형식만 바꿔 달라고 하면 됩니다.

## 보고서와 슬라이드 중 고르기

![같은 막대그래프와 기준선을 담은 한 페이지짜리 보고서와 발표 슬라이드.](docs/images/report-and-slides.webp)

원하는 형식을 미리 말하면 스킬이 다시 묻지 않습니다. 형식을 정하지 않으면 “어떤 형식으로 받을까요?”라고 한 번 묻습니다. 형식 없이 “지금 답해 주세요”라고 하면 바로 보고서를 씁니다.

- **보고서** · “다음 달 광고비를 늘려도 될까요? 지금 확인한 내용을 1쪽 보고서로 써 주세요.”
- **슬라이드** · “시범 판매를 보류한 이유를 슬라이드로 써 주세요. 먼저 개요를 보여 주세요.” 5~7장 분량의 개요를 확인한 뒤 본문을 받습니다. “지금 전체를 작성해 주세요”라고 하면 바로 작성합니다.
- **기존 분석을 발표 자료로** · “방금 보고서를 슬라이드로 바꿔 주세요. 수치와 출처, 선택지 순위는 그대로 유지해 주세요.”

보고서 첫 줄과 첫 슬라이드 제목에는 **진행·보류·중단** 중 같은 판단과 그 이유가 들어갑니다. 자료가 부족하면 중단으로 단정하지 않습니다. 한 가지만 확인하면 될 때는 그 조건만 적습니다.

예를 들어 광고비 사례에서 금요일이라는 일정을 알려 주지 않았다면, 날짜를 임의로 정하지 않고 이렇게 씁니다.

> 다음 행동: 결제 내역에서 나머지 10명이 이전에 결제한 적이 있는지 확인하세요. 기한: [확인 필요]

`.pptx` 파일은 사용 중인 앱에서 만들 수 있을 때만 제공됩니다. [형식별 작성 기준(영어)](references/output-formats.md)

## 상황별 사용 예시

궁금한 질문을 펼쳐 보세요. 세 사례 모두 가상입니다.

<details>
<summary>투자 전 기업 조사 · 매출이 20% 늘었는데, 최대 고객사를 빼도 성장했을까요?</summary>

> 가온테크에 투자할지 검토 중이에요. 2024년에서 2025년 사이에 연결 매출이 1,000억 원에서 1,200억 원으로 늘었어요. 두 해 모두 가장 큰 고객이었던 A사 매출은 200억 원에서 400억 원으로 늘었고요. A사를 뺀 매출도 늘었을 때만 더 조사하려고 해요. 이 조건에 맞나요? 두 해의 사업보고서에서 확인한 수치는 공시일과 표 이름을 적어 주세요.

**답변 예시 · A사를 제외한 매출은 두 해 모두 800억 원입니다.** 전체 매출이 200억 원 늘어난 건 A사에 그만큼 더 팔았기 때문입니다. 다른 고객사 매출도 늘어야 한다는 조건은 충족하지 못했습니다.

| 매출(억 원) | 2024년 | 2025년 | 증감 |
|---|---:|---:|---:|
| 전체 | 1,000 | 1,200 | +200 |
| A사 | 200 | 400 | +200 |
| A사 제외 | 800 | 800 | 0 |

주신 수치로 계산한 결과입니다. 보고서 원문이 없어 공시일과 표는 확인하지 못했습니다. 두 보고서의 ‘주요 고객’ 주석에서 같은 고객사의 매출을 같은 기준으로 집계했는지 먼저 확인해 보세요.

**왜 이슈 트리(F089)를 썼나요?** 매출이 어디서 늘었는지 보려면 전체 성장률만으로는 부족합니다. 그래서 A사와 나머지 고객사로 나눠 매출 변화를 비교합니다.

**아직 수치를 모른다면** 두 해의 사업보고서나 공시 링크를 첨부하고 이렇게 물어보세요.

> [회사명]의 두 사업보고서에서 연결 매출과 최대 고객사 매출을 찾아 연도별로 비교해 주세요. 두 해의 최대 고객사가 같은 회사인지 알 수 없다면, 같은 회사라고 가정하지 말고 어떤 정보가 더 필요한지 알려 주세요.

</details>

<details>
<summary>카페 2호점 · 하루 90잔을 팔면 한 달에 얼마나 부족할까요?</summary>

> 한 달에 25일 영업하고 월 고정비는 600만 원이에요. 커피 한 잔에 5,000원을 받고 재료비와 포장비로 2,500원을 써요. 하루 90잔을 팔면 한 달에 얼마가 모자라나요? 지금 답해 주세요.

**답변 예시 · 한 달에 37만 5천 원이 부족합니다.** 한 잔에 2,500원이 남습니다. 하루 90잔씩 25일 팔면 562만 5천 원이 남아 월 고정비 600만 원을 다 낼 수 없습니다.

**왜 손익분기점 분석(F077)을 썼나요?** 고정비를 충당하려면 하루 96잔을 팔아야 하므로 매일 6잔이 부족합니다. 하루 6잔 × 잔당 2,500원 × 25일 = 월 37만 5천 원입니다.

</details>

<details>
<summary>납품업체 선정 · 100만 원 더 저렴한 곳이 납기를 못 맞춘다면요?</summary>

> 같은 물량에 대해 두 업체가 가격과 납기를 확정했어요. A사는 900만 원에 14일, B사는 1,000만 원에 8일이 걸려요. 주말을 포함해 10일 안에 꼭 받아야 해요. 이 조건을 지키는 곳 중 총액이 싼 쪽을 고르려면 어디에 맡겨야 할까요?

**답변 예시 · B사만 기한을 맞출 수 있습니다.** A사는 100만 원 저렴하지만 납기가 4일 늦습니다. A사가 900만 원에 10일 이내 납품을 확약할 수 있는지 확인해 보세요. 가능하다면 A사가 더 유리합니다.

**왜 의사결정표(F097)를 썼나요?** 두 제안을 같은 기준으로 비교하되, 반드시 지켜야 하는 조건이 있습니다. 납기를 지킬 수 있는 업체만 남긴 뒤 총액을 비교합니다.

</details>

## 설치와 사용법

[ZIP 다운로드](https://github.com/strategycriteria-ai/strategy_criteria/archive/refs/heads/main.zip) · GitHub 계정이 없어도 됩니다. 저장소의 **Code → Download ZIP**으로 받아도 같습니다.

압축을 풀고 `SKILL.md`와 `references/`가 들어 있는 `strategy_criteria-main` 폴더의 이름을 `strategy-is-criteria`로 바꾸세요. 아래에서 사용하는 도구 하나만 고르면 됩니다.

- [Claude](docs/installation.md#claude-hosted) · 이름을 바꾼 폴더를 다시 압축해 **Plugins → Add → Upload plugin**에서 올리세요.
- [Cursor](docs/installation.md#cursor) · `strategy-is-criteria` 폴더를 프로젝트의 `.cursor/skills/`에 넣으세요.
- [ChatGPT](docs/installation.md#chatgpt) · 업로드가 허용된 계정에서 **Plugins → Skills → Add → Upload**를 선택하세요.

설치한 뒤 새 대화에서 위의 [광고비 질문](#strategy-is-criteria)을 보내세요. Codex에서는 첫 줄을 `$strategy-is-criteria`로 바꾸면 됩니다.

**Grok Bot이나 Muse(Meta)를 쓴다면** 별도로 설치할 필요가 없습니다. 대화창에 `strategy-is-criteria.txt`를 첨부하고 아래처럼 질문하세요. ZIP만 있다면 압축을 푼 뒤 [첨부 파일 만들기](docs/installation.md#chat-file)를 참고하세요.

> 첨부한 Strategy Is Criteria를 활용해서 다음 질문에 답해 주세요. 필요한 프레임워크를 읽을 수 없다면 어떤 자료가 빠졌는지 알려 주세요. 질문: [궁금한 내용]

[ZIP 설치 안내(영어)](docs/installation.md#install-from-a-zip) · [에이전트별 설정(영어)](docs/installation.md#platform-setup)

<details>
<summary>macOS·Linux에서 Git으로 설치하기</summary>

아래 명령을 한 번만 실행하세요. Windows 사용자는 [PowerShell 설치 안내](docs/installation.md#shared-checkout)를 참고하세요.

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/strategycriteria-ai/strategy_criteria.git ~/.agents/skills/strategy-is-criteria
test -f ~/.agents/skills/strategy-is-criteria/SKILL.md
```

</details>

**민감한 정보는 입력하지 마세요.** 개인을 식별할 수 있는 내용은 가리고, 민감한 수치는 범위로 표시하세요. 영업비밀, 미공개 재무 정보, 계약서 원문은 제외하세요.

| 에이전트 | [시작하는 방법](docs/installation.md) |
|---|---|
| Claude Code | [`/strategy-is-criteria`](docs/installation.md#claude-code) |
| Claude hosted | [업로드한 스킬](docs/installation.md#claude-hosted)을 켜고 질문하세요. |
| ChatGPT | 업로드를 허용하는 워크스페이스에서 [스킬을 추가](docs/installation.md#chatgpt)하세요. |
| Codex | [`$strategy-is-criteria`](docs/installation.md#codex) |
| Cursor | Agent에게 [`strategy-is-criteria`](docs/installation.md#cursor) 사용을 요청하세요. |
| Gemini CLI | [`/skills list`](docs/installation.md#gemini-cli)로 확인한 뒤 이름으로 요청하세요. |
| OpenClaw | [`/skill strategy-is-criteria`](docs/installation.md#openclaw) |
| OpenCode | [`strategy-is-criteria`](docs/installation.md#opencode) 사용을 요청하세요. |
| Hermes Agent | [`/strategy-is-criteria`](docs/installation.md#hermes-agent) |
| Grok Bot | [파일을 첨부해 먼저 써 보세요.](docs/installation.md#grok-bot) 마음에 들면 분석 절차를 `strategy-is-criteria`라는 비공개 스킬로 저장해 달라고 하세요. |
| Muse | [대화창에 파일을 첨부](docs/installation.md#muse)하고 그 내용을 바탕으로 분석해 달라고 하세요. |

OpenClaw · `openclaw skills check` · [별도 경로 설정(`OPENCLAW_STATE_DIR`)](docs/installation.md#openclaw)

## 책 소개

**『CRITERIA: 비즈니스 판단의 기준』** · Joonmo Park, Eungang Choi 지음

이 책은 경영 문제를 분석하는 100가지 방법을 소개합니다. Strategy Is Criteria는 그중에서 질문에 맞는 방법을 골라 실제 결정에 필요한 기준을 짚어 줍니다.

[광고비 사례](#strategy-is-criteria)에서는 증액 기준을 충족하려면 첫 결제 고객이 몇 명 필요한지 계산했고, [시장 진출 사례](#빠른-시작)에서는 협력사가 기한을 맞출 수 있는지부터 확인했습니다. 책에서는 이렇게 질문에 따라 달라지는 분석 방법을 여섯 분야로 나눠 살펴봅니다.

책을 구매하지 않아도 스킬의 모든 기능을 쓸 수 있습니다.

## 의사결정 6단계와 프레임워크 6개 분야

공급업체 두 곳을 비교하는 것처럼 필요한 부분만 물어봐도 됩니다. 처음부터 차근차근 검토하고 싶다면 결정할 일과 기한, 중요하게 생각하는 조건을 알려 주세요. 스킬이 근거를 유형별로 표시하고 확인된 사실과 추정치를 구분해 줍니다.

다른 대화에서 이어 가려면 “지금까지 논의한 내용을 `strategy_state`로 정리해 주세요”라고 요청한 뒤, 새 대화에 그 요약을 붙여 넣으세요.

<details>
<summary>프레임워크 100개를 어떻게 활용하나요?</summary>

질문 하나만 살펴볼 수도 있고, 여러 번 대화를 이어 가면서 결정을 내릴 수도 있습니다. 먼저 질문과 제약 조건을 정리한 뒤 선택지를 비교하고, 수치를 검토하고, 어떤 조건에서 진행할지 정합니다.

[프레임워크 100개](references/tool-index.md)는 주제에 따라 여섯 분야로 나뉩니다. 각 프레임워크를 언제 어떻게 쓸지 간단히 정리한 안내문을 ‘카드’라고 합니다. 한 번 답할 때는 최대 세 개의 프레임워크를 사용합니다.

| 분야 | 카드 번호 |
|---|---|
| 외부 환경과 산업 | [F001–F015](references/domain-1-external-industry.md) |
| 고객과 시장 | [F016–F035](references/domain-2-customer-market.md) |
| 역량과 운영 | [F036–F055](references/domain-3-capability-operations.md) |
| 조직과 변화 | [F056–F070](references/domain-4-organization-change.md) |
| 재무와 투자 | [F071–F085](references/domain-5-finance-investment.md) |
| 문제 해결과 의사결정 | [F086–F100](references/domain-6-problem-decision.md) |

</details>

## 더 알아보기

- [정보가 부족할 때 답하는 방법](references/lay-path.md) · [스킬 실행 지침](SKILL.md)
- [유지관리와 테스트](docs/maintaining.md)

<details>
<summary>출처와 저작자 표시, 사례 원문</summary>

프레임워크의 출처는 `criteria-business-judgment-frameworks-100-v2.55.pdf`입니다. 원본 PDF는 저장소에 포함되어 있지 않습니다.

- Page count: 288
- `PDF viewer page = printed footer + 2`
- SHA-256 `ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59`

평가에는 NVIDIA의 [Nemotron-Personas-Korea](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea)와 [Nemotron-Personas-USA](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA)에 수록된 가상 인물 정보를 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)에 따라 사용했습니다. 데이터는 NVIDIA에서 별도로 제공합니다.

하버라이트의 첫 판단과 그 결론을 바꿀 조건을 담은 영어 원문입니다.

```text
Preferred: bounded pilot within the approved limit.
Reversal threshold: prefer hold if no confirmed activation path fits the six-week limit.
```

</details>

## 라이선스

Copyright (c) 2026 Joonmo Park, Eungang Choi

이 프로젝트에서 작성한 스킬 지침, 프레임워크 해설, 코드, 문서, 도식에는 [MIT 라이선스](LICENSE)를 적용합니다. 상업적으로 이용하거나 수정·재배포·판매할 수 있습니다. 전체 또는 상당 부분을 복사할 때는 저작권 표시와 이용 허락 문구를 그대로 포함해 주세요.

책은 별도의 저작물입니다. 원고, PDF, 표지, 본문 편집 디자인에는 이 라이선스가 적용되지 않으며, 도서에 관한 모든 권리는 각 권리자에게 있습니다. [도서 저작권과 외부 자료 출처](NOTICE)를 참고하세요.
