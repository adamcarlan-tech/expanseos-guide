---
title: Usar Terminal con una computadora
summary: Inicia sesión en tu Mac, PC o computadora con Linux y escribe órdenes allí.
tags: [terminal, SSH, línea de comandos, comandos, sesión remota, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, servidor, llave, clave]
app: com.pocketdesktop.terminal
---

Terminal se conecta a una computadora tuya mediante SSH, una forma estándar de iniciar sesión y escribir órdenes desde otro lugar. Las órdenes se ejecutan en esa computadora, no en el iPhone.

## Preparar la computadora

En un Mac:

1. En el Mac, abre **Ajustes del Sistema › General › Compartir**.
2. Activa **Sesión remota**.
3. Anota el nombre de usuario y la dirección que aparecen.

Para Linux o Windows, abre [Terminal](expanseos://app/com.pocketdesktop.terminal) y elige la guía de configuración en el menú **Conexiones**.

## Conectarse

1. En Terminal, haz clic en **Añadir computadora…** (**⌘N**, Win+N).
2. Introduce la dirección y tu nombre de usuario en esa computadora.
3. Conéctate e inicia sesión con la contraseña de esa computadora.

La computadora tiene que estar activa y en la misma red que el iPhone. Para conectarte desde otro lugar, elige **Conexiones › Conéctate desde cualquier lugar** y sigue los pasos.

## Iniciar sesión sin contraseña

Usa una llave. Abre los ajustes de Terminal, elige **Llaves**, crea una y elige **Añadir a una computadora…**. La parte privada de la llave se queda en el iPhone.

## Mantener los programas en ejecución

El iPhone cierra las conexiones cuando se bloquea. Para que tus programas sigan ejecutándose en la computadora, activa **Conservar las sesiones en la computadora**. Para ello, esa computadora necesita un programa gratuito llamado tmux. Si falta, elige **Instalar tmux…** en el menú **⋯** de esa computadora mientras estás conectado.

## Usar Terminal en el iPhone

Cuando no hay ninguna pantalla conectada, abre ExpanseOS en el iPhone para abrir una sesión en su propia pantalla. Antes, añade tus computadoras en el monitor.

::: more
Para ver y controlar todo el escritorio de una computadora, consulta [Controlar otra computadora](expanseos://guide/remote-desktop).
:::
