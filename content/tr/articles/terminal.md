---
title: Terminal ile bilgisayara bağlanın
summary: Kendi Mac’inizde, PC’nizde veya Linux bilgisayarınızda oturum açıp komut yazın.
tags: [terminal, SSH, komut satırı, uzaktan oturum, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, sunucu, anahtar]
app: com.pocketdesktop.terminal
---

Terminal, size ait bir bilgisayara SSH üzerinden bağlanır. SSH, başka bir yerden oturum açıp komut yazmanın standart yoludur. Komutlar iPhone’unuzda değil, o bilgisayarda çalışır.

## Bilgisayarı hazırlama

Mac için:

1. Mac’te **Sistem Ayarları › Genel › Paylaşma** bölümünü açın.
2. **Uzaktan Oturum Açma** ayarını açın.
3. Gösterdiği kullanıcı adını ve adresi not edin.

Linux veya Windows için [Terminal](expanseos://app/com.pocketdesktop.terminal)’i açıp **Bağlantılar** menüsünden kurulum rehberini seçin.

## Bağlanma

1. Terminal’de **Bilgisayar Ekle…** düğmesine tıklayın (**⌘N**, Win+N).
2. Adresi ve o bilgisayardaki kullanıcı adınızı girin.
3. Bağlanın ve o bilgisayarın parolasıyla oturum açın.

Bilgisayar uyanık olmalı ve iPhone’unuzla aynı ağda bulunmalıdır. Başka bir yerden bağlanmanın adımları için **Bağlantılar › Her Yerden Bağlanın** öğesini seçin.

## Parolasız oturum açma

Bunun yerine bir anahtar kullanın. Terminal’in ayarlarını açın, **Anahtarlar**’ı seçip bir anahtar oluşturun, ardından **Bir Bilgisayara Ekle…** öğesini seçin. Anahtarın özel kısmı iPhone’unuzda kalır.

## Programları çalışır durumda tutma

iPhone’unuz kilitlendiğinde bağlantıları kapatır. Programlarınızın bilgisayarda çalışmaya devam etmesi için **Oturumları bilgisayarda sakla** ayarını açın. Bunun için orada tmux adlı ücretsiz bir program gerekir. Yoksa, bağlıyken o bilgisayarın **⋯** menüsünden **tmux’u Yükle…** öğesini seçin.

## Terminal’i iPhone’da kullanma

Monitör bağlı değilken bir oturumu iPhone ekranında açmak için iPhone’unuzda ExpanseOS’u açın. Bilgisayarlarınızı önce monitörde ekleyin.

::: more
Bunun yerine bir bilgisayarın tüm masaüstünü görüp denetlemek için [Başka bir bilgisayarı denetleyin](expanseos://guide/remote-desktop) konusuna bakın.
:::
