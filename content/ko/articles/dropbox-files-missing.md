---
title: Dropbox 파일이 없거나 열리지 않는 경우
summary: Dropbox 앱을 열어 파일 목록을 새로 고치거나 캐시를 지웁니다.
tags: [Dropbox, 드롭박스, 클라우드, 파일, 없음, 사라짐, 다운로드, 캐시, 동기화]
---

Dropbox 파일을 열 때 다음 메시지가 나타나고 파일이 목록에서 사라질 수 있습니다.

> "클라우드 서비스에서 ‘photo.png’을(를) 찾을 수 없어 다운로드할 수 없습니다. 서비스 앱을 열면 이 폴더가 새로 고쳐질 수 있습니다."

**Dropbox에서 파일이 삭제되는 것은 아닙니다.** ExpanseOS는 iPhone의 Dropbox 앱을 통해 파일을 가져옵니다. 이 앱에 저장된 파일 목록이 오래되면 메시지가 나타날 수 있습니다.

## 해결하기

1. iPhone에서 Dropbox 앱을 열고 파일이 있는지 확인합니다. 없으면 dropbox.com의 삭제된 파일을 확인하십시오.
2. ExpanseOS로 돌아가 파일을 다시 엽니다.

해결되지 않으면 Dropbox 앱의 캐시를 지우십시오.

1. iPhone에서 Dropbox 파일을 변경했다면 업로드가 끝날 때까지 기다립니다.
2. Dropbox 앱에서 **Personal**을 탭한 다음 설정 톱니바퀴를 탭합니다.
3. **Native Files.app integration**을 탭한 다음 **캐시 지우기**를 탭합니다.
4. ExpanseOS에서 [파일](expanseos://app/com.pocketdesktop.files)을 열고 파일이 있던 Dropbox 폴더로 이동한 다음 1~2분 정도 화면에 그대로 둡니다.

Dropbox가 목록을 새로 고치면 없어진 파일이 다시 나타납니다. 파일을 다시 다운로드해야 할 수도 있습니다.

Dropbox 앱의 이 이름들은 바뀔 수 있습니다.

## 여전히 안 되는 경우

- Dropbox 앱에서 로그아웃했다가 다시 로그인합니다.
- 파일에서 **파일 › 위치 추가…**를 선택하고 Dropbox 폴더를 다시 고릅니다.
- iPhone의 Apple 파일 앱에서 같은 파일을 엽니다. 거기에서도 안 되면 Dropbox 쪽 문제입니다. 거기에서는 열리면 표시되는 메시지를 함께 [보내 주십시오](expanseos://guide/contact-support).

::: more
참고 항목: [클라우드 저장 공간](expanseos://guide/cloud-storage)
:::
