# GNU監査チェックシートの静的検査

Python 3.9以上の標準ライブラリを使います。audit_repo.py と audit.json を同じディレクトリに置きます。以下はツールのディレクトリで実行する例です。パスは実際の対象に置き換えてください。

```sh
python3 audit_repo.py "/path/to/repository"
python3 audit_repo.py "/path/to/repository" --format csv > findings.csv
python3 audit_repo.py "/path/to/repository" --format json > findings.json
python3 audit_repo.py "/path/to/unpacked-release" --distribution
python3 audit_repo.py --list
```

対象はローカルのトップディレクトリです。Gitの履歴は不要です。未追跡ファイル、生成物、外部から取り込んだコードも含め、.git、.hg、.svnを除いた配下を再帰的に調べます。シンボリックリンクの先は検査しません。対象のプログラムやビルド処理は実行しません。出力先は対象ツリー外を推奨します。

## 結果の読み方

- FAIL は機械的に検出した形式上の不適合です。通常は GNU-054、103、111 が対象です。展開済みの配布物に --distribution を付けると GNU-097、134、135 も対象です。
- REVIEW は目視確認用の候補です。検査できるのは項目の一部です。たとえば NEWS の有無を確認しても、記載内容の正しさまでは判定しません。GNU固有の要件や推奨事項を適用するかは監査時に判断してください。
- 終了コードは 0 が FAIL なし、1 が FAIL あり、2 が入力エラーまたは検査エラーです。2 の場合は一部未検査です。0 でも REVIEW や対象ファイルのない項目があります。指摘なしは全項目の適合を保証しません。
- path と line は対象の相対パスと1始まりの行番号です。ファイル全体や欠落は行番号なし、ツリー全体は「.」で示します。section、pdf_page、line_start、line_end は原典の節とページ、ページ内の開始・終了行です。原文は audit.json の同一IDで確認できます。
- CSVはUTF-8 BOM付きです。表計算で式になり得る文字列の先頭にはアポストロフィを追加します。正確なパスはJSONを参照してください。テキストとCSVでは集計とエラーを標準エラー出力に送り、JSONでは summary と errors に格納します。summary.files は認識した通常ファイル数、inspected は内容を読んだファイル数です。

## 対応範囲

全138項目から静的に検査できる部分を持つ29項目を選びました。通常23項目、配布物向け追加6項目です。検査条件は automated_checks.csv または automated_checks.json の test_ja にあります。項目の根拠は audit.json とその出典PDFのみです。ファイルの選定やパターン照合は実装上の判断です。

- C は .c と .h が対象です。GNU-054 は改行を除くUnicodeコードポイント数で数え、タブは1文字です。関数やコメントの検査は簡易解析で、複雑な宣言、マクロや条件付きコンパイルで見落としや誤検出があり得ます。GNU-061 は入れ子のみを扱い、短い条件の行数を独自に規定していません。
- Makefile、makefile、GNUmakefile を個別に読みます。GNU-103 はファイル内で最後に認識した SHELL の値が /bin/sh か、GNU-111 は直接の代入があるかを確認します。変数展開、include、条件分岐、生成前のテンプレートは評価しません。条件によって有効な値が異なる場合は実際に使う構成と照合してください。
- Texinfo は .texi、.texinfo、.txi をまとめて検索します。複数マニュアル間の区別や意味の検証は行いません。テキストはUTF-8を想定し、読めない場合はエラーに記録します。
- dist は展開済みの配布物だけに適用します。権限は配下の通常ファイルとディレクトリのモードを検査します。展開時に権限が変わる可能性があります。配布物の生成やアーカイブの展開は行いません。
- 実行時の挙動、貢献者の手続き、文書の妥当性など静的検査の対象外の部分は元の監査シートで確認します。

## 検証と一覧の再生成

```sh
python3 -B -m unittest -v test_audit_repo
python3 audit_repo.py --list --format csv > automated_checks.csv
python3 audit_repo.py --list --format json > automated_checks.json
```
