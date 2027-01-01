#!/usr/bin/env python3
"""주 3회, topics.json에서 아직 초안이 없는 다음 주제 1개의 뼈대 초안을 만든다.

자동 발행이 아니다. 피클이 본문을 채우고 가격·구성을 확인한 뒤 발행한다.
이미 drafts/에 같은 slug 파일이 있으면 건너뛰므로 중복 생성되지 않는다.
"""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
HUB = "https://goethe9866.github.io/"

TEMPLATE = """# {title}

발행 담당: 피클. 이 파일은 자동 생성된 뼈대이며, 아래 [채우기]를 실제 내용으로 바꾼 뒤 발행한다.
키워드: {keyword} / 연결 상품: {product}
방향: {angle}

## 본문 (복붙용)

[채우기: 첫 문단에서 질문에 바로 답하기. 키워드를 제목 앞부분과 첫 문단에 자연스럽게 한 번씩만.]

※ 이 글의 링크는 제휴 링크이며, 구매 시 일정 수수료를 받을 수 있습니다.

### 먼저 확인할 것
- [채우기: 핵심 기준 1]
- [채우기: 핵심 기준 2]
- [채우기: 핵심 기준 3]

### 자세히 보기
[채우기: 기준별 설명. 효능을 단정하는 표현 금지, 가격을 쓸 경우 발행 직전 허브에서 재확인.]

### 정리
[채우기: 어떤 분께 맞는지 한 줄로.]

관련 상품은 아래 링크 모음에서 확인할 수 있어요.
{hub}

가격과 구성은 판매처 사정에 따라 달라질 수 있으니, 주문 전 링크에서 한 번 더 확인해 주세요.

## 발행 체크 (피클용)
- [ ] [채우기] 전부 실제 내용으로 교체
- [ ] 상품 가격·구성 변동 확인
- [ ] 제휴 고지 문구 유지
- [ ] 효능 단정 표현 없음
- [ ] 관련 글 내부 링크 2~3개, 허브 링크 1개
"""


def main() -> None:
    topics = json.loads((ROOT / "topics.json").read_text(encoding="utf-8"))
    drafts = ROOT / "drafts"
    drafts.mkdir(exist_ok=True)
    for topic in topics:
        path = drafts / f"{topic['slug']}.md"
        if path.exists():
            continue
        path.write_text(TEMPLATE.format(hub=HUB, **topic), encoding="utf-8")
        print(f"created {path.name} on {date.today().isoformat()}")
        return
    print("all topics already drafted; add new topics to topics.json")


if __name__ == "__main__":
    main()
