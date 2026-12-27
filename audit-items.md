# GNU Hello 項目別監査結果

対象コミット `d598de6f9a89f78eafac959adc0376e20c87d6a7`。パスは監査ディレクトリからの相対パスです。原典の行番号はPDFのページ内行番号です。

各項目の原典は [GNU Coding Standards](tools/input/GNU_Coding_Standards.pdf)、機械検査の出力は [static.json](audit-evidence/static.json) を参照してください。

## 原典 第2章

### GNU-001 GNUの開発でUnixを含むプロプライエタリなソースコードの参照を避けているか。

- **評価**　判断保留
- **評価理由**　READMEに実装の由来は記載されるが、開発者が参照したソースの記録は得られなかった。
- **エビデンス**　[hello/README:69-72](hello/README)
- **原典**　§2.1、PDF 6ページ、3〜4行
- **判定に必要な確認**　保守者に、外部ソースの利用・参照記録または確認結果を求める。

### GNU-002 FSFが著作権を持つプログラムでは、実質的な貢献をした全員について、取り込み前にFSFへの連絡と署名書類の取得を済ませているか。

- **評価**　判断保留
- **評価理由**　著作権譲渡の方針と法的書類の対象者例はある。全員の署名と取り込み前の完了日は確認できない。
- **エビデンス**　[hello/README:19-24,43-53](hello/README)、[hello/AUTHORS:9-20](hello/AUTHORS)
- **原典**　§2.2、PDF 6ページ、24〜31行
- **判定に必要な確認**　対象貢献者、FSFへの連絡日、書類受領日、取り込み日を突き合わせる。

### GNU-003 FSFが著作権を持つプログラムでは、公開前後を問わずコメントや文書への実質的な貢献にも署名書類を確認しているか。

- **評価**　判断保留
- **評価理由**　文書・コメントの実質的な変更に対する署名確認の実績は、一般方針と文書の履歴から確定できない。
- **エビデンス**　[hello/README:43-53,62-67](hello/README)、[hello/doc/hello.texi:299-303](hello/doc/hello.texi)
- **原典**　§2.2、PDF 6ページ、24〜36行
- **判定に必要な確認**　文書・コメントの対象変更と承認記録を確認する。

### GNU-004 GNUパッケージと文書で商標の帰属表示を省いているか。

- **評価**　適合
- **評価理由**　自前のプログラム、README、Texinfo、manページ用追加文の確認範囲に、商標の権利者への帰属表示を認めなかった。
- **エビデンス**　[hello/src/hello.c](hello/src/hello.c)、[hello/README](hello/README)、[hello/doc/hello.texi](hello/doc/hello.texi)、[hello/man/hello.x](hello/man/hello.x)
- **原典**　§2.3、PDF 7ページ、8〜13行

### GNU-005 GNUソフトウェアでMicrosoft Windowsを「win」と略していないか。

- **評価**　適合
- **評価理由**　自前のソース・利用者文書の検索範囲に、Windowsを win と呼ぶ記述を認めなかった。
- **エビデンス**　[hello/src](hello/src)、[hello/README](hello/README)、[hello/doc/hello.texi](hello/doc/hello.texi)
- **原典**　§2.3、PDF 7ページ、21〜25行

### GNU-006 自由ソフトウェアの開発関係者を「steward」と呼ぶことを避けているか。

- **評価**　適合
- **評価理由**　自前の開発・利用者文書では開発関係者を maintainer や developer と呼び、steward の使用を認めなかった。
- **エビデンス**　[hello/README:19-24,43-57](hello/README)、[hello/doc/hello.texi:41](hello/doc/hello.texi)
- **原典**　§2.4、PDF 7ページ、27〜29行

## 原典 第3章

### GNU-007 高速動作を目的にC++を使う場合、テンプレートの多用を避けているか。

- **評価**　対象外
- **評価理由**　ビルド対象はCの挨拶プログラムで、C++テンプレートの適用場面がない。
- **エビデンス**　[hello/Makefile.am:39-40](hello/Makefile.am)、[hello/configure.ac:29-31](hello/configure.ac)
- **原典**　§3.1、PDF 7ページ、34〜36行

### GNU-008 GNUのユーティリティとライブラリは原則としてBerkeley Unixの対応機能と上位互換性を保っているか。

- **評価**　対象外
- **評価理由**　独立の挨拶サンプルで、互換対象となるBerkeley Unixの対応機能を提供していない。
- **エビデンス**　[hello/README:1-3](hello/README)、[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§3.2、PDF 8ページ、16〜20行

### GNU-009 Standard CやPOSIXが動作を規定する場合、GNUのユーティリティとライブラリは原則として上位互換性を保っているか。

- **評価**　対象外
- **評価理由**　監査対象は独自の挨拶コマンドで、そのCLIはStandard CやPOSIXが定めるユーティリティの実装に当たらない。
- **エビデンス**　[hello/README:1-3](hello/README)、[hello/doc/hello.texi:210-266](hello/doc/hello.texi)
- **原典**　§3.2、PDF 8ページ、16〜20行

### GNU-010 拡張機能が既存のスクリプトを壊さないよう設計しているか。

- **評価**　判断保留
- **評価理由**　現在の主要オプションと優先順位は文書・テストにある。拡張が既存スクリプトへ与えた影響は確認できない。
- **エビデンス**　[hello/doc/hello.texi:227-266](hello/doc/hello.texi)、[hello/tests/last-1](hello/tests/last-1)、[hello/NEWS:44-51](hello/NEWS)
- **原典**　§3.2、PDF 8ページ、21〜25行
- **判定に必要な確認**　CLIの互換性方針、対象リリースの差分、既存利用例を確認する。

### GNU-011 GNUコンパイル環境の初期構築に必要な構成要素をGCCなしでビルドできるか。

- **評価**　対象外
- **評価理由**　GNUコンパイル環境を初期構築するための構成要素に当たらない。
- **エビデンス**　[hello/README:1-3](hello/README)、[hello/configure.ac:29-31](hello/configure.ac)
- **原典**　§3.3、PDF 9ページ、10〜13行

### GNU-012 GCC以外にも対応する場合、新しいC機能やGNU拡張を避けるか、対応するコンパイラでのみ使っているか。

- **評価**　判断保留
- **評価理由**　新しいC機能の使用が見える。対応コンパイラにおけるAutoconf・Gnulibの互換設定と実際のビルドは確認できなかった。
- **エビデンス**　[hello/src/hello.c:48,83](hello/src/hello.c)、[hello/configure.ac:29-37](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§3.4、PDF 9ページ、18〜23行
- **判定に必要な確認**　対応コンパイラの一覧と、実際のビルド結果を確認する。

### GNU-013 ビルド時に決まる設定では、両分岐をコンパイラが検査できるよう、可能なら通常のifを優先しているか。

- **評価**　適合
- **評価理由**　自前のCコードにあるNLS分岐は宣言・マクロの置換であり、通常のifに置換できる文の分岐を認めなかった。
- **エビデンス**　[hello/src/system.h:37-48](hello/src/system.h)、[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§3.5、PDF 10ページ、3〜5行

## 原典 第4章

### GNU-014 外部規格との不一致だけを理由に機能を削除したり提案を退けたりしていないか。

- **評価**　判断保留
- **評価理由**　過去の機能削除はNEWSにあるが、提案却下を含め規格との不一致だけが理由だったかは判定できない。
- **エビデンス**　[hello/NEWS:44-51,108-116](hello/NEWS)
- **原典**　§4.1、PDF 11ページ、17〜18行
- **判定に必要な確認**　該当する変更の議論と却下理由を保守者に確認する。

### GNU-015 データの長さや個数に恣意的な上限を設けていないか。

- **評価**　適合
- **評価理由**　挨拶文字列はoptargを参照し、固定長バッファにコピーせず、変換検査に文字列長を使用する。
- **エビデンス**　[hello/src/hello.c:91-93,135-144](hello/src/hello.c)、[hello/tests/greeting-2](hello/tests/greeting-2)
- **原典**　§4.2、PDF 11ページ、20〜22行

### GNU-016 ファイル読み込み時にNULなどの非表示文字を保持しているか。

- **評価**　対象外
- **評価理由**　入力はコマンドライン引数で、対象プログラムに入力ファイルの読取機能がない。
- **エビデンス**　[hello/src/hello.c:70-112,114-147](hello/src/hello.c)
- **原典**　§4.2、PDF 11ページ、23〜24行

### GNU-017 マルチバイト文字エンコーディングを正しく扱えるか。

- **評価**　判断保留
- **評価理由**　ロケールを設定しマルチバイト文字列を検証する実装はある。複数ロケールでの変換・出力は実行確認できなかった。
- **エビデンス**　[hello/src/hello.c:119-144](hello/src/hello.c)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§4.2、PDF 11ページ、24〜25行
- **判定に必要な確認**　UTF-8ロケールでの非ASCII入力と、不正なシーケンスの終了・診断を確認する。

### GNU-018 意図的に無視する場合を除き、システムコールのエラーを確認しているか。

- **評価**　判断保留
- **評価理由**　変換失敗は明示的に検査し、標準出力はclose_stdoutで処理する意図がある。固定Gnulib版の実装とsetlocale失敗を許容する根拠は未確認。
- **エビデンス**　[hello/src/hello.c:119-144](hello/src/hello.c)、[hello/tests/atexit-1](hello/tests/atexit-1)、[audit-evidence/environment.txt](audit-evidence/environment.txt)
- **原典**　§4.2、PDF 11ページ、26〜26行
- **判定に必要な確認**　固定Gnulibのエラー経路とロケール初期化失敗時の方針を確認する。

### GNU-019 システムコールの失敗時にシステムのエラー文を併記しているか。

- **評価**　判断保留
- **評価理由**　変換エラーはerrnoを診断関数に渡す。標準出力失敗の最終メッセージは固定Gnulibに依存する。
- **エビデンス**　[hello/src/hello.c:129-141](hello/src/hello.c)、[hello/tests/atexit-1](hello/tests/atexit-1)
- **原典**　§4.2、PDF 11ページ、27〜29行
- **判定に必要な確認**　Gnulibの診断を確認し、書き込み失敗時の出力を採取する。

### GNU-020 システムコールの失敗時にユーティリティ名と該当するファイル名を表示するか。

- **評価**　判断保留
- **評価理由**　変換診断はプログラム名を初期化したうえで共通関数に委ねる。ファイル名が判明している失敗を含む実際の出力は未確認。
- **エビデンス**　[hello/src/hello.c:107-109,117,129-144](hello/src/hello.c)
- **原典**　§4.2、PDF 11ページ、27〜29行
- **判定に必要な確認**　標準出力失敗時に得られる識別情報と診断を確認する。

### GNU-021 領域を縮小する場合も含め、mallocとreallocの戻り値がNULLか確認しているか。

- **評価**　対象外
- **評価理由**　自前の実行プログラムにmalloc・reallocの直接呼び出しがない。
- **エビデンス**　[hello/src/hello.c](hello/src/hello.c)、[hello/src/system.h](hello/src/system.h)
- **原典**　§4.2、PDF 11ページ、30〜32行

### GNU-022 必要な値をすべてfreeの呼び出し前に取得しているか。

- **評価**　対象外
- **評価理由**　自前の実行プログラムにfreeの直接呼び出しがない。
- **エビデンス**　[hello/src/hello.c](hello/src/hello.c)、[hello/src/system.h](hello/src/system.h)
- **原典**　§4.2、PDF 11ページ、33〜34行

### GNU-023 非対話型プログラムではmallocの失敗を致命的エラーとしているか。

- **評価**　対象外
- **評価理由**　自前の非対話型プログラムにmallocの直接呼び出しがない。
- **エビデンス**　[hello/src/hello.c](hello/src/hello.c)、[hello/src/system.h](hello/src/system.h)
- **原典**　§4.2、PDF 11ページ、35〜38行

### GNU-024 対話時にmallocが失敗したら現在のコマンドを中止し、コマンド入力ループに戻るか。

- **評価**　対象外
- **評価理由**　対話コマンドを読み取るループがなく、挨拶を一度出力して終了する。
- **エビデンス**　[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§4.2、PDF 11ページ、35〜38行

### GNU-025 引数の構文上困難な場合を除きgetopt_longを使っているか。

- **評価**　適合
- **評価理由**　短いオプションと長いオプションをgetopt_longで解析している。
- **エビデンス**　[hello/src/hello.c:74-84](hello/src/hello.c)
- **原典**　§4.2、PDF 11ページ、39〜40行

### GNU-026 エラー件数をそのまま終了ステータスにしていないか。

- **評価**　適合
- **評価理由**　引数エラーと正常時にEXIT_FAILURE・EXIT_SUCCESSを使い、エラー件数を返さない。
- **エビデンス**　[hello/src/hello.c:67,87-110,140-146](hello/src/hello.c)
- **原典**　§4.2、PDF 12ページ、18〜21行

### GNU-027 TMPDIRが設定されている場合、/tmpに代えて指定の場所に一時ファイルを作成するか。

- **評価**　対象外
- **評価理由**　実行プログラムに一時ファイルの作成処理がない。
- **エビデンス**　[hello/src/hello.c:45-147](hello/src/hello.c)
- **原典**　§4.2、PDF 12ページ、22〜23行

### GNU-028 誰でも書き込めるディレクトリでは、Cコードでモード0600での排他的作成やGnulibのmkstempsなどを使って一時ファイルの作成を保護しているか。

- **評価**　対象外
- **評価理由**　実行プログラムに共有ディレクトリでの一時ファイル作成処理がない。
- **エビデンス**　[hello/src/hello.c:45-147](hello/src/hello.c)
- **原典**　§4.2、PDF 12ページ、24〜28行

### GNU-029 malloc自体の制約を除き、ライブラリ関数を再入可能に設計しているか。

- **評価**　対象外
- **評価理由**　公開ライブラリを提供していない。リンクするライブラリはパッケージ内部用。
- **エビデンス**　[hello/Makefile.am:39-49,81](hello/Makefile.am)
- **原典**　§4.3、PDF 12ページ、33〜34行

### GNU-030 ライブラリの外部名に3文字以上のライブラリ固有の接頭辞を使っているか。

- **評価**　対象外
- **評価理由**　配布APIを持つインストール対象のライブラリがない。
- **エビデンス**　[hello/Makefile.am:39-49,81](hello/Makefile.am)
- **原典**　§4.3、PDF 12ページ、35〜38行

### GNU-031 コンパイラの診断でソースファイルと1始まりの行番号を所定の形式で示しているか。

- **評価**　対象外
- **評価理由**　Helloはコンパイラではなく、ソース行を診断する機能がない。
- **エビデンス**　[hello/README:1-3](hello/README)、[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§4.4、PDF 13ページ、7〜12行

### GNU-032 その他の非対話型プログラムの診断ではプログラム名を所定の形式で示し、判明している位置情報を添えているか。

- **評価**　適合
- **評価理由**　引数エラーでは名称を初期化したうえで共通のerror診断を使用し、余剰オペランドを引用して識別する。試験仕様にも名称と位置情報のない診断例がある。
- **エビデンス**　[hello/src/hello.c:104-117,140-141](hello/src/hello.c)、[hello/tests/operand-1](hello/tests/operand-1)
- **原典**　§4.4、PDF 13ページ、26〜32行

### GNU-033 英語の対話型エラーや使用法の表示は大文字で始め、末尾のピリオドを省いているか。

- **評価**　不適合
- **評価理由**　英語の使用法に付随する案内の先頭は大文字だが、末尾にピリオドが付く。
- **エビデンス**　[hello/src/system.h:60-65](hello/src/system.h)、[hello/tests/operand-1](hello/tests/operand-1)
- **原典**　§4.4、PDF 13ページ、41〜42行

### GNU-034 通常、別名のリンクから起動してもユーティリティの動作は同じか。

- **評価**　適合
- **評価理由**　起動名を表示に使用するが、挨拶の選択は引数で行い、名前による機能分岐がない。
- **エビデンス**　[hello/src/hello.c:83-110,114-146](hello/src/hello.c)
- **原典**　§4.5、PDF 14ページ、3〜9行

### GNU-035 端末へのバイナリ出力を防止する場合、-fで明示的に解除できるか。

- **評価**　対象外
- **評価理由**　標準出力は挨拶のテキストで、バイナリ出力の端末保護機能は扱わない。
- **エビデンス**　[hello/src/hello.c:135-146](hello/src/hello.c)
- **原典**　§4.5、PDF 14ページ、19〜23行

### GNU-036 バイナリの標準出力が端末に向かう場合、通常はデータの出力を止めてエラーを表示するか。

- **評価**　対象外
- **評価理由**　標準出力に出す仕様はテキストの挨拶であり、バイナリ出力モードがない。
- **エビデンス**　[hello/src/hello.c:135-146](hello/src/hello.c)
- **原典**　§4.5、PDF 14ページ、19〜23行

### GNU-037 実行ファイルを探す際、argv[0]にスラッシュがなければPATHを検索するか。

- **評価**　対象外
- **評価理由**　実行ファイルの所在を求める処理がない。argv[0]は名称初期化に使用する。
- **エビデンス**　[hello/src/hello.c:114-135](hello/src/hello.c)
- **原典**　§4.6、PDF 14ページ、40〜42行

### GNU-038 シンボリックリンクのある場所に関連ファイルがなければリンク先のディレクトリも調べるか。

- **評価**　対象外
- **評価理由**　実行ファイルの隣にある関連ファイルを探索する処理がない。翻訳は設定されたLOCALEDIRを使う。
- **エビデンス**　[hello/src/hello.c:114-124](hello/src/hello.c)
- **原典**　§4.6、PDF 15ページ、9〜11行

### GNU-039 GUIの機能をコマンドラインからも操作できるか。

- **評価**　対象外
- **評価理由**　GUIを提供しない。
- **エビデンス**　[hello/README:1-3](hello/README)、[hello/doc/hello.texi:210-227](hello/doc/hello.texi)
- **原典**　§4.7、PDF 15ページ、34〜36行

### GNU-040 GUIはスクリーンリーダーなどの支援技術と連携できるか。

- **評価**　対象外
- **評価理由**　GUIによる操作面を提供しない。
- **エビデンス**　[hello/README:1-3](hello/README)、[hello/doc/hello.texi:210-227](hello/doc/hello.texi)
- **原典**　§4.7、PDF 16ページ、2〜4行

### GNU-041 1文字オプションに、プログラム間で意味が一貫した同等の長いオプションがあるか。

- **評価**　適合
- **評価理由**　-gと-tはそれぞれ--greetingと--traditionalに対応する。-tの意味は同梱原典の長いオプション表のHelloの記載と一致する。
- **エビデンス**　[hello/src/hello.c:60-61,75-98](hello/src/hello.c)、[tools/source.txt:1254-1255](tools/source.txt)
- **原典**　§4.8、PDF 16ページ、10〜17行

### GNU-042 --helpと--versionの両方に対応しているか。

- **評価**　適合
- **評価理由**　--helpと--versionの両方を長いオプション表に登録し、それぞれ専用の分岐を持つ。
- **エビデンス**　[hello/src/hello.c:74-95](hello/src/hello.c)
- **原典**　§4.8、PDF 16ページ、23〜26行

### GNU-043 --versionは名称、版、由来、法的情報を標準出力に表示し、他の引数や通常処理を実行せず正常終了するか。

- **評価**　判断保留
- **評価理由**　固定名、パッケージ名と版を渡し、標準出力へ委ねて直ちに正常終了する。由来・法的情報の完全な出力は未確認。
- **エビデンス**　[hello/src/hello.c:36-43,86-90](hello/src/hello.c)、[hello/bootstrap.conf:42](hello/bootstrap.conf)
- **原典**　§4.8.1、PDF 16ページ、28〜31行
- **判定に必要な確認**　固定Gnulibでビルドし、--versionの全出力と引数併用時の終了状態を採取する。

### GNU-044 バージョン表示のプログラム名はargv[0]に依存しない固定名か。

- **評価**　適合
- **評価理由**　version_etcのプログラム名引数は固定マクロhelloで、argv[0]に依存しない。
- **エビデンス**　[hello/src/hello.c:36-37,87-90,114-117](hello/src/hello.c)
- **原典**　§4.8.1、PDF 16ページ、36〜38行

### GNU-045 版情報の後に著作権表示を1件ずつ別行で記し、続いてライセンスを示すか。

- **評価**　判断保留
- **評価理由**　版表示はGnulibに委ねる。著作権表示の行順、ライセンス、無保証文を出力で検証できなかった。
- **エビデンス**　[hello/src/hello.c:87-90](hello/src/hello.c)、[hello/bootstrap.conf:42](hello/bootstrap.conf)
- **原典**　§4.8.1、PDF 17ページ、9〜14行
- **判定に必要な確認**　--versionの出力を原典指定の順序と照合する。

### GNU-046 翻訳でも「Copyright」を英語のまま保持しているか。

- **評価**　判断保留
- **評価理由**　版の著作権ラベルはGnulib側で生成され、対象翻訳と生成出力は未確認。
- **エビデンス**　[hello/src/hello.c:87-90](hello/src/hello.c)、[hello/bootstrap.conf:42](hello/bootstrap.conf)
- **原典**　§4.8.1、PDF 17ページ、31〜35行
- **判定に必要な確認**　翻訳を有効にし、複数ロケールでCopyrightが保持されることを確認する。

### GNU-047 --helpは簡潔な使用法を標準出力に表示し、他の引数や通常処理を実行せず正常終了するか。

- **評価**　適合
- **評価理由**　--helpは標準出力を渡して使用法を表示し、表示関数から正常終了する。挨拶を処理する箇所まで進まない。
- **エビデンス**　[hello/src/hello.c:45-68,94-95,135-146](hello/src/hello.c)
- **原典**　§4.8.2、PDF 18ページ、27〜29行

### GNU-048 ヘルプの末尾付近にバグ報告先があるか。

- **評価**　適合
- **評価理由**　ヘルプ末尾で報告先の表示を呼び出し、設定にバグ報告先とホームページを指定する。評価は設問の報告先を対象とする。
- **エビデンス**　[hello/src/hello.c:63-67](hello/src/hello.c)、[hello/configure.ac:13-16](hello/configure.ac)
- **原典**　§4.8.2、PDF 18ページ、30〜36行

### GNU-049 ホストはプラグイン開発者による適切なライセンスの表明をプログラムで確認するか。

- **評価**　対象外
- **評価理由**　プラグインを読み込むホスト機能がない。
- **エビデンス**　[hello/Makefile.am:39-49](hello/Makefile.am)、[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§4.9、PDF 19ページ、10〜14行

### GNU-050 表にない新しい長いオプション名をbug-standards@gnu.orgに報告しているか。

- **評価**　判断保留
- **評価理由**　現行の--greetingは同梱原典のオプション表に見当たらない。追加時の報告履歴は確認できない。
- **エビデンス**　[hello/src/hello.c:75-80](hello/src/hello.c)、[tools/source.txt](tools/source.txt)
- **原典**　§4.10、PDF 19ページ、24〜27行
- **判定に必要な確認**　保守者の報告記録、または報告済みとする根拠を確認する。

### GNU-051 GNUパッケージに新しいOIDの割り当てが必要な場合、maintainers@gnu.orgに依頼したか。

- **評価**　対象外
- **評価理由**　OIDの登録・使用を必要とする機能がない。
- **エビデンス**　[hello/src/hello.c:114-147](hello/src/hello.c)、[hello/doc/hello.texi:210-266](hello/doc/hello.texi)
- **原典**　§4.11、PDF 35ページ、10〜10行

### GNU-052 巨大なファイルを扱うツールで人為的なサイズ制限を避けているか。

- **評価**　対象外
- **評価理由**　巨大ファイルを読み書きするツールではない。
- **エビデンス**　[hello/src/hello.c:135-146](hello/src/hello.c)
- **原典**　§4.12、PDF 36ページ、17〜21行

### GNU-053 本文にある設定更新と利用者の明示的な指定を除き、/usrと/etcが読み取り専用でも動作するか。

- **評価**　適合
- **評価理由**　通常処理は翻訳の参照と挨拶の標準出力であり、/usrや/etcへの書き込みを行う経路がない。
- **エビデンス**　[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§4.13、PDF 36ページ、28〜34行

## 原典 第5章

### GNU-054 ソースコードの各行は79文字以内か。

- **評価**　適合
- **評価理由**　自前のCおよびヘッダー2ファイルに79文字を超える行の検出がなかった。
- **エビデンス**　[audit-evidence/static.json](audit-evidence/static.json)、[hello/src/hello.c](hello/src/hello.c)、[hello/src/system.h](hello/src/system.h)
- **原典**　§5.1、PDF 37ページ、3〜4行

### GNU-055 C関数本体の開始波括弧は第1桁にあるか。

- **評価**　適合
- **評価理由**　print_help、parse_options、mainの関数本体の開始波括弧はいずれも第1桁にある。
- **エビデンス**　[hello/src/hello.c:48-50,70-72,114-116](hello/src/hello.c)
- **原典**　§5.1、PDF 37ページ、5〜8行

### GNU-056 式を複数行に分ける際、演算子の前で改行しているか。

- **評価**　適合
- **評価理由**　自前のCの確認範囲で、複数行式における行末二項演算子の違反を認めなかった。
- **エビデンス**　[hello/src/hello.c](hello/src/hello.c)、[hello/src/system.h](hello/src/system.h)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§5.1、PDF 38ページ、13〜16行

### GNU-057 プログラムの冒頭に目的を簡潔に説明するコメントがあるか。

- **評価**　適合
- **評価理由**　プログラムの冒頭に挨拶を表示して終了するという目的を明記している。
- **エビデンス**　[hello/src/hello.c:1](hello/src/hello.c)
- **原典**　§5.2、PDF 39ページ、3〜7行

### GNU-058 GNUプログラムのコメントは英語で書かれているか。

- **評価**　適合
- **評価理由**　自前のCとヘッダーの実装コメントは英語で書かれている。
- **エビデンス**　[hello/src/hello.c:1,36-67,86,119-143](hello/src/hello.c)、[hello/src/system.h:21-59](hello/src/system.h)
- **原典**　§5.2、PDF 39ページ、8〜10行

### GNU-059 各関数のコメントで動作と引数の値の意味や用途を説明しているか。

- **評価**　不適合
- **評価理由**　parse_optionsとmainに関数全体の説明がなく、parse_optionsのgreeting_msgを介した設定やエラー終了条件が関数コメントに記載されていない。
- **エビデンス**　[hello/src/hello.c:45-49,70-112,114-147](hello/src/hello.c)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§5.2、PDF 39ページ、13〜20行
- **静的検査の該当出力**　#1 REVIEW `src/hello.c:70`、#3 REVIEW `src/hello.c:114`

### GNU-060 各static変数に説明コメントがあるか。

- **評価**　不適合
- **評価理由**　静的記憶域のオプション表longoptsについて、その役割を説明するコメントがない。
- **エビデンス**　[hello/src/hello.c:70-83](hello/src/hello.c)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§5.2、PDF 39ページ、34〜37行
- **静的検査の該当出力**　#2 REVIEW `src/hello.c:75`

### GNU-061 短く入れ子のない条件を除き、#endifのコメントで条件とその肯定・否定を示しているか。

- **評価**　不適合
- **評価理由**　ENABLE_NLS分岐は外側のヘッダーガード内に入れ子になっており、閉じる#endifに条件と極性のコメントがない。
- **エビデンス**　[hello/src/system.h:18-19,39-45,68](hello/src/system.h)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§5.2、PDF 39ページ、38〜40行
- **静的検査の該当出力**　#4 REVIEW `src/system.h:45`

### GNU-062 オブジェクト、仮引数、関数の戻り値の型を明示しているか。

- **評価**　適合
- **評価理由**　変数、仮引数および戻り値の型が明示されている。
- **エビデンス**　[hello/src/hello.c:48-50,70-83,114-139](hello/src/hello.c)
- **原典**　§5.3、PDF 40ページ、15〜17行

### GNU-063 局所変数や仮引数が大域識別子を隠していないか。

- **評価**　適合
- **評価理由**　自前のCで局所識別子と可視の大域識別子の衝突を認めなかった。
- **エビデンス**　[hello/src/hello.c:36-83,114-141](hello/src/hello.c)、[hello/src/system.h:39-66](hello/src/system.h)
- **原典**　§5.3、PDF 40ページ、39〜40行

### GNU-064 if内にif-elseを入れ子にする際、波括弧を使っているか。

- **評価**　適合
- **評価理由**　引数失敗分岐は外側のifを波括弧で囲む。波括弧のないifの内部にif-elseは認めなかった。
- **エビデンス**　[hello/src/hello.c:104-111,140-141](hello/src/hello.c)
- **原典**　§5.3、PDF 41ページ、8〜12行

### GNU-065 ifの条件式内の代入をできる限り避けているか。

- **評価**　適合
- **評価理由**　ifの条件式に代入はない。getopt_longの代入はforの走査条件にある。
- **エビデンス**　[hello/src/hello.c:83,104-111,140-141](hello/src/hello.c)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§5.3、PDF 41ページ、41〜44行

### GNU-066 GNUの変数名と関数名は意味が伝わる英語になっているか。

- **評価**　適合
- **評価理由**　greeting_msg、parse_options、print_helpなどが意味を示し、短い局所名は用途の限定された変数として使われる。
- **エビデンス**　[hello/src/hello.c:48-49,70-83,119-141](hello/src/hello.c)
- **原典**　§5.4、PDF 42ページ、7〜12行

### GNU-067 識別子内の単語をアンダースコアで区切っているか。

- **評価**　適合
- **評価理由**　自前の複数語識別子はPROGRAM_NAME、print_help、parse_options、emit_try_helpなどアンダースコアで区切られている。
- **エビデンス**　[hello/src/hello.c:36-49,70-71](hello/src/hello.c)、[hello/src/system.h:60](hello/src/system.h)
- **原典**　§5.4、PDF 42ページ、16〜20行

### GNU-068 オプション指定を表す変数はオプションの文字ではなく意味に基づいて命名されているか。

- **評価**　適合
- **評価理由**　オプションの効果はgreeting_msgに保持し、専用値はOPT_HELP、OPT_VERSIONと命名している。
- **エビデンス**　[hello/src/hello.c:70-98](hello/src/hello.c)
- **原典**　§5.4、PDF 42ページ、21〜25行

### GNU-069 readdirなどの上位インターフェースがあれば使い、内部形式への依存を避けているか。

- **評価**　対象外
- **評価理由**　ディレクトリやその他の内部ファイル形式を直接走査する機能がない。
- **エビデンス**　[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§5.5、PDF 43ページ、21〜22行

### GNU-070 intの先頭が最下位バイトだと仮定していないか。

- **評価**　適合
- **評価理由**　整数の先頭バイトを参照するコードがなく、文字幅等は型と標準関数で扱う。
- **エビデンス**　[hello/src/hello.c:73-83,135-141](hello/src/hello.c)
- **原典**　§5.6、PDF 44ページ、18〜21行

### GNU-071 ポインタから整数へのキャストを可能な限り避けているか。

- **評価**　適合
- **評価理由**　自前のCソースにポインタから整数へのキャストを認めなかった。
- **エビデンス**　[hello/src/hello.c:87-89,135-141](hello/src/hello.c)、[hello/src/system.h](hello/src/system.h)
- **原典**　§5.6、PDF 44ページ、32〜35行

### GNU-072 可能な範囲で標準のシステムインターフェースを使っているか。

- **評価**　適合
- **評価理由**　ロケール、文字列、入出力に標準インターフェースを使い、POSIX機能の不足はGnulibで補う方針がある。
- **エビデンス**　[hello/src/system.h:21-35](hello/src/system.h)、[hello/src/hello.c:119-146](hello/src/hello.c)
- **原典**　§5.7、PDF 45ページ、2〜6行

### GNU-073 プログラムの翻訳にGNU gettextを使っているか。

- **評価**　適合
- **評価理由**　GNU gettextを構成し、翻訳対象を_()でマークし、実行時にドメインを設定する。
- **エビデンス**　[hello/configure.ac:64-69](hello/configure.ac)、[hello/src/system.h:39-48](hello/src/system.h)、[hello/src/hello.c:119-127](hello/src/hello.c)、[hello/po/POTFILES.in](hello/po/POTFILES.in)
- **原典**　§5.8、PDF 45ページ、29〜33行

### GNU-074 非ASCII文字が必要な場合、少なくとも各ファイル内で文字エンコーディングを統一しているか。

- **評価**　不適合
- **評価理由**　同じ po/ChangeLog の同一人物名がUTF-8バイト列と単バイトの非UTF-8表記で混在している。旧履歴の別ファイルにある単バイト表記はファイル内混在の根拠に含めない。
- **エビデンス**　[hello/po/ChangeLog:141,196,243,279](hello/po/ChangeLog)、[audit-evidence/local-checks.txt](audit-evidence/local-checks.txt)
- **原典**　§5.9、PDF 47ページ、15〜16行

### GNU-075 Cロケールで利用者向けメッセージの引用符にASCII文字を使っているか。

- **評価**　判断保留
- **評価理由**　直接実装した案内の引用符はASCII。余剰オペランドの引用はGnulibに委ね、Cロケールの実行出力がない。
- **エビデンス**　[hello/src/system.h:60-65](hello/src/system.h)、[hello/src/hello.c:104-109](hello/src/hello.c)、[hello/tests/operand-1](hello/tests/operand-1)
- **原典**　§5.10、PDF 47ページ、18〜21行
- **判定に必要な確認**　LC_ALL=Cで引用を伴う診断を実行し、出力バイトを確認する。

### GNU-076 ファイルごとにmmapを試し、失敗時はreadやwriteに切り替えるか。

- **評価**　対象外
- **評価理由**　ファイルを処理する機能がなく、mmapとread・writeを切り替える場面がない。
- **エビデンス**　[hello/src/hello.c:114-147](hello/src/hello.c)
- **原典**　§5.11、PDF 47ページ、37〜41行

## 原典 第6章

### GNU-077 GNUパッケージに学習用と参照用を兼ねたTexinfo文書があるか。

- **評価**　適合
- **評価理由**　Texinfoマニュアルに概要、使用例、起動方法、索引があり、ビルド対象に登録されている。
- **エビデンス**　[hello/doc/hello.texi:58-64,68-75,183-266,312-315](hello/doc/hello.texi)、[hello/doc/local.mk:19-22](hello/doc/local.mk)
- **原典**　§6.1、PDF 48ページ、12〜15行

### GNU-078 マニュアルはすべてのコマンドとコマンドラインオプションを網羅し、使用例を示しているか。

- **評価**　適合
- **評価理由**　唯一のコマンドと実装される四つの長いオプション、短い別名および使用例を収録している。
- **エビデンス**　[hello/doc/hello.texi:183-266](hello/doc/hello.texi)、[hello/src/hello.c:74-83](hello/src/hello.c)
- **原典**　§6.1、PDF 49ページ、18〜21行

### GNU-079 マニュアルに参照用の索引があるか。

- **評価**　適合
- **評価理由**　概念索引を生成するprintindexがあり、オプション索引の項目も概念索引にまとめている。
- **エビデンス**　[hello/doc/hello.texi:9-11,230-258,312-315](hello/doc/hello.texi)
- **原典**　§6.1、PDF 49ページ、39〜43行

### GNU-080 マニュアルに本文の誤りを報告するメールアドレスがあるか。

- **評価**　適合
- **評価理由**　マニュアルにバグ報告の章と連絡先メールアドレスがある。
- **エビデンス**　[hello/doc/hello.texi:269-281](hello/doc/hello.texi)
- **原典**　§6.1、PDF 50ページ、4〜5行

### GNU-081 英文書では誤った入力を「illegal」ではなく「invalid」と表現しているか。

- **評価**　適合
- **評価理由**　利用者向け英文の確認範囲で誤入力をillegalと呼ぶ記載を認めなかった。旧履歴にある用例はCの型の組合せを指す。
- **エビデンス**　[hello/doc/hello.texi](hello/doc/hello.texi)、[hello/README](hello/README)、[hello/src/ChangeLog:313](hello/src/ChangeLog)
- **原典**　§6.1、PDF 50ページ、9〜10行

### GNU-082 マニュアルは説明文字列を集めるだけでなく、文脈に沿って概念を説明しているか。

- **評価**　適合
- **評価理由**　概要、サンプル出力、引数の優先順位を独立した文脈で説明している。
- **エビデンス**　[hello/doc/hello.texi:68-95,183-206,264-266](hello/doc/hello.texi)
- **原典**　§6.2、PDF 50ページ、21〜30行

### GNU-083 表題ページとTopノードの両方に対象バージョンがあるか。

- **評価**　適合
- **評価理由**　表題ページとTopノードの両方でVERSIONを参照する。
- **エビデンス**　[hello/doc/hello.texi:38-55](hello/doc/hello.texi)
- **原典**　§6.3、PDF 50ページ、38〜40行

### GNU-084 数ページを超えるGNUマニュアルにGNU自由文書ライセンスを使っているか。

- **評価**　適合
- **評価理由**　マニュアルにGNU FDL 1.3以降の許諾を表示し、ライセンスの本文を取り込む。
- **エビデンス**　[hello/doc/hello.texi:14-28,306-309](hello/doc/hello.texi)
- **原典**　§6.4、PDF 51ページ、13〜16行

### GNU-085 表題ページに主な執筆者本人を著者として記載しているか。

- **評価**　不適合
- **評価理由**　表題ページの著者欄がGNU Hello Developersという団体名義で、マニュアルの主な執筆者を個人として記載していない。本文のプログラム作者一覧は表題ページの記載要件を満たさない。
- **エビデンス**　[hello/doc/hello.texi:38-45,168-180](hello/doc/hello.texi)
- **原典**　§6.5、PDF 51ページ、24〜26行

### GNU-086 FSFが印刷版を発行する場合、オンライン版の冒頭で入手方法を案内しているか。

- **評価**　判断保留
- **評価理由**　マニュアル冒頭に印刷版の購入案内がない。FSFがこのマニュアルの印刷版を発行しているかはローカル資料から確定できない。
- **エビデンス**　[hello/doc/hello.texi:29-31,38-56](hello/doc/hello.texi)
- **原典**　§6.6、PDF 51ページ、28〜32行
- **判定に必要な確認**　FSFによる印刷版発行の有無を確認する。発行があればオンライン版の冒頭案内を評価する。

### GNU-087 NEWSの先頭に利用者に関係する主な変更を版ごとに追加し、過去の記載も残しているか。

- **評価**　適合
- **評価理由**　開発中の記載と直近リリースの利用者向け変更が先頭側にあり、旧版の記載も残っている。
- **エビデンス**　[hello/NEWS:1-44,150-158](hello/NEWS)
- **原典**　§6.7、PDF 51ページ、36〜40行

### GNU-088 変更履歴はソースファイルの全変更を十分な詳しさで正確に説明しているか。

- **評価**　判断保留
- **評価理由**　旧履歴とGitからの変更履歴生成規則があり、直近の確認標本に変更説明がある。履歴が浅く、全変更の網羅性・正確性は未確定。
- **エビデンス**　[hello/ChangeLog.O:1-45](hello/ChangeLog.O)、[hello/Makefile.am:123-138](hello/Makefile.am)、[audit-evidence/environment.txt](audit-evidence/environment.txt)
- **原典**　§6.8、PDF 52ページ、5〜12行
- **判定に必要な確認**　完全な履歴か生成済みChangeLogを取得し、主要変更と差分を突き合わせる。

### GNU-089 変更履歴の各項目は一連の変更を要約した1行の文で始まるか。

- **評価**　不適合
- **評価理由**　直近コミットの見出しには変更の要約がある。一方、旧ChangeLog.Oの冒頭項目は著者行に続いてファイル別の列挙から始まり、変更一式の一行要約がない。
- **エビデンス**　[hello/ChangeLog.O:1-13,19-29](hello/ChangeLog.O)、[audit-evidence/environment.txt](audit-evidence/environment.txt)
- **原典**　§6.8.1、PDF 53ページ、9〜13行

### GNU-090 他者の変更をコミットする際、バージョン管理機能で実際の作者を記録しているか。

- **評価**　判断保留
- **評価理由**　Gitに著者とコミッターの記録欄があり、標本にも値がある。値が実際の作者と一致することは全対象について検証できない。
- **エビデンス**　[audit-evidence/environment.txt](audit-evidence/environment.txt)、[hello/README:43-60](hello/README)
- **原典**　§6.8.2、PDF 56ページ、5〜6行
- **判定に必要な確認**　他者のパッチを取り込んだ代表例を投稿原本・承認と照合する。

### GNU-091 単純な呼び出し方法の変更をまとめて記録する場合、呼び出される関数の項目に全呼び出し元の更新を記しているか。

- **評価**　判断保留
- **評価理由**　単純な呼び出し方法変更を一括記載した事例の適用有無を浅い履歴から確定できない。
- **エビデンス**　[hello/Makefile.am:123-138](hello/Makefile.am)、[audit-evidence/environment.txt](audit-evidence/environment.txt)
- **原典**　§6.8.3、PDF 56ページ、21〜26行
- **判定に必要な確認**　完全な履歴から対象事例を抽出し、全呼出元の扱いと記載を確認する。

### GNU-092 条件付きの変更では履歴に条件名を角括弧で囲んで示しているか。

- **評価**　適合
- **評価理由**　確認したNLSの条件付きマクロ変更では、該当する変更記述が条件名を角括弧で明示している。判定はGit上の確認事例に基づく。
- **エビデンス**　[hello/src/system.h:39-45](hello/src/system.h)、[audit-evidence/nls-change.txt](audit-evidence/nls-change.txt)
- **原典**　§6.8.4、PDF 57ページ、13〜17行

### GNU-093 関数内の変更箇所を特定する際、その役割を山括弧で囲んで記しているか。

- **評価**　判断保留
- **評価理由**　関数内の部分を役割で特定する必要がある変更と、通常の関数単位の変更の区分を完全な履歴で確認できていない。
- **エビデンス**　[hello/ChangeLog.O](hello/ChangeLog.O)、[audit-evidence/environment.txt](audit-evidence/environment.txt)
- **原典**　§6.8.5、PDF 57ページ、40〜42行
- **判定に必要な確認**　長い関数内の特定部分を変更した履歴例を確認する。

### GNU-094 保守していないmanページの冒頭付近でその旨を伝え、優先すべきTexinfoマニュアルと参照方法を案内しているか。

- **評価**　対象外
- **評価理由**　manページはGitからのビルドで現行の実行ファイルから生成される構成で、保守されていない固定manページを前提にしていない。
- **エビデンス**　[hello/configure.ac:43-58](hello/configure.ac)、[hello/Makefile.am:54-68](hello/Makefile.am)、[hello/man/hello.x](hello/man/hello.x)
- **原典**　§6.9、PDF 58ページ、17〜20行

### GNU-095 manページに著作権表示と自由なライセンスが含まれているか。

- **評価**　判断保留
- **評価理由**　生成用の追加文にはライセンス表示がなく、最終ページが実行ファイルの版表示をどう取り込むかは未検証。
- **エビデンス**　[hello/man/hello.x:1-8](hello/man/hello.x)、[hello/Makefile.am:59-65](hello/Makefile.am)
- **原典**　§6.9、PDF 58ページ、21〜23行
- **判定に必要な確認**　生成したhello.1で著作権表示と自由なライセンスの記載を確認する。

### GNU-096 不自由な文書を参照する際、構成、文言、表、例の転用を避けているか。

- **評価**　判断保留
- **評価理由**　現在の文書と外部参照は確認できるが、作成過程で参照した文書と転用の有無は確定できない。
- **エビデンス**　[hello/doc/hello.texi:68-147](hello/doc/hello.texi)、[hello/README:69-72](hello/README)
- **原典**　§6.10、PDF 58ページ、32〜37行
- **判定に必要な確認**　執筆者が参照した外部資料と必要に応じて対応箇所の比較結果を確認する。

## 原典 第7章

### GNU-097 GNU配布物に、コンパイルに影響する設定を記録するconfigureシェルスクリプトがあるか。

- **評価**　判断保留
- **評価理由**　configure.acは生成手順を備える。展開済み配布物のconfigureは未確認。
- **エビデンス**　[hello/configure.ac:1,25-37,68-70](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.1、PDF 59ページ、5〜8行
- **判定に必要な確認**　同一コミットの配布アーカイブを展開し、configureを確認する。

### GNU-098 configureがMakefileを生成する場合、入力変更時にMakefileターゲットで前回の設定を使ってconfigureを再実行できるか。

- **評価**　判断保留
- **評価理由**　configureからMakefileを生成する設定は確認した。入力更新時に旧オプションで再実行する規則は生成Makefileでの確認が必要。
- **エビデンス**　[hello/configure.ac:68-70](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.1、PDF 59ページ、22〜25行
- **判定に必要な確認**　生成済みMakefileの依存関係と、設定変更後の再実行ログを確認する。

### GNU-099 configureは直近の設定オプションをconfig.statusに記録するか。

- **評価**　判断保留
- **評価理由**　READMEはconfig.statusを案内している。実際に記録されたオプションは未確認。
- **エビデンス**　[hello/README:38-40](hello/README)、[hello/configure.ac:68-70](hello/configure.ac)
- **原典**　§7.1、PDF 59ページ、29〜31行
- **判定に必要な確認**　設定フラグを与えて生成したconfig.statusを確認する。

### GNU-100 configureは--srcdir=dirnameを受け付け、自動検出でソースが見つからない場合にエラーを報告するか。

- **評価**　判断保留
- **評価理由**　ソースの識別ファイルを指定している。--srcdirの受理と不正パスでのエラーは未実行。
- **エビデンス**　[hello/configure.ac:25-27](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.1、PDF 59ページ、32〜39行
- **判定に必要な確認**　ソース外ディレクトリから、正しいパスと存在しないパスの両方を指定して確認する。

### GNU-101 configureは--build=buildtypeを受け付けるか。

- **評価**　判断保留
- **評価理由**　ビルド環境を設定する生成済みconfigureが得られず、--buildの受理を確認できない。
- **エビデンス**　[hello/configure.ac:29-37,43-48](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.1、PDF 60ページ、19〜21行
- **判定に必要な確認**　生成configureの--helpと--buildでの設定ログを確認する。

### GNU-102 --enableオプションで有用な機能や動作を別のものに置き換えていないか。

- **評価**　判断保留
- **評価理由**　自前のconfigure.acに独自の機能置換オプションは見当たらない。Gnulib由来も含む有効オプション一覧は得られない。
- **エビデンス**　[hello/configure.ac:29-37,64-70](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.1、PDF 60ページ、32〜35行
- **判定に必要な確認**　生成configureの--helpと、各enableオプションの意味を確認する。

### GNU-103 すべてのMakefileにSHELL = /bin/shの指定があるか。

- **評価**　判断保留
- **評価理由**　静的検査は生成済みMakefileを走査できなかった。テンプレートから最終的なSHELL値は確定しない。
- **エビデンス**　[hello/Makefile.am:1-3,86](hello/Makefile.am)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§7.2.1、PDF 61ページ、41〜42行
- **判定に必要な確認**　生成された全対象Makefileの有効なSHELL指定を確認する。

### GNU-104 レシピはPATHにカレントディレクトリがあると仮定せずにローカルプログラムを起動するか。

- **評価**　適合
- **評価理由**　自前のレシピはビルドしたhelloをtop_builddirで指定し、テストにはPATHの先頭を明示する。ChangeLog生成もtop_srcdir経由で起動する。
- **エビデンス**　[hello/Makefile.am:59-65,86-92,128-135](hello/Makefile.am)
- **原典**　§7.2.1、PDF 62ページ、11〜14行

### GNU-105 Makefileのコマンドとシェルスクリプトは従来のBourne shとPOSIX shの両方で動作するか。

- **評価**　判断保留
- **評価理由**　自前のシェル宣言とレシピは確認したが、生成スクリプトを含めた従来Bourne shとPOSIX shでの移植性を検証できなかった。
- **エビデンス**　[hello/Makefile.am:86-117](hello/Makefile.am)、[hello/build-aux/git-version-gen:1](hello/build-aux/git-version-gen)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.2、PDF 63ページ、3〜5行
- **判定に必要な確認**　対応するシェルでconfigure・make・checkを実行し、例外と使用構文を確認する。

### GNU-106 ビルドでシンボリックリンクを使う場合、非対応システム向けの代替手段があるか。

- **評価**　判断保留
- **評価理由**　自前のレシピに必須のシンボリックリンク作成は見当たらない。生成された設定・規則での使用と代替経路は未確認。
- **エビデンス**　[hello/Makefile.am:59-68,120-138](hello/Makefile.am)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.2、PDF 63ページ、30〜35行
- **判定に必要な確認**　生成構成でのリンク作成の有無と、非対応環境での代替経路を確認する。

### GNU-107 大半のユーティリティコマンドをmake変数で利用者が変更できるか。

- **評価**　判断保留
- **評価理由**　HELP2MANやSHELLの変数利用は確認したが、主要ユーティリティ全体の上書き可否は生成Makefileが必要。
- **エビデンス**　[hello/Makefile.am:59-63,86,98-117](hello/Makefile.am)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.3、PDF 63ページ、37〜42行
- **判定に必要な確認**　生成Makefileのコマンド変数と利用箇所を確認する。

### GNU-108 リンク時も含めCコンパイラを呼び出すたびに、他のオプション変数の後にCFLAGSを置いているか。

- **評価**　判断保留
- **評価理由**　コンパイル・リンクのレシピは生成規則に依存し、CFLAGSの位置を確認できなかった。
- **エビデンス**　[hello/Makefile.am:23-26,39-49](hello/Makefile.am)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§7.2.3、PDF 64ページ、22〜25行
- **判定に必要な確認**　ビルドの詳細出力でコンパイルとリンクの両方の引数順を確認する。

### GNU-109 INSTALL、INSTALL_PROGRAM、INSTALL_DATAを定義し、インストールに使っているか。

- **評価**　判断保留
- **評価理由**　bin_PROGRAMSでインストール対象は確認できる。INSTALL系変数の定義と利用は生成規則が必要。
- **エビデンス**　[hello/Makefile.am:39-40,54-57](hello/Makefile.am)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.3、PDF 64ページ、26〜31行
- **判定に必要な確認**　生成Makefileとステージングインストールの詳細ログを確認する。

### GNU-110 利用者指定のDESTDIRにinstall*とuninstall*ターゲットだけで対応しているか。

- **評価**　判断保留
- **評価理由**　自前テンプレートでDESTDIRを使うレシピは認めなかったが、生成規則で適用されるターゲットを確定できない。
- **エビデンス**　[hello/Makefile.am](hello/Makefile.am)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§7.2.4、PDF 65ページ、2〜10行
- **判定に必要な確認**　DESTDIRを明示し、installとuninstallの対象パスを確認する。

### GNU-111 MakefileでDESTDIRの値を設定せず、インストールされるファイルの内容にも埋め込んでいないか。

- **評価**　判断保留
- **評価理由**　自前ファイルにDESTDIRの初期値や埋め込みを認めない。生成Makefileとインストール後の成果物は未確認。
- **エビデンス**　[hello/Makefile.am](hello/Makefile.am)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§7.2.4、PDF 65ページ、14〜17行
- **判定に必要な確認**　生成規則の代入とステージング後のファイル内容を検査する。

### GNU-112 インストール先ディレクトリを変数で指定しているか。

- **評価**　判断保留
- **評価理由**　実行ファイル・manのインストール対象は宣言される。実際のディレクトリ変数連動は生成規則での確認が必要。
- **エビデンス**　[hello/Makefile.am:39-40,54-57](hello/Makefile.am)、[hello/doc/local.mk:19-22](hello/doc/local.mk)
- **原典**　§7.2.5、PDF 65ページ、26〜29行
- **判定に必要な確認**　bindir、mandir等を変更してインストール先を確認する。

### GNU-113 prefixの既定値は/usr/localか。

- **評価**　判断保留
- **評価理由**　prefixの既定値の上書きは自前のconfigure.acに見当たらない。最終的な既定値を確認する生成物がない。
- **エビデンス**　[hello/configure.ac:13-37,68-70](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.5、PDF 65ページ、41〜45行
- **判定に必要な確認**　prefixを指定せず構成し、生成Makefileの値を確認する。

### GNU-114 exec_prefixの既定値は$(prefix)か。

- **評価**　判断保留
- **評価理由**　exec_prefixの設定結果を確認する生成Makefileがない。
- **エビデンス**　[hello/configure.ac:68-70](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.5、PDF 66ページ、2〜6行
- **判定に必要な確認**　prefixだけ変更し、exec_prefixがその値に追随することを確認する。

### GNU-115 oldincludedirが空の場合、ヘッダーの2か所目へのインストールを省くか。

- **評価**　対象外
- **評価理由**　system.hは実行ファイルの内部ソースとして扱われ、公開ヘッダーのインストール定義がない。
- **エビデンス**　[hello/Makefile.am:39-40,81-84](hello/Makefile.am)
- **原典**　§7.2.5、PDF 68ページ、20〜22行

### GNU-116 既定のallターゲットは文書を再生成せずプログラム全体をビルドするか。

- **評価**　判断保留
- **評価理由**　Git構成ではman生成規則がある。展開配布物での既定allの依存関係と、文書の再生成有無は未確認。
- **エビデンス**　[hello/Makefile.am:54-68](hello/Makefile.am)、[hello/doc/local.mk:19-26](hello/doc/local.mk)
- **原典**　§7.2.6、PDF 70ページ、25〜29行
- **判定に必要な確認**　配布物からmakeし、既定ターゲットの依存関係と再生成を確認する。

### GNU-117 既定の規則ではコンパイルとリンクの両方で-gを使うか。

- **評価**　判断保留
- **評価理由**　AC_PROG_CCの使用は確認したが、実際の既定フラグとリンク時の-gは確認できない。
- **エビデンス**　[hello/configure.ac:29-31](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.6、PDF 70ページ、30〜32行
- **判定に必要な確認**　フラグ未設定のビルドでコンパイル・リンクの詳細ログを確認する。

### GNU-118 installでは実行ファイルにstripをかけずにインストールするか。

- **評価**　判断保留
- **評価理由**　自前テンプレートに通常インストール時のstrip呼び出しはない。生成されたinstallレシピは未確認。
- **エビデンス**　[hello/Makefile.am:39-40,54-68](hello/Makefile.am)、[audit-evidence/static.json](audit-evidence/static.json)
- **原典**　§7.2.6、PDF 70ページ、33〜37行
- **判定に必要な確認**　通常installの実行ログと配置したバイナリのシンボルを確認する。

### GNU-119 uninstallはビルドディレクトリを変更せずにインストール済みのコピーを削除するか。

- **評価**　判断保留
- **評価理由**　生成されたuninstallの動作を確認していない。
- **エビデンス**　[hello/configure.ac:68-70](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.6、PDF 72ページ、2〜6行
- **判定に必要な確認**　ステージング領域へインストール後にuninstallし、配置先とビルドツリーの差分を確認する。

### GNU-120 install-stripはインストールするコピーだけにstripをかけるか。

- **評価**　判断保留
- **評価理由**　生成されたinstall-stripの動作を確認していない。
- **エビデンス**　[hello/configure.ac:68-70](hello/configure.ac)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.6、PDF 72ページ、9〜20行
- **判定に必要な確認**　ステージング先とビルド元のバイナリを比較する。

### GNU-121 distcleanで設定とビルドによる生成物を削除し、配布時のファイルを残すか。

- **評価**　判断保留
- **評価理由**　個別のCLEANFILESなどはあるが、配布物でのdistcleanの削除範囲を確認できない。
- **エビデンス**　[hello/Makefile.am:51-52,67,81-84](hello/Makefile.am)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.6、PDF 72ページ、31〜37行
- **判定に必要な確認**　展開直後とdistclean後のファイル一覧・内容を比較する。

### GNU-122 文書生成用のhtml、pdf、psターゲットはallから独立して呼び出す構成か。

- **評価**　判断保留
- **評価理由**　Texinfoを登録しており、html・pdf・psのターゲットとallとの関係は生成Makefileに依存する。
- **エビデンス**　[hello/doc/local.mk:19-26](hello/doc/local.mk)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.6、PDF 73ページ、32〜37行
- **判定に必要な確認**　各文書ターゲットを個別に起動し、allの依存関係を確認する。

### GNU-123 distは配布するすべての非ソースファイルに明示的に依存しているか。

- **評価**　判断保留
- **評価理由**　EXTRA_DISTに追加ファイルを列挙し、dist-hookに生成処理がある。全配布生成物の依存や鮮度は未確認。
- **エビデンス**　[hello/Makefile.am:28-34,54-65,120-138](hello/Makefile.am)
- **原典**　§7.2.6、PDF 74ページ、22〜24行
- **判定に必要な確認**　生成されたdist規則とアーカイブ内容を比較し、入力を更新して再生成を確認する。

### GNU-124 ビルド後、インストール前に自己テストを実行できるか。

- **評価**　適合
- **評価理由**　自動テストをTESTSに登録し、テスト用PATHにビルドディレクトリを明示している。構成上、インストール前の実行を想定することを確認した。
- **エビデンス**　[hello/Makefile.am:70-92](hello/Makefile.am)、[hello/tests/hello-1](hello/tests/hello-1)
- **原典**　§7.2.6、PDF 74ページ、25〜27行

### GNU-125 installcheckはPATHに$(bindir)があると仮定せずに動作するか。

- **評価**　判断保留
- **評価理由**　自前のinstallcheck固有のテストは確認できない。生成後にテストが存在するかを含め未確認。
- **エビデンス**　[hello/Makefile.am:70-92,120-121](hello/Makefile.am)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.6、PDF 74ページ、30〜34行
- **判定に必要な確認**　生成installcheckの規則を確認し、テストがあればbindirをPATHに含めずに実行する。

### GNU-126 installの各コマンドを通常、インストール前、インストール後のいずれかに分類しているか。

- **評価**　判断保留
- **評価理由**　自前のinstallフックは確認できない。生成されたインストール規則のコマンド分類は未確認。
- **エビデンス**　[hello/Makefile.am:39-40,54-57,120-121](hello/Makefile.am)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.2.7、PDF 75ページ、13〜16行
- **判定に必要な確認**　生成installの通常・前処理・後処理フックと配置内容を確認する。

### GNU-127 各リリースに少なくともメジャー番号とマイナー番号があるか。

- **評価**　適合
- **評価理由**　NEWSのリリース記録とローカルのタグに、メジャー・マイナーの組を持つ番号が使われている。
- **エビデンス**　[hello/NEWS:14-58](hello/NEWS)、[audit-evidence/environment.txt](audit-evidence/environment.txt)
- **原典**　§7.3、PDF 76ページ、34〜36行

### GNU-128 パッケージ名-版.tar.gzが同じパッケージ名-版のディレクトリに展開されるか。

- **評価**　判断保留
- **評価理由**　xz配布の追加は記録されているが、gzip配布の存否と展開先を実物で確認できていない。
- **エビデンス**　[hello/configure.ac:19-20](hello/configure.ac)、[audit-evidence/environment.txt](audit-evidence/environment.txt)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.3、PDF 76ページ、37〜38行
- **判定に必要な確認**　同一コミットのgzip配布アーカイブの名前と展開先を確認する。

### GNU-129 ビルドとインストールを行っても配布物に含まれるファイルが変更されないか。

- **評価**　判断保留
- **評価理由**　Git構成と配布物構成を区別し、配布物ではman再生成を避ける。配布ファイル全体の不変性は未確認。
- **エビデンス**　[hello/configure.ac:43-48](hello/configure.ac)、[hello/Makefile.am:54-68](hello/Makefile.am)
- **原典**　§7.3、PDF 76ページ、39〜43行
- **判定に必要な確認**　ビルドとインストールの前後で配布ファイルを比較する。

### GNU-130 配布物にパッケージの概要を記したREADMEがあるか。

- **評価**　判断保留
- **評価理由**　開発ツリーのREADME冒頭にプログラムの概要がある。対象コミットの配布物に含まれることは未確認。
- **エビデンス**　[hello/README:1-3](hello/README)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.3、PDF 76ページ、44〜45行
- **判定に必要な確認**　同一コミットの配布アーカイブのREADMEを確認する。

### GNU-131 READMEからインストール手順を説明するINSTALLを参照しているか。

- **評価**　判断保留
- **評価理由**　READMEはINSTALLを案内する。開発ツリーになく、配布物にあるインストール手順は確認できなかった。
- **エビデンス**　[hello/README:11](hello/README)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.3、PDF 77ページ、5〜6行
- **判定に必要な確認**　配布物のINSTALLで、案内先の存在と手順の内容を確認する。

### GNU-132 READMEに複製条件の参照先があり、採用時はGPLをCOPYING、LGPLをCOPYING.LESSERに収録しているか。

- **評価**　判断保留
- **評価理由**　開発ツリーでREADMEがCOPYINGを案内し、COPYINGにGPL第3版を収録している。配布物への同梱は未確認。
- **エビデンス**　[hello/README:77](hello/README)、[hello/COPYING:1-4](hello/COPYING)、[hello/src/hello.c:5-8](hello/src/hello.c)
- **原典**　§7.3、PDF 77ページ、9〜11行
- **判定に必要な確認**　配布アーカイブ内のREADME・COPYINGを照合する。

### GNU-133 配布物にすべてのソースファイルが含まれているか。

- **評価**　判断保留
- **評価理由**　主なソースとEXTRA_DIST指定は特定できる。Gnulib由来を含め配布物が全ソースを収録するかは未確認。
- **エビデンス**　[hello/Makefile.am:28-49,79,120-121](hello/Makefile.am)、[hello/bootstrap.conf:20-44](hello/bootstrap.conf)
- **原典**　§7.3、PDF 77ページ、12〜14行
- **判定に必要な確認**　生成アーカイブとビルド入力一覧を比較する。

### GNU-134 すべての利用者が配布ファイルを読み取れ、配布ディレクトリの一覧取得と通過ができるか。

- **評価**　判断保留
- **評価理由**　配布物がなく、配布ファイルの読取権限とディレクトリの列挙・通過権限を確認できなかった。
- **エビデンス**　[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)、[tools/USAGE.md](tools/USAGE.md)
- **原典**　§7.3、PDF 77ページ、23〜24行
- **判定に必要な確認**　アーカイブのモードを検査し、権限保持で展開した配布物に静的検査を実行する。

### GNU-135 配布物にシンボリックリンクが含まれていないか。

- **評価**　判断保留
- **評価理由**　静的検査では開発ツリーにシンボリックリンクがなかった。配布アーカイブの項目型は未確認。
- **エビデンス**　[audit-evidence/static.json](audit-evidence/static.json)、[audit-evidence/bootstrap.txt](audit-evidence/bootstrap.txt)
- **原典**　§7.3、PDF 77ページ、29〜32行
- **判定に必要な確認**　配布アーカイブの項目型と展開後のシンボリックリンクを確認する。

## 原典 第8章

### GNU-136 GNUプログラムは不自由なプログラムや同等のオンラインサービスの推奨や宣伝を避けているか。

- **評価**　判断保留
- **評価理由**　自前のCLI・文書で不自由なプログラムの明示的な推奨は確認しなかった。案内先のオンラインサービスの実際の利用条件は未検証。
- **エビデンス**　[hello/src/hello.c:45-68](hello/src/hello.c)、[hello/README:13-30](hello/README)、[hello/doc/hello.texi:74-147](hello/doc/hello.texi)
- **原典**　§8、PDF 78ページ、4〜8行
- **判定に必要な確認**　リンク先で案内される操作と、必須のソフトウェア・外部処理を確認する。

### GNU-137 GNUパッケージは自由ソフトウェアについて不自由な文書への誘導を避けているか。

- **評価**　判断保留
- **評価理由**　GNUプロジェクトの資料が主な参照先。参照先すべての文書ライセンスを確認していない。
- **エビデンス**　[hello/doc/hello.texi:87-147,299-303](hello/doc/hello.texi)、[hello/README:13-30](hello/README)
- **原典**　§8、PDF 79ページ、14〜19行
- **判定に必要な確認**　参照先ごとに対象文書と適用ライセンスを照合する。

### GNU-138 目的の操作に不自由なJavaScriptの実行が必要なウェブページへの誘導を避けているか。

- **評価**　判断保留
- **評価理由**　バグ報告や購読などを外部ページに案内している。案内目的を不自由なJavaScriptなしで達成できるか未確認。
- **エビデンス**　[hello/README:19-30](hello/README)、[hello/configure.ac:39-41](hello/configure.ac)、[hello/man/hello.x:3-8](hello/man/hello.x)
- **原典**　§8、PDF 79ページ、40〜42行
- **判定に必要な確認**　JavaScriptを無効にし、主要な案内先で目的の操作を実地確認する。
