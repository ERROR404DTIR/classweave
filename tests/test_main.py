import tempfile,unittest
from pathlib import Path
import main
class TimetableTests(unittest.TestCase):
 def test_overlap(self):
  rows=[{"day":"MON","start":main.parse_time("09:00"),"end":main.parse_time("10:00")},{"day":"MON","start":main.parse_time("09:30"),"end":main.parse_time("10:30")}]
  self.assertEqual(len(main.find_conflicts(rows)),1)
 def test_adjacent_is_valid(self):
  rows=[{"day":"TUE","start":main.parse_time("09:00"),"end":main.parse_time("10:00")},{"day":"TUE","start":main.parse_time("10:00"),"end":main.parse_time("11:00")}]
  self.assertEqual(main.find_conflicts(rows),[])
 def test_invalid_csv(self):
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/"s.csv";f.write_text("day,start,end,subject\nMON,10:00,09:00,Math\n")
   with self.assertRaises(ValueError):main.load_sessions(f)
if __name__=="__main__":unittest.main()