---
title: Dropboxのファイルが表示されない、開けない
summary: Dropbox Appを開いてファイルを更新するか、キャッシュを消去します。
tags: [Dropbox, ドロップボックス, クラウド, ファイル, 見つからない, 消えた, ダウンロード, キャッシュ, 同期]
---

Dropboxのファイルを開くと、次のメッセージが表示され、ファイルが一覧から消えることがあります。

> “photo.png”は、クラウドサービスで見つからないため、ダウンロードできませんでした。そのサービスのAppを開くと、このフォルダが更新される場合があります。

**この操作でDropboxからファイルが削除されることはありません。** ExpanseOSは、iPhoneのDropbox Appを通じてファイルを取得します。このメッセージは、そのAppに保存されたファイル一覧が古い場合に表示されることがあります。

## 直し方

1. iPhoneでDropbox Appを開き、ファイルがあることを確認します。ない場合は、dropbox.comの削除したファイルを確認してください。
2. ExpanseOSに戻って、もう一度ファイルを開きます。

それでも直らない場合は、Dropbox Appのキャッシュを消去します。

1. iPhoneでDropboxのファイルを変更した場合は、アップロードが終わるまで待ちます。
2. Dropbox Appで、**Personal**をタップして、設定の歯車をタップします。
3. **Native Files Integration**、**Clear Cache**の順にタップします。
4. ExpanseOSで[ファイル](expanseos://app/com.pocketdesktop.files)を開き、サイドバーの**Dropbox**を選択して、もう一度ファイルを開きます。

これらの名前は、Dropbox側で変更される場合があります。

## それでも直らない場合

- Dropbox Appからサインアウトして、もう一度サインインします。
- “ファイル”で**ファイル › 場所を追加…**を選択して、Dropboxのフォルダをもう一度選びます。
- iPhoneのAppleの“ファイル”Appで同じファイルを開きます。そこでも失敗する場合は、Dropbox側の問題です。そこで開ける場合は、表示されるメッセージを添えて[お問い合わせ](expanseos://guide/contact-support)ください。

::: more
関連: [クラウドストレージ](expanseos://guide/cloud-storage)
:::
