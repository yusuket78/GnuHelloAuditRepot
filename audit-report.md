# GNU Hello 監査報告書

## 総合評価

**適合性の確定を保留します。** 同梱チェックシートの全138項目を評価し、確認できた範囲で7項目が不適合でした。60項目は生成物、実行結果、保守記録などの追加証拠が必要です。別紙の判断保留項目ごとに、判定に必要な確認を記載しました。

| 評価 | 件数 |
|---|---:|
| 適合 | 44 |
| 不適合 | 7 |
| 対象外 | 27 |
| 判断保留 | 60 |
| **計** | **138** |

対象は `hello` のコミット `d598de6f9a89f78eafac959adc0376e20c87d6a7` です。基準は、同梱の GNU Coding Standards 2026年4月27日版の第2〜8章から抽出された [audit.json](tools/audit.json) です。判定には追跡ソース、文書、ローカルのGit履歴、静的検査の結果を用いました。推奨事項についても、チェックシートの設問に照らして不適合を記録しています。

## 結果のまとめ

| 監査ID | 確認した不適合 |
|---|---|
| GNU-033 | 英語のヘルプ参照案内がピリオドで終わる。 [system.h](hello/src/system.h#L63) |
| GNU-059、GNU-060、GNU-061 | 関数の動作や引数、静的変数の役割、入れ子になった条件分岐の終端に説明コメントが不足している。 [hello.c](hello/src/hello.c#L70)・[system.h](hello/src/system.h#L39) |
| GNU-074 | 同じ翻訳変更履歴の中で、同一人物名にUTF-8と非UTF-8のバイト列が混在している。 [文字コードの検査記録](audit-evidence/local-checks.txt) |
| GNU-085 | マニュアルの表題ページの著者欄に、個人の執筆者名がない。 [hello.texi](hello/doc/hello.texi#L38) |
| GNU-089 | 保存された旧変更履歴の冒頭に、変更一式の一行要約を欠く項目がある。 [ChangeLog.O](hello/ChangeLog.O#L1) |

適合を確認した主な項目は、`getopt_long` の採用、`--help` と `--version` の実装、Texinfoマニュアルのコマンド・オプションの網羅、GNU FDLの記載、索引、版ごとのNEWSです。CLIの出力全体に関わる項目には、別途判断保留があります。

静的検査は47ファイルを認識し、C・ヘッダー2ファイルとTexinfo 2ファイルを読み取りました。終了コードは0で、`FAIL` 0件、`REVIEW` 4箇所、検査エラー0件でした。4箇所を目視確認した結果はGNU-059、060、061の3項目に反映しています。生成済みMakefileは走査対象にありませんでした。 [静的検査のJSON](audit-evidence/static.json)

## 判断保留の主な理由

- **ビルド・実行・配布物** — 別作業領域で `bootstrap` を実行しましたが、AutoconfとAutomakeが見つからず終了コード1で停止しました。Gnulibサブモジュールも未初期化で、依存取得先の名前解決に失敗しました。ビルド、`make check`、配布物の生成・展開、`--distribution` は未実施です。生成済みMakefile、出力の実測、配布物の権限・内容に関する判定には、同一コミットでのビルド結果または配布物が必要です。 [環境記録](audit-evidence/environment.txt)・[bootstrapログ](audit-evidence/bootstrap.txt)
- **貢献の受け入れ手続き・履歴** — READMEとAUTHORSから著作権譲渡の方針は確認できました。GNU-001〜003の判定には、外部ソース参照の記録や、実質的な貢献ごとのFSF連絡日・書類受領日・取り込み日が必要です。変更履歴の網羅性を判断するには、浅いクローンより広い履歴が必要です。 [README](hello/README#L19)・[AUTHORS](hello/AUTHORS#L9)
- **外部の文書・サービス** — FSFによる印刷版発行の有無、案内先の文書ライセンス、案内先での操作に必要なソフトウェアの条件は保留しました。該当URLや確認事項は別紙のGNU-086、136〜138に記載しています。

[監査計画](audit-plan.md) · [別紙 Markdown](audit-items.md) · [別紙 JSON](audit-items.json) · [Codex使用量](audit-codex-resources.md)
