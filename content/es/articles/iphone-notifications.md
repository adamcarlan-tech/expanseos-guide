---
title: Notificaciones del iPhone en el monitor
summary: Usa la app Atajos de Apple para ver mensajes, códigos de verificación y otras notificaciones en el escritorio.
tags: [notificaciones, Mensajes, SMS, código de verificación, dos factores, 2FA, Atajos, automatización, WhatsApp, Mostrar en el monitor]
apps: [com.pocketdesktop.system]
---

ExpanseOS puede mostrar las notificaciones que recibe tu iPhone, como mensajes nuevos y códigos de inicio de sesión. Usa una automatización de la app Atajos de Apple que se configura una sola vez. Necesitas iOS 27 o posterior.

## Configurar Mensajes

1. En el monitor, abre los [ajustes de Notificaciones](expanseos://settings/notifications). En **Apps del iPhone**, haz clic en **Cómo configurarlo**. **Ver vídeo** muestra los pasos.
2. Haz clic en **Obtener atajo**. En el iPhone, toca **Añadir atajo**.
3. En Atajos, vuelve a **Biblioteca** y toca **Automatización**.
4. Activa el interruptor de la automatización nueva.

Si Atajos pide permiso para que el atajo acceda a Mensajes, toca **Permitir siempre**.

## Configurar otra app

Crea una automatización para cada app.

1. En Atajos en el iPhone, abre **Automatización** y toca el botón de añadir.
2. Elige **Notificación** y luego una app.
3. Activa **Ejecutar inmediatamente** y toca **Siguiente**.
4. Elige **Nueva automatización en blanco**.
5. Añade la acción **Mostrar en el monitor**.
6. Asigna a **App**, **Título**, **Cuerpo**, **Remitente** y **Destinatarios** los valores correspondientes de la notificación.
7. Toca **Listo**.

La app aparece en **Apps del iPhone** después de su primera notificación. Haz clic en ella allí para cambiar el aspecto de sus notificaciones o desactivarlas.

## Leer y abrir una notificación

Haz clic en una notificación para desplegarla y leer todo su texto. **Copiar** copia el texto. **Abrir en** seguido del nombre de la app abre la app.

- Si has instalado el mismo servicio como app web en ExpanseOS, se abre esa en el monitor. Si no, la app se abre en el iPhone y el monitor muestra la pantalla del iPhone hasta que vuelves a ExpanseOS.
- Con el atajo de Mensajes ya preparado, un mensaje se abre en su propia conversación. Si ExpanseOS tiene que buscar quién lo envía, el iPhone te pide una vez acceso a tus contactos.
- Mientras el mismo servicio está abierto en ExpanseOS y tiene permiso para enviar notificaciones, solo ves su propia notificación, no una segunda copia del iPhone.

En las apps que no son Mensajes, iOS solo entrega los primeros 256 caracteres. Abre la app para leer el resto.

## Usar un código de inicio de sesión

Una notificación con un código tiene un botón **Rellenar** cuando hay un campo de código seleccionado en una página web. Si no, tiene **Copiar código**. La notificación se quita a los 3 minutos.

## Si no aparece nada en el monitor

- Comprueba que la automatización esté activada en Atajos y configurada como **Ejecutar inmediatamente**.
- Comprueba que los campos de **Mostrar en el monitor** estén rellenados.
- En los [ajustes de Notificaciones](expanseos://settings/notifications), comprueba que **Silencio** esté desactivado y que la app no esté desactivada.
- Mantén el escritorio en el monitor. Las notificaciones que llegan cuando no está allí no se muestran después.

ExpanseOS no guarda las notificaciones del iPhone. Desaparecen cuando se cierra.
