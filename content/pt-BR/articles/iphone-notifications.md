---
title: Notificações do iPhone no monitor
summary: Use o app Atalhos da Apple para mostrar mensagens, códigos de verificação e outras notificações na mesa.
tags: [notificações, Mensagens, SMS, código de verificação, dois fatores, 2FA, Atalhos, automação, WhatsApp, Mostrar no monitor]
apps: [com.pocketdesktop.system]
---

O ExpanseOS pode mostrar as notificações que o iPhone recebe, como mensagens novas e códigos de verificação. Ele usa uma automação no app Atalhos da Apple, que você configura uma vez. É preciso ter o iOS 27 ou posterior.

## Configurar o Mensagens

1. No monitor, abra os [ajustes de Notificações](expanseos://settings/notifications). Em **Apps do iPhone**, clique em **Como configurar**. **Ver vídeo** mostra os passos.
2. Clique em **Obter atalho**. No iPhone, toque em **Adicionar Atalho**.
3. No Atalhos, volte à **Biblioteca** e toque em **Automação**.
4. Ative o botão da nova automação.

Se o Atalhos pedir para deixar o atalho acessar o Mensagens, toque em **Permitir Sempre**.

## Configurar outro app

Crie uma automação para cada app.

1. No Atalhos do iPhone, abra **Automação** e toque no botão de adicionar.
2. Escolha **Notificação** e depois um app.
3. Ative **Executar Imediatamente** e toque em **Seguinte**.
4. Escolha **Nova Automação em Branco**.
5. Adicione a ação **Mostrar no monitor**.
6. Defina **App**, **Título**, **Corpo**, **Remetente** e **Destinatários** com os valores correspondentes da notificação.
7. Toque em **OK**.

O app passa a aparecer em **Apps do iPhone** depois da primeira notificação. Clique nele ali para mudar a aparência das notificações dele ou desativá-las.

## Ler e abrir uma notificação

Clique em uma notificação para expandi-la e ler o texto todo. **Copiar** copia o texto. **Abrir em**, seguido do nome do app, abre o app.

- Se você instalou o mesmo serviço como app web no ExpanseOS, ele abre no monitor. Senão, o app abre no iPhone, e o monitor mostra a tela do iPhone até você voltar ao ExpanseOS.
- Com o atalho pronto do Mensagens, uma mensagem abre na própria conversa. Se o ExpanseOS precisar consultar quem a enviou, o iPhone pede uma vez o acesso aos contatos.
- Enquanto o mesmo serviço estiver aberto no ExpanseOS e puder enviar notificações, você vê só a notificação dele, não uma segunda cópia do iPhone.

Para apps que não sejam o Mensagens, o iOS repassa só os primeiros 256 caracteres. Abra o app para ler o resto.

## Usar um código de verificação

Uma notificação com um código tem um botão **Preencher** quando há um campo de código selecionado em uma página web. Senão, ela tem **Copiar código**. A notificação é removida depois de 3 minutos.

## Se nada aparecer no monitor

- Confira se a automação está ativada no Atalhos e definida como **Executar Imediatamente**.
- Confira se os campos de **Mostrar no monitor** estão preenchidos.
- Nos [ajustes de Notificações](expanseos://settings/notifications), confira se o **Silêncio** está desativado e se o app não está desativado.
- Mantenha a mesa no monitor. As notificações que chegam enquanto ela não está lá não são mostradas depois.

O ExpanseOS não salva as notificações do iPhone. Elas somem quando ele é fechado.
