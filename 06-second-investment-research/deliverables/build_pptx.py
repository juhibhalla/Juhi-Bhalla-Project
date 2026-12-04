import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

INK=RGBColor(0x16,0x21,0x3A); PAPER=RGBColor(0xF5,0xF3,0xEE); ACC=RGBColor(0xC8,0x56,0x1B)
BLUE=RGBColor(0x2F,0x5F,0x96); MUTED=RGBColor(0x55,0x60,0x7A); PEACH=RGBColor(0xF3,0xB4,0x8A)
WHITE=RGBColor(0xFF,0xFF,0xFF); LINE=RGBColor(0xD9,0xD4,0xC8); PICK=RGBColor(0xFB,0xE3,0xD3)
HEAD="Space Grotesk"; BODY="Inter"
px=lambda v: Emu(int(v*6350))  # 1920px canvas -> 13.333in

prs=Presentation(); prs.slide_width=px(1920); prs.slide_height=px(1080)
blank=prs.slide_layouts[6]

def bg(s):
    f=s.background.fill; f.solid(); f.fore_color.rgb=PAPER

def text(s,x,y,w,h,runs,size=24,color=INK,font=BODY,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,space=10):
    tb=s.shapes.add_textbox(px(x),px(y),px(w),px(h)); tf=tb.text_frame; tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=anchor
    paras=runs if isinstance(runs,list) else [runs]
    for i,p in enumerate(paras):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        para.alignment=align; para.space_after=Pt(space)
        segs=p if isinstance(p,tuple) else ((p,bold),)
        if isinstance(p,tuple) and isinstance(p[0],str): segs=(p,)
        for seg in segs:
            t,b=seg
            r=para.add_run(); r.text=t; r.font.size=Pt(size*0.5); r.font.name=font; r.font.bold=b; r.font.color.rgb=color
    return tb

def box(s,x,y,w,h,fill,line=None,rounded=True):
    sh=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,px(x),px(y),px(w),px(h))
    if rounded: sh.adjustments[0]=0.05
    sh.fill.solid(); sh.fill.fore_color.rgb=fill
    if line: sh.line.color.rgb=line; sh.line.width=Pt(1.5)
    else: sh.line.fill.background()
    sh.shadow.inherit=False
    return sh

def header(s,kicker,title):
    bg(s)
    text(s,112,92,1696,40,kicker.upper(),size=24,color=ACC,font=HEAD,bold=True)
    text(s,112,140,1696,140,title,size=54,font=HEAD,bold=True)

def foot(s,t): text(s,112,960,1696,70,t,size=20,color=MUTED)

# ---------- Slide 1
s=prs.slides.add_slide(blank)
header(s,"1 · Segment","Focus on first-job salaried earners: not the largest segment, the biggest prize")
rows=[("New-investor segment","Share","Lift in 30-day repeat","Monthly amount","Extra inflow / cohort"),
("College students","15%","+8 pp","₹500","₹2.2 Cr"),
("First-job salaried (22–28)","30%","+15 pp","₹3,000","₹48.6 Cr"),
("Tier-2/3 first-timers 28+","40%","+10 pp","₹1,500","₹21.6 Cr"),
("Gig / self-employed","15%","+6 pp","₹1,000","₹3.2 Cr")]
tbl=s.shapes.add_table(5,5,px(112),px(320),px(1030),px(360)).table
widths=[330,120,210,180,190]
for i,w in enumerate(widths): tbl.columns[i].width=px(w)
for r,row in enumerate(rows):
    for c,v in enumerate(row):
        cell=tbl.cell(r,c); cell.text=v
        cell.fill.solid(); cell.fill.fore_color.rgb = PICK if r==2 else (PAPER if r else PAPER)
        p=cell.text_frame.paragraphs[0]; p.alignment=PP_ALIGN.LEFT if c==0 else PP_ALIGN.RIGHT
        f=p.runs[0].font; f.size=Pt(12 if r else 11); f.name=BODY; f.bold=(r==0 or r==2); f.color.rgb=MUTED if r==0 else INK
        cell.margin_left=cell.margin_right=px(12)
text(s,112,710,1030,90,"Impact = new investors × lift in 30-day repeat × 12 × monthly amount. Even at half the lift, first-jobbers add ₹24.3 Cr per cohort, more than tier-2/3 at full lift.",size=22,color=MUTED)
box(s,1174,320,634,600,INK)
text(s,1206,348,570,40,"Why this segment",size=30,color=PEACH,font=HEAD,bold=True)
text(s,1206,400,570,100,"~₹583 Cr",size=84,color=PEACH,font=HEAD,bold=True)
text(s,1206,510,570,400,["extra annual inflow across 12 monthly cohorts (vs ~₹259 Cr for tier-2/3)",
 "• A salary every month: they can reinvest, so the gap is behaviour, which a product can change",
 "• Highest ticket and longest lifetime",
 "• 56 of every 100 new investors in 2025 were under 30 [R6]"],size=23,color=PAPER)
foot(s,"Base ≈ 3 lakh new Groww investors/month: NSE investor growth [R4, R5] × Groww's 26% NSE share [R1]. Splits, repeat rates and lifts are my estimates. Sources: see references.")

# ---------- Slide 2
s=prs.slides.add_slide(blank)
header(s,"2 · What we learned · pilot survey, n = 9","People hesitate over \"what next?\", not because they forget")
tiles=[("3 of 9","did not invest again within 30 days (6 did: 3 by SIP, 3 manually)"),
("4 of 9","started because family told them; none because of a reel or finfluencer"),
("0 of 9","said SIP or autopay set-up failed; only 1 said \"I forgot\"")]
for i,(n,t) in enumerate(tiles):
    x=112+i*576
    box(s,x,250,544,210,INK)
    text(s,x+28,268,490,90,n,size=76,color=PEACH,font=HEAD,bold=True)
    text(s,x+28,370,490,80,t,size=24,color=PAPER)
cols=[("Pain points & blockers",["\"Not sure what to invest in next\" and \"might need the money soon\" were the top hesitations (2 of 9 each)",
  "The 3 who stopped each gave a different reason: \"already started, no rush\", \"low returns\", \"other\"",
  "Low returns left one of them at 1 out of 5 for investing again"],10),
 ("Hypotheses: what held up",["✅ H4 Don't know what next: 2 of 9","✅ H5 Might need the money: 2 of 9","⚠️ H2 Early losses: 1 of 3 stoppers",
  "⚠️ H3 \"Already started\": 1 of 3 stoppers","❌ H1 Forgot, no reminder: 1 of 9","❌ H6 SIP set-up failed: 0 of 9",
  "❌ H7 PF already covers me: 0 of 9","❓ H8 Trigger faded: not testable"],3),
 ("What surprised us",["Family, not finfluencers, is the main trigger (4 of 9 vs 0)","Stoppers weren't small investors: 2 of 3 started with ₹5,000+",
  "Repeaters are far more sure of investing again: 4.0 vs 2.7 out of 5"],10)]
for i,(h,lines,sp) in enumerate(cols):
    x=112+i*576
    box(s,x,490,544,6,BLUE,rounded=False)
    text(s,x,510,544,40,h,size=28,font=HEAD,bold=True)
    text(s,x,560,544,380,lines,size=24,space=sp)
foot(s,"Pilot survey, 9 anonymous responses; only 1 fits the 22–28, ≤ 3-year segment (7 of 9 have worked 3+ years). No skip logic, so all 9 answered the \"reasons\" question. Interviews pending.")

# ---------- Slide 3
s=prs.slides.add_slide(blank)
header(s,"3 · Problem Framing Canvas · early read","The real problem: after the first buy, there's no clear, safe next step")
cards=[("Look inward",[(("Problem: ",True),("3 of 9 pilot respondents didn't invest again within 30 days; hesitation was about \"what next\" and needing the money, not lack of income.",False)),
  (("How we're part of it: ",True),("after the first purchase, choosing the next investment is left entirely to the user.",False)),
  (("Our bias: ",True),("we expected forgetting and set-up friction (H1, H6); the pilot didn't support either.",False))]),
 ("Look outward",[(("Who has it: ",True),("new investors without a plan for the next step, often started by family.",False)),
  (("Who doesn't: ",True),("SIP starters (3 of 9): the next step was decided once, and all began with ₹5,000+.",False)),
  (("Left out: ",True),("people who saw early losses and lost confidence.",False)),
  (("Who benefits: ",True),("the user (habit), Groww (engaged users, cross-sell).",False))]),
 ("Reframe",[(("Stated another way: ",True),("new investors stop when the next step feels unclear or risky to their cash needs, not because they forget.",False)),
  (("Why it matters: ",True),("~₹48.6 Cr extra inflow per monthly cohort at +15 pp (≈ ₹583 Cr a year).",False))])]
for i,(h,paras) in enumerate(cards):
    x=112+i*576
    box(s,x,310,544,480,WHITE,line=LINE)
    text(s,x+28,334,490,40,h,size=30,font=HEAD,bold=True)
    text(s,x+28,388,490,390,paras,size=25,space=10)
box(s,112,820,1696,120,ACC)
text(s,140,820,1640,120,"How might we make the next step after a first investment obvious, and safe for money they may need, within their next pay cycle?",size=28,color=RGBColor(0xFF,0xF8,0xF2),font=HEAD,bold=True,anchor=MSO_ANCHOR.MIDDLE)

prs.save(sys.argv[1])
