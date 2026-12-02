import tempfile, unittest
from pathlib import Path
from audit import scan
class AuditTests(unittest.TestCase):
    def test_detects_patterns(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'app.css').write_text('.x { backdrop-filter: blur(20px); border-radius: 32px; }')
            count, findings=scan(p)
            self.assertEqual(count,1)
            self.assertEqual({x[2] for x in findings},{'glass','large-rounding'})
    def test_clean_and_excluded(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'app.css').write_text('.x { border-radius: 2px; }'); (p/'node_modules').mkdir(); (p/'node_modules'/'bad.css').write_text('.x { animation: x 1s infinite; }')
            self.assertEqual(scan(p),(1,[]))
if __name__=='__main__': unittest.main()
