"""Make the public Netlify copy of the tool: the same page with no built-in data.

Tutor, 2026-12-01: "Make the public Netlify copy open empty (files loaded by hand). The pack is for your
group only. Keep the built in version as a local file for demo insurance."

Run from the repo root:  python3 02_WORK/make_public_copy.py
Reads   02_WORK/control_tower.html            (local copy, data built in)
Writes  02_WORK/netlify_public/index.html     (public copy, upload this one file to Netlify)
"""
import re
src = open("02_WORK/control_tower.html", encoding="utf-8").read()
pat = re.compile(r'(<script type="application/json" id="builtin">)(.*?)(</script>)', re.S)
assert len(pat.findall(src)) == 1, "expected exactly one built-in data block"
out = pat.sub(lambda m: m.group(1) + "null" + m.group(3), src)
assert "SUPPLIER_MASTER.csv\", \"text\"" not in out and "MEMO-01" not in out.split('id="builtin">')[1][:20]
open("02_WORK/netlify_public/index.html", "w", encoding="utf-8").write(out)
print("wrote 02_WORK/netlify_public/index.html,", len(out), "bytes (local copy", len(src), "bytes)")
