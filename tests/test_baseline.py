import unittest
from baseline import compare
class Tests(unittest.TestCase):
    def test_matches(self):
        result=compare({"ip_forward":"0","accept_redirects":"0","randomize_va_space":"2","suid_dumpable":"0"})
        self.assertTrue(all(x["status"]=="matches" for x in result))
    def test_unknown(self):
        self.assertTrue(all(x["status"]=="unknown" for x in compare({})))
    def test_review(self):
        self.assertEqual(compare({"ip_forward":"1"})[0]["status"],"review")
