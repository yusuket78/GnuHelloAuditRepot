import csv
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import audit_repo as audit


class AuditTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def put(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        path.chmod(0o644)
        return path

    def cli(self, *args):
        return subprocess.run([sys.executable, '-B', audit.__file__, str(self.root), *args],
                              capture_output=True, text=True)

    def test_all_rules(self):
        self.put("src/main.c", """int main(void) {
static int n;
#if A
#if B
if ((n = 1) +
    1) return 0;
#endif
#endif
}
""" + "x"*80)
        self.put("Makefile", """DESTDIR := /a
prefix = /usr
exec_prefix = /opt
build:
\t$(CC) file.c -o $(DESTDIR)/file
all: pdf
install:
\tstrip file
""")
        self.put("README", "hello").chmod(0o600)
        (self.root / 'link').symlink_to('missing')
        first = audit.scan(self.root, True)
        self.assertFalse(first['errors'])
        self.put('manual.texi', 'illegal input')
        (self.root / 'README').unlink()
        second = audit.scan(self.root, True)
        self.assertEqual({i['id'] for i in first['findings'] + second['findings']},
                         {i['id'] for i in audit.catalog().values()})
        by_id = {i['id']: i for i in first['findings']}
        for num, line in [(54,10),(55,1),(56,5),(60,2),(65,5),(108,5),(111,1),(118,8)]:
            self.assertEqual(by_id[f'GNU-{num:03}']['line'], line)
        self.assertEqual(by_id['GNU-054']['path'], 'src/main.c')
        self.assertEqual(by_id['GNU-054']['section'], '5.1')
        self.assertEqual(by_id['GNU-135']['path'], 'link')

    def test_clean(self):
        self.put('main.c', '''/* Purpose.  */
int
main (void)
{
  /* Count.  */
  static int n;
  /* if (n = 1) */
  const char *s = "if (x = 1)";
#if A
  if (n == 0) return 0;
#endif
}
''' + '/' * 79)
        self.put('Makefile', '''SHELL = /bin/sh
prefix = /usr/local
exec_prefix = ${prefix}
INSTALL = install
INSTALL_DATA = $(INSTALL) -m 644
INSTALL_PROGRAM = $(INSTALL)
all:
\t$(CC) $(CFLAGS) -o main main.c
install:
\t$(INSTALL_PROGRAM) main $(DESTDIR)/bin/main
''')
        self.put('manual.texi', '@printindex cp\n@email{bugs@@example.org}')
        for name in ['NEWS','INSTALL','configure','COPYING']:
            self.put(name, '')
        self.put('README', 'See INSTALL and COPYING')
        self.assertEqual(audit.scan(self.root, True)['findings'], [])

    def test_modes(self):
        self.put('.git/ignored.c', 'x'*80)
        (self.root / 'link').symlink_to(self.root)
        result = self.cli('--format','json')
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)['summary']['skipped_links'], 1)
        self.put('長い名前.h', 'x'*80)
        result = self.cli('--format','csv')
        self.assertEqual(result.returncode, 1)
        rows = list(csv.DictReader(io.StringIO(result.stdout.lstrip('\ufeff'))))
        self.assertIn('長い名前.h', [r['path'] for r in rows])
        self.put('bad.h', '').write_bytes(b'\xff')
        result = self.cli('--format','json')
        self.assertEqual(result.returncode, 2)
        self.assertTrue(json.loads(result.stdout)['errors'])

    def test_catalog(self):
        for ext in ('json','csv'):
            actual = subprocess.check_output([sys.executable, '-B', audit.__file__, '--list',
                                              '--format', ext])
            self.assertEqual(actual, audit.CATALOG.with_name('automated_checks.'+ext).read_bytes())
