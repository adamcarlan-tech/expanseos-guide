---
title: Acesse um computador com o Terminal
summary: Entre no seu próprio Mac, PC ou computador Linux e digite comandos nele.
tags: [terminal, SSH, linha de comando, acesso remoto, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, servidor, chave]
app: com.pocketdesktop.terminal
---

O Terminal se conecta a um computador seu por SSH, um padrão para iniciar a sessão e digitar comandos a partir de outro lugar. Os comandos rodam nesse computador, não no iPhone.

## Preparar o computador

Em um Mac:

1. No Mac, abra **Ajustes do Sistema › Geral › Compartilhamento**.
2. Ative o **Acesso Remoto**.
3. Anote o nome de usuário e o endereço mostrados.

Para Linux ou Windows, abra o [Terminal](expanseos://app/com.pocketdesktop.terminal) e escolha o guia de configuração no menu **Conexões**.

## Conectar

1. No Terminal, clique em **Adicionar Computador…** (**⌘N**, Win+N).
2. Digite o endereço e o seu nome de usuário nesse computador.
3. Conecte e inicie a sessão com a sua senha desse computador.

O computador precisa estar ligado, sem repouso, e na mesma rede que o iPhone. Para conectar de outro lugar, escolha **Conexões › Conecte de qualquer lugar** para ver o passo a passo.

## Iniciar a sessão sem senha

Use uma chave. Abra os ajustes do Terminal, escolha **Chaves**, crie uma e depois escolha **Adicionar a um Computador…**. A parte privada da chave fica no iPhone.

## Manter programas em execução

O iPhone encerra as conexões quando é bloqueado. Para os programas continuarem rodando no computador, ative **Manter as sessões no computador**. Isso precisa de um programa gratuito chamado tmux lá. Se ele não estiver instalado, escolha **Instalar tmux…** no menu **⋯** desse computador enquanto estiver conectado.

## Usar o Terminal no iPhone

Sem um monitor conectado, abra o ExpanseOS no iPhone para abrir uma sessão na própria tela dele. Adicione os computadores no monitor antes.

::: more
Para ver e controlar a tela inteira de um computador, veja [Controle outro computador](expanseos://guide/remote-desktop).
:::
