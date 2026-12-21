#!/usr/bin/env python3
"""One wording for where the 17 cases come from, the one the tech studio page already uses. Safe to re-run."""
import glob, os, re
from site_frame import ROOT
R = [
 ("Seventeen engagements from dot. tech studio's own client work in Saudi Arabia. Client names are withheld; the industry, the problem and the measured result are real.",
  "Seventeen projects our technology lead delivered inside Saudi companies before dot. tech studio. Client names are withheld; the industry, the problem and the measured result are real."),
 ("Seventeen real dot. tech studio engagements. Each page", "Seventeen projects our technology lead delivered inside Saudi companies before dot. tech studio. Each page"),
 ("Seventeen real dot. tech studio engagements in Saudi Arabia, each answering one question with the measured result.", "Seventeen projects by our technology lead inside Saudi companies, each answering one question with the measured result."),
 ("سبعة عشر مشروعًا من أعمال dot. tech studio الفعلية مع عملائها في السعودية.", "سبعة عشر مشروعًا نفّذها قائدنا التقني داخل شركات سعودية قبل dot. tech studio."),
 ("سبعة عشر مشروعًا حقيقيًا من dot. tech studio. كل", "سبعة عشر مشروعًا نفّذها قائدنا التقني داخل شركات سعودية قبل dot. tech studio. كل"),
 ("سبعة عشر مشروعًا حقيقيًا من dot. tech studio في السعودية، كل", "سبعة عشر مشروعًا نفّذها قائدنا التقني داخل شركات سعودية، كل"),
 ("seventeen real, anonymised engagements with the measured before/after numbers.", "seventeen anonymised projects our technology lead delivered inside Saudi companies before dot. tech studio, with the measured before/after numbers."),
 ("the measured result from a real dot. tech studio engagement (client names withheld)", "the measured result from a project our technology lead delivered inside a Saudi company before dot. tech studio (client names withheld)"),
]
n = 0
for p in glob.glob(os.path.join(ROOT, "public", "**", "index.html"), recursive=True) + [os.path.join(ROOT, "public", "llms.txt")]:
    if "case-studies" not in p and "tech-studio-results" not in p and not p.endswith("llms.txt"): continue
    s = o = open(p, encoding="utf-8").read()
    for a, b in R: s = s.replace(a, b)
    s = re.sub(r"مشروع حقيقي نفّذه dot\. tech studio لعميل في", "من عمل قائدنا التقني لشركة في", s)
    s = re.sub(r"A real dot\. tech studio engagement, ([^\"<]*?) sector, Saudi Arabia\.", r"From our technology lead's work in the \1 sector in Saudi Arabia.", s)
    if s != o: open(p, "w", encoding="utf-8").write(s); n += 1
print("fixed", n)
