"""Verify the profile's project links, resume assets, and feed markers."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
readme = (ROOT / "README.md").read_text(encoding="utf-8")

assert readme.startswith("# Jamshidbek Boynazarov\n")
assert readme.index("## Selected work") < readme.index("## Experience")
for repo in ("tarmoqda-kmp", "CardLens", "mydoners"):
    assert f"https://github.com/whoisjamie/{repo})" in readme

for language in ("en", "uz", "ru"):
    asset = f"assets/resumes/jamshidbek-boynazarov-resume-{language}.pdf"
    assert f"]({asset})" in readme
    assert (ROOT / asset).read_bytes().startswith(b"%PDF-")

start = "<!--START_SECTION:learn-->"
end = "<!--END_SECTION:learn-->"
assert readme.count(start) == readme.count(end) == 1
assert readme.index(start) < readme.index(end)
print("PASS: profile layout, project links, resume assets, and feed markers")
