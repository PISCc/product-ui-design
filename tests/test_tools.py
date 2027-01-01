"""Run with python -B tests/test_tools.py. No live user data."""
import json, os, pathlib, subprocess, sys, tempfile, unittest
HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "skills" / "product-ui-design" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import inspect_ui as a


class Tools(unittest.TestCase):
    def test_white_black(self):
        self.assertEqual(a.contrast("fff", "#000")["ratio"],21.0)
        self.assertEqual(a.contrast("000000", "000000")["ratio"],1.0)

    def test_rounding(self):
        self.assertFalse(a.contrast("#777","#fff")["meets"]["4.5"])
        self.assertTrue(a.contrast("#fff","#767676")["meets"]["4.5"])

    def test_invalid_rgb(self):
        for bad in ("#000000FF","##xxx","0","xyz","#red"):
            with self.assertRaises(ValueError): a.rgb(bad)

    def test_android_boundary(self):
        # 420 dpi, 126 px is 48dp. A 125px target is borderline.
        d=a.inspect_android(HERE/"ui.xml",420)
        self.assertEqual((d["examined"],d["skipped"]),(4,1))
        self.assertEqual([i["index"] for i in d["candidates"]],[2,6])
        self.assertIn("verify-accessible-name",d["candidates"][0]["review"])
        self.assertLess(d["candidates"][0]["dp"][0],48)
        self.assertNotIn("隐私",json.dumps(d,ensure_ascii=False))

    def test_android_bad(self):
        with self.assertRaises(ValueError): a.inspect_android(HERE/"ui.xml",0)
        with tempfile.TemporaryDirectory() as temp:
            p=pathlib.Path(temp)/"x.xml"
            for bad in ('<foo/>','<hierarchy/>','<!DOCTYPE x><hierarchy/>'):
                p.write_text(bad,"utf8")
                with self.assertRaises(ValueError): a.inspect_android(p,320)

    def test_one_leaf_only(self):
        with tempfile.TemporaryDirectory() as temp:
            p=pathlib.Path(temp)/"leaf.xml"
            p.write_text('<hierarchy><node clickable="true" text="确认" bounds="[0,0][48,48]"/></hierarchy>',"utf8")
            d=a.inspect_android(p,160)
            self.assertEqual(d["examined"],1)
            self.assertFalse(d["candidates"])

    def test_web(self):
        with tempfile.TemporaryDirectory() as temp:
            out=pathlib.Path(temp)/"out"
            cmd=[sys.executable,"-B",str(SCRIPTS/"probe_web.py"),str(HERE/"overflow.html"),
                 "--out",str(out),"--size","320x640","--size","768x800","--scheme","both"]
            channel=os.environ.get("LAB_BROWSER")
            if channel: cmd+=["--channel",channel]
            subprocess.run(cmd,check=True,timeout=70)
            views=json.loads((out/"report.json").read_text("utf8"))["views"]
            self.assertEqual([v["overflow"] for v in views],[True,True,False,False])
            for v in views:
                self.assertTrue(v["under24"]);self.assertTrue(v["textClipping"])
                self.assertEqual(v["blockedRequests"],1)
                self.assertEqual([e["element"] for e in v["offscreen"]],
                                 ["article","svg"] if v["viewport"]==320 else [])
                self.assertGreater((out/v["screenshot"]).stat().st_size,512)
            self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)

if __name__=="__main__":
    unittest.main(verbosity=2)
