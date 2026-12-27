"""Read-only GNU checklist scanner. Run python3 audit_repo.py --help."""
import argparse
import bisect
import csv
import json
import os
from pathlib import Path
import re
import stat
import sys
from collections import Counter

CATALOG = Path(__file__).with_name("audit.json")
# Scope, kind of finding, and exact bounds of the implemented check.
RULES = {
    54: ("C", "FAIL", "Cソース・ヘッダーの79文字超過"),
    55: ("C", "REVIEW", "一般的な関数定義で開始波括弧が第1桁以外"),
    56: ("C", "REVIEW", "行末の二項演算子候補"),
    57: ("C", "REVIEW", "mainを定義するファイルの先頭コメント欠落"),
    59: ("C", "REVIEW", "一般的な関数定義の直前コメント欠落"),
    60: ("C", "REVIEW", "単純なstatic変数宣言の説明コメント欠落"),
    61: ("C", "REVIEW", "入れ子の条件で#endifのコメント欠落"),
    65: ("C", "REVIEW", "if条件式中の代入"),
    77: ("tree", "REVIEW", "Texinfoファイルが見つからない"),
    79: ("Texinfo", "REVIEW", "Texinfo全体に@printindexがない"),
    80: ("Texinfo", "REVIEW", "Texinfo全体にメールアドレスが見つからない"),
    81: ("Texinfo", "REVIEW", "illegal input等の表現"),
    87: ("tree", "REVIEW", "トップにNEWSが見つからない"),
    97: ("dist", "FAIL", "トップにconfigureがない"),
    103: ("Makefile", "FAIL", "SHELL = /bin/sh の明示的な指定がない"),
    108: ("Makefile", "REVIEW", "明示的なCCレシピでCFLAGS欠落または後続のオプション"),
    109: ("Makefile", "REVIEW", "INSTALL、INSTALL_PROGRAM、INSTALL_DATAの定義不足"),
    110: ("Makefile", "REVIEW", "install系・uninstall系以外のレシピでDESTDIRを参照"),
    111: ("Makefile", "FAIL", "DESTDIRへの直接代入"),
    113: ("Makefile", "REVIEW", "prefixに/usr/local以外のリテラルを指定"),
    114: ("Makefile", "REVIEW", "exec_prefixにprefix参照以外のリテラルを指定"),
    116: ("Makefile", "REVIEW", "既定ターゲットがall以外の可能性"),
    118: ("Makefile", "REVIEW", "installレシピでstripまたはinstall -sを使用"),
    122: ("Makefile", "REVIEW", "allがhtml、pdf、psに直接依存"),
    130: ("dist", "REVIEW", "トップにREADMEまたはREADME.*がない"),
    131: ("dist", "REVIEW", "INSTALLの欠落またはREADMEからの参照なし"),
    132: ("dist", "REVIEW", "READMEに複製条件への参照が見つからない"),
    134: ("dist", "FAIL", "その他ユーザーの読み取り権限またはディレクトリの検索権限がない"),
    135: ("dist", "FAIL", "配布ツリー内のシンボリックリンク"),
}
SOURCE_FIELDS = ("id", "check_en", "check_ja", "chapter", "section",
                 "pdf_page", "line_start", "line_end")


def catalog():
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    original = {i["id"]: i for i in data["items"]}
    result = {}
    for n, (scope, level, test) in RULES.items():
        item = original[f"GNU-{n:03}"]
        result[n] = {**{k: item[k] for k in SOURCE_FIELDS},
                     "scope": scope, "level": level, "test_ja": test}
    return result


# Preserve offsets when masking comments and literals.
TOKENS = re.compile(r'''/\*.*?(?:\*/|\Z)|//[^\n]*|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*' ''',
                    re.S | re.X)
FUNCTION = re.compile(
    r'(?m)^(?![ \t]*(?:if|for|while|switch|else)\b)[ \t]*'
    r'(?:[a-zA-Z_]\w*[ \t\n*]+)+?(?P<name>[a-zA-Z_]\w*)\s*'
    r'\((?:[^(){};]|\([^(){};]*\))*\)\s*(?P<brace>\{)')


def check_c(text, emit):
    raw = text.split("\n")
    comments = set()

    def mask(match):
        token = match.group()
        if token.startswith("/"):
            comments.add(match.start())
        return re.sub(r"[^\n]", " ", token)

    code = TOKENS.sub(mask, text)
    offsets = []
    stack = []
    pos = 0
    comment_lines = set()
    for i, line in enumerate(code.split("\n"), 1):
        offsets.append(pos)
        if any(pos + k in comments for k, c in enumerate(raw[i-1]) if c == '/'):
            comment_lines.add(i)
        pos += len(line) + 1
        if len(raw[i-1]) > 79:
            emit(54, i, f"{len(raw[i-1])} > 79")
        directive = re.match(r'^\s*#\s*(ifdef|ifndef|if|endif)\b', line)
        if directive:
            if directive[1] == 'endif':
                if stack and stack.pop() and i not in comment_lines:
                    emit(61, i)
            else:
                if stack:
                    stack[-1] = True
                stack.append(bool(stack))
        if line.lstrip().startswith("#"):
            continue
        if re.search(r'(?:\w|\)|\])\s*(?:&&|\|\||==|!=|<=|>=|[+*/%^-])\s*$', line):
            emit(56, i)
        if re.match(r'^\s*static\s+[^();{}=]+(?:=|;)', line):
            if i not in comment_lines and i-1 not in comment_lines and not (
                    i > 1 and raw[i-2].rstrip().endswith("*/")):
                emit(60, i)

    for m in FUNCTION.finditer(code):
        start = bisect.bisect_right(offsets, m.start())
        brace = bisect.bisect_right(offsets, m.start("brace"))
        name = m["name"]
        if name == 'main' and not text.lstrip().startswith(('/*', '//')):
            emit(57, 1)
        if m.start("brace") != offsets[brace-1]:
            emit(55, brace, name)
        prev = start - 2
        while prev >= 0 and not raw[prev].strip():
            prev -= 1
        before = raw[prev].rstrip() if prev >= 0 else ""
        if not (before.endswith('*/') or before.lstrip().startswith('//')
                or start in comment_lines):
            emit(59, start, name)
    condition = re.compile(r'[()]|(?<![=!<>])=(?!=)|[;{}]')
    for m in re.finditer(r'\bif\s*\(', code):
        depth = 1
        for t in condition.finditer(code, m.end()):
            if t[0] == '=':
                emit(65, bisect.bisect_right(offsets, t.start()))
                break
            if t[0] in ';{}':
                break
            depth += 1 if t[0] == '(' else -1
            if not depth:
                break


def logical_lines(text):
    buf = ''
    start = 1
    for i, line in enumerate(text.split('\n'), 1):
        if not buf:
            start = i
        buf += line
        if buf.endswith('\\'):
            buf = buf[:-1] + ' '
        else:
            yield start, buf.split('#', 1)[0].rstrip()
            buf = ''


def check_make(text, emit):
    variables = {}
    targets = []
    first = None
    for i, line in logical_lines(text):
        if not line:
            continue
        if not line.startswith('\t'):
            m = re.match(r' *(?:(?:export|override|private) +)*(\.?\w+)\s*[:?+!]*=\s*(.*)', line)
            if m:
                key, value = m.groups()
                variables[key] = i, value
                if key == 'DESTDIR':
                    emit(111, i)
                continue
            rule = re.match(r' *([^:=]+):+(.*)', line)
            if not rule:
                continue
            targets = rule[1].split()
            deps, sep, line = rule[2].partition(';')
            if not first and targets and not targets[0].startswith('.') and '%' not in targets[0]:
                first = i, targets[0]
            if 'all' in targets and set(deps.split()) & {'html','pdf','ps'}:
                emit(122, i, deps.strip())
            if not sep:
                continue
        if re.search(r'\$[({]CC[)}]', line):
            flags = re.search(r'\$[({]CFLAGS[)}]', line)
            if not flags or re.search(r'\$[({]\w*FLAGS[)}]|\s-(?![co]\b)\w', line[flags.end():]):
                emit(108, i)
        if re.search(r'\$[({]DESTDIR[)}]', line) and targets and not all(
                t.startswith(('install', 'uninstall')) for t in targets):
            emit(110, i, ' '.join(targets))
        if 'install' in targets and re.search(
                r'(?:^|[\s;@-])(?:strip\b|\$[({]STRIP[)}]|(?:install|\$[({]INSTALL\w*[)}])\s+.*?-s\b)', line):
            emit(118, i)
    n, val = variables.get('SHELL', (None, ''))
    if val != '/bin/sh':
        emit(103, n, val)
    missing = sorted({'INSTALL','INSTALL_PROGRAM','INSTALL_DATA'} - variables.keys())
    if missing:
        emit(109, None, ', '.join(missing))
    for key, expected, number in [('prefix','/usr/local',113), ('exec_prefix','$(prefix)',114)]:
        if key in variables:
            i, value = variables[key]
            if value != expected and not any(c in value for c in '$@'):
                emit(number, i, value)
    default = variables.get('.DEFAULT_GOAL', first)
    if default and default[1] and default[1] != 'all':
        emit(116, *default)


def scan(root, distribution=False):
    rules = catalog()
    findings, errors = [], []
    files = set()
    docs, readmes = {}, {}
    counts = Counter()
    skipped_links = 0

    def report(path, number, line=None, detail=""):
        findings.append(dict(path=path, line=line, detail=detail, **rules[number]))

    walk_errors = []

    def onerror(exc):
        walk_errors.append(exc)
        errors.append(str(exc))

    for base, dirs, names in os.walk(root, onerror=onerror, followlinks=False):
        dirs.sort()
        for name in sorted(dirs + names):
            path = Path(base) / name
            rel = path.relative_to(root).as_posix()
            if name in ('.git', '.hg', '.svn'):
                if name in dirs:
                    dirs.remove(name)
                continue
            try:
                mode = path.lstat().st_mode
                if stat.S_ISLNK(mode):
                    if name in dirs:
                        dirs.remove(name)
                    skipped_links += 1
                    if distribution:
                        report(rel, 135)
                    continue
                isdir = stat.S_ISDIR(mode)
                if not isdir and not stat.S_ISREG(mode):
                    errors.append(f"{rel}: 特殊ファイルのため未検査")
                    continue
                required = 5 if isdir else 4
                if distribution and mode & required != required:
                    report(rel, 134, detail=oct(stat.S_IMODE(mode)))
                if isdir:
                    continue
                files.add(rel)
                if path.suffix in ('.c', '.h'):
                    scope = 'C'
                elif name in ('Makefile','makefile','GNUmakefile'):
                    scope = 'Makefile'
                elif path.suffix.lower() in ('.texi','.texinfo','.txi'):
                    scope = 'Texinfo'
                elif distribution and re.fullmatch(r'README(?:\.[^/]*)?', rel):
                    scope = 'README'
                else:
                    continue
                text = path.read_text(encoding='utf-8-sig')
                if '\x00' in text:
                    errors.append(f"{rel}: NULを含むため未検査")
                    continue
            except (OSError, UnicodeError) as exc:
                errors.append(f"{rel}: {exc}")
                continue
            counts[scope] += 1

            def emit(number, line=None, detail=""):
                report(rel, number, line, detail)

            if scope == 'C':
                check_c(text, emit)
            elif scope == 'Makefile':
                check_make(text, emit)
            elif scope == 'Texinfo':
                docs[rel] = text
                for i, line in enumerate(text.splitlines(), 1):
                    if re.search(r'\billegal\s+(input|argument|option|value)\b', line, re.I):
                        emit(81, i)
            else:
                readmes[rel] = text

    if not docs:
        report('.', 77)
    else:
        if not any(re.search(r'^\s*@printindex\b', t, re.M) for t in docs.values()):
            report('.', 79)
        if not any(re.search(r'@email\{|[\w.+-]+@@?[\w.-]+\.\w+', t) for t in docs.values()):
            report('.', 80)
    if 'NEWS' not in files:
        report('NEWS', 87)
    if distribution:
        if 'configure' not in files and not (root / 'configure').is_symlink() and not walk_errors:
            report('configure', 97)
        if not readmes:
            report('README', 130)
        else:
            readme = next(iter(readmes))
            content = '\n'.join(readmes.values())
            if 'INSTALL' not in files or not re.search(r'\bINSTALL\b', content):
                report(readme, 131, detail='INSTALLなし' if 'INSTALL' not in files else '参照なし')
            if not re.search(r'\b(COPYING|LICEN[SC]E)\b', content, re.I):
                report(readme, 132)
    findings.sort(key=lambda f: (f['path'], f['line'] or 0, f['id']))
    summary = dict(files=len(files), inspected=dict(counts), skipped_links=skipped_links,
                   FAIL=sum(f['level']=='FAIL' for f in findings),
                   REVIEW=sum(f['level']=='REVIEW' for f in findings), errors=len(errors))
    return dict(root=str(root), distribution=distribution, summary=summary,
                findings=findings, errors=errors)


def main():
    parser = argparse.ArgumentParser(description="GNU監査項目の静的検査")
    parser.add_argument('root', nargs='?', type=Path, help='リポジトリのトップディレクトリ')
    parser.add_argument('--distribution', action='store_true', help='展開済み配布物の検査を追加')
    parser.add_argument('--list', action='store_true', help='対応項目を一覧表示')
    parser.add_argument('--format', choices=('text','csv','json'), default='text')
    args = parser.parse_args()
    if args.list:
        result = rows = list(catalog().values())
        status = 0
    else:
        if not args.root or not args.root.is_dir():
            parser.error("存在するディレクトリを指定してください")
        result = scan(args.root.resolve(), args.distribution)
        rows = result['findings']
        summary = result['summary']
        status = 2 if result['errors'] else int(summary['FAIL'] > 0)
        if args.format != 'json':
            for error in result['errors']:
                print(error, file=sys.stderr)
            print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)
    if args.format == 'json':
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.format == 'csv':
        fields = ([] if args.list else ['path','line','detail']) + list(
            next(iter(catalog().values())))
        print('\ufeff', end='')
        writer = csv.DictWriter(sys.stdout, fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: "'" + v if isinstance(v, str) and v.startswith(
                ('=', '+', '-', '@', '\t', '\r', '\n')) else v for k,v in row.items()})
    else:
        for r in rows:
            loc = r.get('path', r['scope'])
            if r.get('line'):
                loc += f":{r['line']}"
            print(f"{r['level']} {r['id']} {loc} {r['test_ja']} {r.get('detail','')} "
                  f"[§{r['section']} PDF {r['pdf_page']} L{r['line_start']}-{r['line_end']}]")
    return status


if __name__ == '__main__':
    sys.exit(main())
