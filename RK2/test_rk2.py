import unittest

from rk2 import DB, Proc, ProcDB, query_g1, query_g2, query_g3


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.dbs = [
            DB(1, 'АудитБД'),
            DB(2, 'СкладБД'),
            DB(3, 'АрхивнаяБД'),
            DB(4, 'АналитикаБД'),
        ]
        self.procs = [
            Proc(10, 'sp_Check', 80, 1),
            Proc(20, 'sp_Move', 90, 3),
            Proc(30, 'sp_Count', 60, 2),
            Proc(40, 'sp_Report', 150, 1),
        ]

    def test_g1_filter(self):
        expected = {
            'АудитБД': ['sp_Check', 'sp_Report'],
            'АрхивнаяБД': ['sp_Move'],
        }
        self.assertEqual(query_g1(self.dbs, self.procs), expected)

    def test_g2_max_lines(self):
        expected = [('СкладБД', 60), ('АрхивнаяБД', 90), ('АудитБД', 150)]
        self.assertEqual(query_g2(self.dbs, self.procs), expected)

    def test_g3_many_to_many(self):
        links = [
            ProcDB(2, 30), ProcDB(1, 10), ProcDB(3, 20), ProcDB(1, 20),
        ]
        expected = [
            ('sp_Move', 90, 'АрхивнаяБД'),
            ('sp_Check', 80, 'АудитБД'),
            ('sp_Move', 90, 'АудитБД'),
            ('sp_Count', 60, 'СкладБД'),
        ]
        self.assertEqual(query_g3(self.dbs, self.procs, links), expected)


if __name__ == '__main__':
    unittest.main()
