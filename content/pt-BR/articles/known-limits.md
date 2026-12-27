---
title: Limitações do iPhone
summary: Limites que vêm do iPhone e do iOS e o que você pode fazer no lugar.
tags: [limites, limitações, dois monitores, monitor duplo, estender, 16:9, ultrawide, Google Drive, OneDrive, Notas da Apple, Chromecast, DisplayLink]
---

O ExpanseOS funciona dentro das regras que o iOS impõe a todos os apps. Estes são os limites sobre os quais mais perguntam.

## Monitores

- **Um monitor por vez.** O iOS dá aos apps um monitor externo. Um dock com duas saídas mostra a mesma imagem nas duas.
- **Imagem 16:9.** Monitores mais largos a esticam. Você pode [corrigir o formato](expanseos://guide/picture-dim-flickers-or-wrong-size).
- **1080p em iPhones com porta Lightning.**
- **Sem modo de espera.** Um app pode deixar a imagem preta, mas não pode desligar o monitor.
- **Sem Chromecast nem docks DisplayLink.** Use um cabo ou o AirPlay.

## Apps do iPhone

- O iOS não permite que o ExpanseOS mostre [outros apps do iPhone](expanseos://guide/iphone-apps-on-the-monitor) em suas janelas.
- Quando outro app do iPhone passa para a frente, o iOS mostra a tela do iPhone no monitor até você voltar ao ExpanseOS.

## Mouse, teclado e som

- O mouse precisa do AssistiveTouch.
- O clique direito age como um clique comum no ponto onde fica o botão do AssistiveTouch.
- **⌘Q** (Win+Q) vai para a Tela de Início do iPhone. Use **⌥Q** (Alt+Q).
- Por HDMI, o volume é ajustado no monitor.

## Arquivos, notas e senhas

- Os apps Google Drive e OneDrive não permitem que outros apps abram suas pastas. Use-os no [Web](expanseos://app/com.pocketdesktop.web).
- Os apps não podem ler o Notas da Apple. Abra [icloud.com/notes](https://www.icloud.com/notes) no Web.
- As senhas que você importa das Senhas da Apple são uma cópia. Alterações posteriores lá não aparecem no ExpanseOS.

## Notificações

- As notificações do iPhone precisam do iOS 27 e de uma [configuração única no Atalhos](expanseos://guide/iphone-notifications).
- Para apps que não sejam o Mensagens, o iOS repassa só os primeiros 256 caracteres.
