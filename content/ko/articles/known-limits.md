---
title: iPhone의 제한 사항
summary: iPhone과 iOS에서 오는 제한과 대안을 소개합니다.
tags: [제한, 한계, 모니터 2대, 듀얼 모니터, 확장, 16:9, 울트라와이드, Google Drive, OneDrive, Apple 메모, Chromecast, DisplayLink]
---

ExpanseOS는 iOS가 모든 앱에 정한 규칙 안에서 작동합니다. 자주 문의하는 제한은 다음과 같습니다.

## 디스플레이

- **디스플레이는 한 번에 하나.** iOS는 앱에 외장 디스플레이 하나를 제공합니다. 출력이 두 개인 도킹 스테이션은 둘 다 같은 화면을 표시합니다.
- **16:9 화면.** 더 넓은 디스플레이는 화면을 늘립니다. [형태를 보정](expanseos://guide/picture-dim-flickers-or-wrong-size)할 수 있습니다.
- **Lightning 포트가 있는 iPhone은 1080p.**
- **대기 상태 없음.** 앱은 화면을 검게 할 수 있지만 디스플레이를 끌 수는 없습니다.
- **Chromecast와 DisplayLink 도킹 스테이션 불가.** 케이블이나 AirPlay를 사용하십시오.

## iPhone 앱

- iOS는 ExpanseOS의 윈도우에 [다른 iPhone 앱](expanseos://guide/iphone-apps-on-the-monitor)을 표시하는 것을 허용하지 않습니다.
- 다른 iPhone 앱이 맨 앞으로 오면 ExpanseOS로 돌아올 때까지 iOS가 디스플레이에 iPhone 화면을 표시합니다.

## 마우스, 키보드, 사운드

- 마우스는 AssistiveTouch가 필요합니다.
- AssistiveTouch 버튼이 있는 자리에서는 오른쪽 클릭이 일반 클릭처럼 작동합니다.
- **⌘Q**(Win+Q)는 iPhone의 홈 화면으로 이동합니다. **⌥Q**(Alt+Q)를 사용하십시오.
- HDMI에서는 디스플레이에서 음량을 바꿉니다.

## 파일, 메모, 암호

- Google Drive와 OneDrive 앱은 다른 앱이 폴더를 여는 것을 허용하지 않습니다. [웹](expanseos://app/com.pocketdesktop.web)에서 사용하십시오.
- 앱은 Apple 메모를 읽을 수 없습니다. 대신 웹에서 [icloud.com/notes](https://www.icloud.com/notes)를 여십시오.
- Apple 암호에서 가져온 암호는 복사본입니다. 이후 Apple 암호의 변경 사항은 ExpanseOS에 나타나지 않습니다.

## 알림

- iPhone 알림에는 iOS 27과 [단축어에서의 한 번의 설정](expanseos://guide/iphone-notifications)이 필요합니다.
- 메시지가 아닌 앱은 iOS가 처음 256자만 전달합니다.
