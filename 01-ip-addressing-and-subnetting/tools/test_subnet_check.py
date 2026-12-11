"""Run with:  python3 -m unittest -v test_subnet_check   (from this folder)"""
import unittest
from subnet_check import analyse


class KnownAnswers(unittest.TestCase):
    def test_class_c_slash_26(self):
        r = analyse("192.168.0.0/26", rows=4)
        self.assertEqual(r["subnet_count"], 4)
        self.assertEqual(r["hosts_per_subnet"], 62)
        self.assertEqual(r["mask"], "255.255.255.192")
        self.assertEqual([x["network"] for x in r["rows"]],
                         ["192.168.0.0", "192.168.0.64", "192.168.0.128", "192.168.0.192"])
        self.assertEqual([x["broadcast"] for x in r["rows"]],
                         ["192.168.0.63", "192.168.0.127", "192.168.0.191", "192.168.0.255"])
        self.assertEqual((r["rows"][1]["first"], r["rows"][1]["last"]), ("192.168.0.65", "192.168.0.126"))

    def test_class_c_slash_27(self):
        r = analyse("192.168.0.0/27", rows=8)
        self.assertEqual(r["subnet_count"], 8)
        self.assertEqual(r["hosts_per_subnet"], 30)
        self.assertEqual(r["rows"][7]["network"], "192.168.0.224")

    def test_class_c_slash_28(self):
        r = analyse("192.168.0.0/28", rows=16)
        self.assertEqual(r["subnet_count"], 16)
        self.assertEqual(r["hosts_per_subnet"], 14)

    def test_class_c_slash_30(self):
        r = analyse("192.168.0.0/30", rows=3)
        self.assertEqual(r["subnet_count"], 64)
        self.assertEqual(r["hosts_per_subnet"], 2)
        self.assertEqual([x["network"] for x in r["rows"]], ["192.168.0.0", "192.168.0.4", "192.168.0.8"])
        self.assertEqual(r["block_size_last_changing_octet"], (4, 4))

    def test_class_b_slash_18(self):
        r = analyse("191.10.0.0/18", rows=4)
        self.assertEqual(r["subnet_count"], 4)
        self.assertEqual(r["hosts_per_subnet"], 16382)
        self.assertEqual((r["rows"][0]["first"], r["rows"][0]["last"]), ("191.10.0.1", "191.10.63.254"))
        self.assertEqual((r["rows"][3]["first"], r["rows"][3]["last"]), ("191.10.192.1", "191.10.255.254"))

    def test_class_a_slash_24(self):
        r = analyse("10.0.0.0/24", rows=3)
        self.assertEqual(r["subnet_count"], 65536)
        self.assertEqual(r["hosts_per_subnet"], 254)
        self.assertEqual([x["network"] for x in r["rows"]], ["10.0.0.0", "10.0.1.0", "10.0.2.0"])

    def test_class_b_slash_24(self):
        r = analyse("172.16.0.0/24", rows=2)
        self.assertEqual(r["subnet_count"], 256)
        self.assertEqual(r["rows"][1]["broadcast"], "172.16.1.255")


if __name__ == "__main__":
    unittest.main()
