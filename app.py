import streamlit as st

st.set_page_config(
    page_title="CateringOS Pro",
    page_icon="🍽️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700;800;900&display=swap');

:root {
  --bg: #05070b;
  --surface: rgba(13, 18, 27, .92);
  --surface-2: rgba(18, 25, 37, .92);
  --stroke: rgba(255,255,255,.095);
  --stroke-strong: rgba(255,255,255,.14);
  --text: #f6f7fb;
  --muted: #9aa5b5;
  --gold: #d9a441;
  --green: #52d273;
  --red: #ff5f6d;
  --blue: #5f8dff;
  --purple: #a96dff;
}

html, body, [class*="css"] {
  direction: rtl;
  text-align: right;
  font-family: 'Heebo', sans-serif !important;
}

.stApp {
  background:
    radial-gradient(circle at 95% 0%, rgba(217,164,65,.16), transparent 27%),
    radial-gradient(circle at 3% 18%, rgba(169,109,255,.13), transparent 30%),
    radial-gradient(circle at 50% 110%, rgba(82,210,115,.08), transparent 33%),
    var(--bg);
  color: var(--text);
}

.block-container {
  max-width: 444px !important;
  padding: 10px 12px 156px 12px !important;
}

section[data-testid="stSidebar"],
[data-testid="collapsedControl"],
#MainMenu, footer, header {
  display:none !important;
  visibility:hidden !important;
}

h1,h2,h3,p { margin-top:0; }

.app-top {
  position: sticky;
  top: 0;
  z-index: 99;
  margin: -10px -12px 10px -12px;
  padding: 11px 12px 11px;
  background: linear-gradient(180deg, rgba(5,7,11,.98), rgba(5,7,11,.83), rgba(5,7,11,.08));
  backdrop-filter: blur(18px);
}
.top-row {
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
}
.logo-wrap { text-align:center; line-height:1; }
.logo { font-size:22px; letter-spacing:2.6px; font-weight:650; white-space:nowrap; }
.logo .gold { color:var(--gold); }
.pro { color:var(--gold); letter-spacing:4.8px; font-size:10px; margin-top:6px; }
.icon-btn, .ai-state {
  height:42px;
  min-width:44px;
  border-radius:15px;
  border:1px solid var(--stroke);
  background:rgba(13,18,27,.84);
  display:flex;
  align-items:center;
  justify-content:center;
  box-shadow: inset 0 1px 0 rgba(255,255,255,.05);
}
.ai-state { padding:0 11px; color:#e7ebf2; font-size:12.5px; font-weight:700; white-space:nowrap; }
.dot { display:inline-block; width:8px; height:8px; border-radius:99px; background:var(--green); margin-left:6px; box-shadow:0 0 15px rgba(82,210,115,.9); }

.screen-head { margin: 6px 0 12px; }
.eyebrow {
  display:inline-flex;
  align-items:center;
  gap:6px;
  color:var(--gold);
  background:rgba(217,164,65,.095);
  border:1px solid rgba(217,164,65,.22);
  border-radius:999px;
  padding:7px 11px;
  font-weight:800;
  font-size:12px;
  margin-bottom:9px;
}
.screen-title { font-size:32px; line-height:1.06; letter-spacing:-.7px; font-weight:900; margin:0 0 7px; }
.screen-subtitle { color:var(--muted); font-size:14.3px; line-height:1.45; }

.card, .priority-card, .item-card, .compact-card {
  background:
    linear-gradient(180deg, rgba(255,255,255,.045), rgba(255,255,255,.016)),
    var(--surface);
  border:1px solid var(--stroke);
  border-radius:22px;
  padding:14px;
  margin-bottom:11px;
  box-shadow:0 18px 36px rgba(0,0,0,.28), inset 0 1px 0 rgba(255,255,255,.045);
}

.priority-card {
  background:
    radial-gradient(circle at 10% 0%, rgba(217,164,65,.16), transparent 38%),
    linear-gradient(180deg, rgba(255,255,255,.055), rgba(255,255,255,.018)),
    rgba(13,18,27,.96);
  border-color:rgba(217,164,65,.24);
}

.section-title { font-size:19px; font-weight:900; margin:0 0 9px; }
.row { display:flex; align-items:flex-start; justify-content:space-between; gap:11px; }
.row-center { display:flex; align-items:center; justify-content:space-between; gap:10px; }
.sub { color:var(--muted); font-size:12.8px; line-height:1.45; }
.small { font-size:11.8px; color:var(--muted); }

.status-line {
  display:flex;
  gap:7px;
  overflow-x:auto;
  padding:2px 0 10px;
}
.status-pill, .chip {
  white-space:nowrap;
  padding:7px 10px;
  border-radius:999px;
  background:rgba(255,255,255,.035);
  border:1px solid rgba(255,255,255,.08);
  color:#dde3ec;
  font-size:12.2px;
  font-weight:800;
}
.status-pill strong { color:#fff; margin-left:3px; }
.chip.active { color:var(--gold); border-color:rgba(217,164,65,.28); background:rgba(217,164,65,.08); }

.badge {
  display:inline-flex;
  align-items:center;
  gap:5px;
  padding:5px 9px;
  border-radius:999px;
  font-size:11.5px;
  font-weight:850;
  border:1px solid rgba(255,255,255,.12);
}
.badge.red { color:#ff9099; background:rgba(255,95,109,.11); border-color:rgba(255,95,109,.23); }
.badge.gold { color:#ffd27d; background:rgba(217,164,65,.12); border-color:rgba(217,164,65,.24); }
.badge.green { color:#7be896; background:rgba(82,210,115,.11); border-color:rgba(82,210,115,.22); }
.badge.blue { color:#8fabff; background:rgba(95,141,255,.11); border-color:rgba(95,141,255,.22); }
.badge.purple { color:#c7a2ff; background:rgba(169,109,255,.11); border-color:rgba(169,109,255,.22); }

.value { font-size:31px; line-height:1; font-weight:900; color:var(--gold); text-shadow:0 0 24px rgba(217,164,65,.16); }
.value.green { color:var(--green); }
.value.red { color:var(--red); }
.value.blue { color:var(--blue); }
.value.purple { color:var(--purple); }

.summary-grid { display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-bottom:11px; }
.summary-tile {
  background:rgba(255,255,255,.032);
  border:1px solid rgba(255,255,255,.072);
  border-radius:17px;
  padding:11px;
  min-height:78px;
}
.summary-title { color:#e7ebf1; font-size:12.8px; font-weight:850; }
.summary-num { font-size:25px; font-weight:900; line-height:1; margin-top:7px; }

.info-box, .ai-box, .warn-box, .danger-box {
  margin-top:9px;
  padding:11px 12px;
  border-radius:16px;
  font-size:13.5px;
  line-height:1.45;
}
.info-box { background:rgba(95,141,255,.075); border:1px solid rgba(95,141,255,.20); color:#dce6ff; }
.ai-box { background:rgba(82,210,115,.085); border:1px solid rgba(82,210,115,.25); color:#e3ffeb; }
.warn-box { background:rgba(217,164,65,.08); border:1px solid rgba(217,164,65,.23); color:#ffe7b1; }
.danger-box { background:rgba(255,95,109,.08); border:1px solid rgba(255,95,109,.23); color:#ffc3c8; }

.label { color:var(--muted); font-size:12px; font-weight:800; margin:9px 0 4px; }
.field {
  border:1px solid rgba(255,255,255,.075);
  border-radius:14px;
  background:rgba(255,255,255,.025);
  padding:10px 11px;
  font-weight:800;
  color:#fff;
  font-size:14px;
}

.actions { display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:10px; }
.action {
  border:1px solid rgba(255,255,255,.10);
  background:rgba(255,255,255,.035);
  border-radius:14px;
  padding:10px 8px;
  text-align:center;
  font-weight:850;
  font-size:13.4px;
}
.action.primary { background:linear-gradient(180deg, rgba(82,210,115,.22), rgba(82,210,115,.12)); border-color:rgba(82,210,115,.34); color:#eaffef; }
.action.gold { background:linear-gradient(180deg, rgba(217,164,65,.20), rgba(217,164,65,.10)); border-color:rgba(217,164,65,.32); color:#ffe7b1; }

.task {
  display:flex;
  align-items:center;
  gap:10px;
  padding:10.5px 0;
  border-bottom:1px solid rgba(255,255,255,.062);
}
.task:last-child { border-bottom:none; }
.ico {
  width:40px; height:40px; border-radius:14px;
  display:flex; align-items:center; justify-content:center;
  flex:0 0 40px; font-size:18px;
}
.ico.red { background:rgba(255,95,109,.14); color:var(--red); }
.ico.green { background:rgba(82,210,115,.14); color:var(--green); }
.ico.gold { background:rgba(217,164,65,.15); color:var(--gold); }
.ico.blue { background:rgba(95,141,255,.14); color:var(--blue); }
.ico.purple { background:rgba(169,109,255,.14); color:var(--purple); }
.task-title { font-size:14.7px; font-weight:850; }
.task-sub { color:var(--muted); font-size:12.4px; margin-top:2px; }
.arrow { margin-right:auto; color:var(--muted); font-size:21px; }

.lead-card {
  border-right:4px solid var(--gold);
}
.lead-card.redline { border-right-color:var(--red); }
.lead-card.greenline { border-right-color:var(--green); }
.lead-card.blueline { border-right-color:var(--blue); }

.progress {
  display:grid;
  grid-template-columns:repeat(5, 1fr);
  gap:5px;
  margin-top:10px;
}
.step {
  font-size:10.5px;
  text-align:center;
  color:var(--muted);
  border-radius:999px;
  padding:6px 2px;
  background:rgba(255,255,255,.035);
  border:1px solid rgba(255,255,255,.07);
}
.step.done { color:var(--green); border-color:rgba(82,210,115,.25); }
.step.active { color:var(--gold); border-color:rgba(217,164,65,.34); background:rgba(217,164,65,.075); }

.chat-client, .chat-ai {
  padding:10.5px 11px;
  border-radius:16px;
  margin:7px 0;
  font-size:13.7px;
  line-height:1.45;
}
.chat-client { background:rgba(255,255,255,.066); border-bottom-left-radius:6px; }
.chat-ai { background:rgba(22,120,62,.32); border-bottom-right-radius:6px; }

.product-card { padding:13px; }
.product-status {
  font-size:11.8px; padding:5px 9px; border-radius:999px; font-weight:850;
}
.missing { background:rgba(255,95,109,.13); color:#ff9099; }
.ordered { background:rgba(217,164,65,.13); color:#ffd27d; }
.bought { background:rgba(82,210,115,.13); color:#7be896; }
.check { background:rgba(95,141,255,.13); color:#8fabff; }

.quick-actions {
  display:grid;
  grid-template-columns:repeat(4, 1fr);
  gap:7px;
  margin:8px 0 11px;
}
.quick {
  background:rgba(255,255,255,.035);
  border:1px solid rgba(255,255,255,.08);
  border-radius:15px;
  padding:9px 5px;
  text-align:center;
  min-height:58px;
}
.quick-icon { font-size:17px; display:block; margin-bottom:5px; }
.quick-label { color:#dce1ea; font-size:11.3px; font-weight:800; }

.nav-card {
  position: sticky;
  bottom: 82px;
  z-index: 60;
  background:rgba(5,7,11,.965);
  border:1px solid rgba(255,255,255,.11);
  border-radius:22px;
  padding:9px;
  margin-top:18px;
  box-shadow:0 16px 38px rgba(0,0,0,.42);
  backdrop-filter:blur(16px);
}
.nav-title { color:var(--muted); font-size:11.8px; text-align:center; margin-bottom:7px; }
.stButton > button {
  width:100%;
  border-radius:15px;
  height:43px;
  font-weight:850;
  background:rgba(13,18,27,.95);
  color:var(--text);
  border:1px solid rgba(255,255,255,.10);
}
textarea, input { direction:rtl !important; }
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "בית"

def set_page(p):
    st.session_state.page = p

def top():
    st.markdown("""
    <div class="app-top">
      <div class="top-row">
        <div class="ai-state"><span class="dot"></span>AI פעיל</div>
        <div class="logo-wrap">
          <div class="logo">CATERING<span class="gold">OS</span></div>
          <div class="pro">PRO</div>
        </div>
        <div class="icon-btn">☰</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

def head(eyebrow, title, subtitle):
    top()
    st.markdown(f"""
    <div class="screen-head">
      <div class="eyebrow">{eyebrow}</div>
      <div class="screen-title">{title}</div>
      <div class="screen-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

def nav():
    st.markdown('<div class="nav-card"><div class="nav-title">ניווט</div>', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    with c1: st.button("בית", on_click=set_page, args=("בית",), key="nav_home")
    with c2: st.button("לידים", on_click=set_page, args=("לידים",), key="nav_leads")
    with c3: st.button("ליד", on_click=set_page, args=("ליד בודד",), key="nav_lead")
    c4,c5,c6 = st.columns(3)
    with c4: st.button("AI", on_click=set_page, args=("AI WhatsApp",), key="nav_ai")
    with c5: st.button("הצעה", on_click=set_page, args=("הצעת מחיר",), key="nav_quote")
    with c6: st.button("עוד", on_click=set_page, args=("עוד",), key="nav_more")
    st.markdown('</div>', unsafe_allow_html=True)

def home():
    head("היום בעסק", "בוקר טוב, דני", "3 דברים דורשים טיפול היום.")
    st.markdown("""
    <div class="priority-card">
      <div class="row-center">
        <div>
          <span class="badge red">דורש טיפול עכשיו</span>
          <h2 style="margin:8px 0 3px">מור ביטון — חינה</h2>
          <div class="sub">150 אורחים · 31.05 · ממתינה לתשובה</div>
        </div>
        <div class="value">₪8.4K</div>
      </div>
      <div class="label">למה זה חשוב</div>
      <div class="field">לקוחה חמה + אירוע קרוב + חשש שלא טופל</div>
      <div class="label">המלצת AI</div>
      <div class="ai-box">שלח הודעת ביטחון, שאל מה כלול בהצעה שקיבלה, ואז הכן הצעה מסודרת.</div>
      <div class="actions">
        <div class="action primary">התחל מכירה</div>
        <div class="action gold">פתח ליד</div>
      </div>
    </div>
    <div class="status-line">
      <div class="status-pill"><strong>₪32.6K</strong> פתוח</div>
      <div class="status-pill"><strong>8</strong> לידים חמים</div>
      <div class="status-pill"><strong>7</strong> אירועים</div>
      <div class="status-pill"><strong>4</strong> קניות חסרות</div>
    </div>
    <div class="card">
      <div class="section-title">AI סידר לך את היום</div>
      <div class="task"><div class="ico red">1</div><div><div class="task-title">חזור למור ביטון</div><div class="task-sub">סיכוי סגירה גבוה, מחכה 18 דקות</div></div><div class="arrow">›</div></div>
      <div class="task"><div class="ico gold">2</div><div><div class="task-title">אשר הצעת מחיר</div><div class="task-sub">טיוטה מוכנה, לא נשלחה</div></div><div class="arrow">›</div></div>
      <div class="task"><div class="ico green">3</div><div><div class="task-title">בדוק קניות חסרות</div><div class="task-sub">3 מוצרים לפני אירוע קרוב</div></div><div class="arrow">›</div></div>
      <div class="actions"><div class="action primary">בצע לפי הסדר</div><div class="action">פתח משימות</div></div>
    </div>
    <div class="quick-actions">
      <div class="quick"><span class="quick-icon">＋</span><span class="quick-label">ליד</span></div>
      <div class="quick"><span class="quick-icon">₪</span><span class="quick-label">הצעה</span></div>
      <div class="quick"><span class="quick-icon">📅</span><span class="quick-label">אירוע</span></div>
      <div class="quick"><span class="quick-icon">🛒</span><span class="quick-label">קניות</span></div>
    </div>
    """, unsafe_allow_html=True)

def leads():
    head("לידים", "דורש טיפול", "ממויין לפי דחיפות, תאריך ושווי הזדמנות.")
    st.markdown("""
    <div class="status-line">
      <div class="status-pill"><strong>4</strong> ממתינים</div>
      <div class="status-pill"><strong>2</strong> חמים</div>
      <div class="status-pill"><strong>3</strong> דחופים</div>
    </div>
    """, unsafe_allow_html=True)
    leads_data = [
        ("redline","red","דחוף היום","מור ביטון — חינה","₪8.4K · 150 אורחים · 31.05","פחד שלא יהיה מספיק אוכל","לאבחן לפני מחיר ולשלוח הודעת ביטחון"),
        ("","gold","חם","דניאל כהן — בר מצווה","₪14.2K · 220 אורחים · 22.06","קיבל הצעה זולה יותר","להסביר ערך, אחריות ושקט"),
        ("greenline","green","חדש","יעל שטיינר — אירוע חברה","₪5.6K · 80 אורחים · 05.06","צריכה סדר ומינימום התעסקות","לשלוח שאלות אבחון קצרות"),
        ("blueline","blue","ממתין","רועי לוי — שבת חתן","₪7.8K · 120 אורחים · 14.07","לא ענה להודעה","פולואפ רגוע בלי לחץ"),
    ]
    for line,color,status,title,details,pain,next_step in leads_data:
        st.markdown(f"""
        <div class="card lead-card {line}">
          <span class="badge {color}">{status}</span>
          <h2 style="margin:8px 0 3px">{title}</h2>
          <div class="sub">{details}</div>
          <div class="label">כאב לקוח</div>
          <div class="field">{pain}</div>
          <div class="label">הצעד הבא</div>
          <div class="ai-box">{next_step}</div>
          <div class="actions"><div class="action primary">פתח ליד</div><div class="action">WhatsApp</div></div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('<div class="status-line"><div class="chip active">הכל</div><div class="chip">דחוף</div><div class="chip">חם</div><div class="chip">אירוע קרוב</div><div class="chip">ממתין</div></div>', unsafe_allow_html=True)

def single_lead():
    head("כרטיס לקוח", "מור ביטון", "פרטי הפנייה, סטטוס והפעולה הבאה.")
    st.markdown("""
    <div class="priority-card">
      <span class="badge red">חם מאוד</span>
      <h2 style="margin:8px 0 3px">כרטיס פנייה</h2>
      <div class="task"><div class="ico green">👤</div><div><div class="task-title">מור ביטון</div><div class="task-sub">מקור: WhatsApp · 050-123-4567</div></div></div>
      <div class="task"><div class="ico gold">🎉</div><div><div class="task-title">חינה — 150 אורחים</div><div class="task-sub">31.05 · 19:00 · פתח תקווה</div></div></div>
      <div class="progress"><div class="step done">נכנס</div><div class="step done">אובחן</div><div class="step active">הצעה</div><div class="step">אישור</div><div class="step">אירוע</div></div>
    </div>
    <div class="summary-grid">
      <div class="summary-tile"><div class="summary-title">רמת חום</div><div class="summary-num" style="color:var(--gold)">92</div></div>
      <div class="summary-tile"><div class="summary-title">שווי</div><div class="summary-num" style="color:var(--green)">₪8.4K</div></div>
      <div class="summary-tile"><div class="summary-title">סיכוי סגירה</div><div class="summary-num" style="color:var(--blue)">72%</div></div>
      <div class="summary-tile"><div class="summary-title">מחכה</div><div class="summary-num" style="color:var(--red)">18ד׳</div></div>
    </div>
    <div class="card">
      <div class="section-title">הפעולה הבאה</div>
      <div class="ai-box">לא לשלוח מחיר עדיין. לשאול מה כלול בהצעה שקיבלה, ואז לבנות הצעה סביב שקט ואחריות.</div>
      <div class="actions"><div class="action primary">שלח שאלת אבחון</div><div class="action">צור הצעה</div></div>
    </div>
    <div class="card">
      <div class="section-title">מה ה־AI הבין</div>
      <div class="task"><div class="ico red">♡</div><div><div class="task-title">כאב מרכזי</div><div class="task-sub">פחד שלא יהיה מספיק אוכל ונראות לא מכובדת</div></div></div>
      <div class="task"><div class="ico gold">★</div><div><div class="task-title">מה חשוב לה</div><div class="task-sub">שפע, סדר, הגעה בזמן, בלי התעסקות</div></div></div>
      <div class="task"><div class="ico blue">?</div><div><div class="task-title">מה חסר</div><div class="task-sub">מה כלול בהצעה המתחרה</div></div></div>
    </div>
    """, unsafe_allow_html=True)

def ai_page():
    head("AI WhatsApp", "שיחה לאישור", "ה־AI מאבחן, מסדר ומכין תשובה. אתה מאשר.")
    st.markdown("""
    <div class="priority-card">
      <div class="row-center">
        <div>
          <span class="badge gold">ממתין לאישור</span>
          <h2 style="margin:8px 0 3px">מור ביטון</h2>
          <div class="sub">חינה · 150 אורחים · 31.05</div>
        </div>
        <div class="ico purple">AI</div>
      </div>
      <div class="warn-box">לא נשלח מחיר. לא נשלח תפריט. ממתין לאישור שלך.</div>
    </div>
    <div class="card">
      <div class="section-title">אבחון מכירה</div>
      <div class="task"><div class="ico green">✓</div><div><div class="task-title">נאסף</div><div class="task-sub">חינה, 150 איש, פתח תקווה, ערב</div></div></div>
      <div class="task"><div class="ico red">♡</div><div><div class="task-title">כאב</div><div class="task-sub">חוששת מחוסר אוכל ונראות לא מכובדת</div></div></div>
      <div class="task"><div class="ico blue">?</div><div><div class="task-title">חסר</div><div class="task-sub">מה כלול בהצעה שקיבלה</div></div></div>
    </div>
    <div class="card">
      <div class="section-title">המלצת AI</div>
      <div class="ai-box">להרגיע, להדגיש שפע וסדר, ולשאול מה כלול בהצעה הקודמת.</div>
    </div>
    """, unsafe_allow_html=True)
    st.text_area("תשובה מוכנה לאישור", "מור, מעולה שהדגשת את זה 🙏 אצלנו הדגש הוא לא רק האוכל עצמו, אלא שהכול מגיע מסודר, בזמן, בשפע ועם אחריות — כדי שאת לא תתעסקי ביום האירוע. כדי לדייק לך הצעה מסודרת, אשמח להבין מה היה כלול בהצעה שקיבלת.", height=130)
    c1,c2,c3 = st.columns(3)
    with c1: st.button("אשר")
    with c2: st.button("ערוך")
    with c3: st.button("ניסוח")
    st.markdown("""
    <div class="card">
      <div class="section-title">שיחה אחרונה</div>
      <div class="chat-client">אפשר לקבל תפריט ומחיר?</div>
      <div class="chat-ai">בשמחה 🙏 קודם אדייק כמה פרטים כדי להתאים הצעה.</div>
      <div class="chat-client">חשוב לי שלא יחסר אוכל ושזה ייראה מכובד.</div>
    </div>
    """, unsafe_allow_html=True)

def quote():
    head("הצעת מחיר", "ממתינה לאישור", "ה־AI מכין. בעל העסק שולח.")
    st.markdown("""
    <div class="priority-card">
      <span class="badge gold">טיוטה מוכנה</span>
      <h2 style="margin:8px 0 3px">חינה משפחת ביטון</h2>
      <div class="sub">150 אורחים · 31.05 · 19:00 · פתח תקווה</div>
      <div class="warn-box">לא נשלחה ללקוח. נדרש אישור שלך.</div>
    </div>
    <div class="card">
      <div class="section-title">סיכום כספי</div>
      <div class="summary-grid">
        <div class="summary-tile"><div class="summary-title">מחיר ללקוח</div><div class="summary-num" style="color:var(--gold)">₪8.4K</div></div>
        <div class="summary-tile"><div class="summary-title">עלות קניות</div><div class="summary-num" style="color:var(--purple)">₪2.45K</div></div>
        <div class="summary-tile"><div class="summary-title">רווח משוער</div><div class="summary-num" style="color:var(--green)">₪5.95K</div></div>
        <div class="summary-tile"><div class="summary-title">רווחיות</div><div class="summary-num" style="color:var(--blue)">56%</div></div>
      </div>
    </div>
    <div class="card">
      <div class="section-title">מה הלקוח באמת קונה</div>
      <div class="task"><div class="ico green">✓</div><div><div class="task-title">שקט ואפס התעסקות</div><div class="task-sub">הכול מגיע מסודר ובזמן</div></div></div>
      <div class="task"><div class="ico gold">★</div><div><div class="task-title">שפע ונראות מכובדת</div><div class="task-sub">מוריד פחד מחוסר אוכל</div></div></div>
      <div class="task"><div class="ico blue">🍽</div><div><div class="task-title">תפריט חינה פרימיום</div><div class="task-sub">מותאם ל־150 אורחים</div></div></div>
    </div>
    <div class="actions"><div class="action primary">אשר ושלח WhatsApp</div><div class="action">ערוך מחיר</div><div class="action">צור PDF</div><div class="action">שמור טיוטה</div></div>
    """, unsafe_allow_html=True)

def events():
    head("אירועים", "החודש שלך", "מה קרוב, מה מוכן ומה דורש טיפול.")
    st.markdown("""
    <div class="priority-card">
      <div class="row-center"><div><h2>מאי 2026</h2><div class="sub">22 אירועים · 6 דורשים טיפול</div></div><div class="value">₪86.4K</div></div>
    </div>
    <div class="status-line"><div class="chip active">השבוע</div><div class="chip">החודש</div><div class="chip">דורש טיפול</div><div class="chip">מוכן</div></div>
    """, unsafe_allow_html=True)
    for status_color, day, title, details, status in [
        ("red","12 במאי","משפחת ביטון — חינה","150 אורחים · 19:00 · פתח תקווה","קניות חסרות · הצעה אושרה"),
        ("green","18 במאי","משפחת כהן — בר מצווה","80 אורחים · 13:00 · בני ברק","מוכן לביצוע"),
        ("gold","24 במאי","אירוע חברה","120 אורחים · 20:00 · תל אביב","תשלום פתוח · דרוש טיפול"),
    ]:
        st.markdown(f"""
        <div class="card">
          <span class="badge {status_color}">{day}</span>
          <h2 style="margin:8px 0 3px">{title}</h2>
          <div class="sub">{details}</div>
          <div class="warn-box">{status}</div>
          <div class="actions"><div class="action primary">פתח אירוע</div><div class="action">טפל עכשיו</div></div>
        </div>
        """, unsafe_allow_html=True)

def shopping():
    head("קניות", "רשימת ביצוע", "מה חסר, כמה זה עולה ומה צריך לבדוק.")
    st.selectbox("בחר אירוע", ["חינה משפחת ביטון — 150 אורחים", "בר מצווה משפחת כהן — 220 אורחים"])
    st.markdown("""
    <div class="status-line">
      <div class="status-pill"><strong>₪2,450</strong> עלות</div>
      <div class="status-pill"><strong>3</strong> חוסרים</div>
      <div class="status-pill"><strong>8</strong> מוצרים</div>
    </div>
    <div class="warn-box">AI: מחיר העגבניות עלה ב־18%. כדאי לבדוק ספק נוסף לפני סגירה.</div>
    """, unsafe_allow_html=True)
    for status_cls, name, meta, total, status in [
        ("missing","אורז פרסי","12 ק״ג × ₪8.90","₪106.80","חסר"),
        ("missing","בצל יבש","10 ק״ג × ₪8.90","₪89.10","חסר"),
        ("check","חמוצים","8 ק״ג × ₪12.00","₪96.00","לבדיקה"),
        ("ordered","עגבניות","18 ק״ג × ₪7.50","₪135.00","הוזמן"),
        ("bought","שתייה 1.5L","30 יח׳ × ₪5.90","₪177.00","נקנה"),
    ]:
        st.markdown(f"""
        <div class="card product-card">
          <div class="row-center"><div><h3 style="margin:0 0 3px">{name}</h3><div class="sub">{meta}</div></div><span class="product-status {status_cls}">{status}</span></div>
          <div class="row-center" style="margin-top:9px"><b>{total}</b><div class="small">מחיר ניתן לעריכה ✎</div></div>
          <div class="actions"><div class="action primary">סמן הוזמן</div><div class="action">שנה מחיר</div></div>
        </div>
        """, unsafe_allow_html=True)

def menus():
    head("תפריטים", "ספרייה חכמה", "AI ממליץ. בעל העסק מאשר ושולט.")
    st.markdown("""
    <div class="status-line">
      <div class="status-pill"><strong>12</strong> פעילים</div>
      <div class="status-pill"><strong>3</strong> טיוטות</div>
      <div class="status-pill"><strong>52%</strong> רווח ממוצע</div>
    </div>
    <div class="status-line"><div class="chip active">הכל</div><div class="chip">חינה</div><div class="chip">שבת חתן</div><div class="chip">בר מצווה</div></div>
    """, unsafe_allow_html=True)
    for title, meta, price, profit, status in [
        ("חינה פרימיום","חינה · 100–250 אורחים","₪56","50%","פעיל"),
        ("שבת חתן","שבת חתן · 50–120 אורחים","₪65","52%","פעיל"),
        ("בר מצווה בסיס","בר מצווה · 80–220 אורחים","₪72","51%","טיוטה"),
    ]:
        st.markdown(f"""
        <div class="card">
          <span class="badge green">{status}</span>
          <h2 style="margin:8px 0 3px">{title}</h2>
          <div class="sub">{meta}</div>
          <div class="summary-grid" style="margin-top:10px">
            <div class="summary-tile"><div class="summary-title">מחיר לאורח</div><div class="summary-num" style="color:var(--gold)">{price}</div></div>
            <div class="summary-tile"><div class="summary-title">רווח</div><div class="summary-num" style="color:var(--green)">{profit}</div></div>
          </div>
          <div class="ai-box">AI רשאי להמליץ, לא לשנות מחיר או פריטים.</div>
          <div class="actions"><div class="action primary">פתח תפריט</div><div class="action">ערוך</div></div>
        </div>
        """, unsafe_allow_html=True)

def more():
    head("עוד", "כלים נוספים", "אירועים, קניות, תפריטים והגדרות.")
    st.button("אירועים", on_click=set_page, args=("אירועים",), key="m1")
    st.button("קניות", on_click=set_page, args=("קניות",), key="m2")
    st.button("תפריטים", on_click=set_page, args=("תפריטים",), key="m3")
    st.button("הגדרות AI", on_click=set_page, args=("הגדרות AI",), key="m4")
    st.button("פרופיל עסק", on_click=set_page, args=("פרופיל עסק",), key="m5")

def simple(title, subtitle, body):
    head("מערכת", title, subtitle)
    st.markdown(f'<div class="card">{body}</div>', unsafe_allow_html=True)

page = st.session_state.page
if page == "בית": home()
elif page == "לידים": leads()
elif page == "ליד בודד": single_lead()
elif page == "AI WhatsApp": ai_page()
elif page == "הצעת מחיר": quote()
elif page == "אירועים": events()
elif page == "קניות": shopping()
elif page == "תפריטים": menus()
elif page == "עוד": more()
elif page == "הגדרות AI":
    simple("הגדרות AI", "מה אוטומטי, מה דורש אישור ומה אסור.", """
      <div class="task"><div class="ico green">✓</div><div><div class="task-title">אוטומטי</div><div class="task-sub">אבחון, סיכום, פולואפ, פתיחת ליד, קניות</div></div></div>
      <div class="task"><div class="ico gold">!</div><div><div class="task-title">דורש אישור</div><div class="task-sub">הצעת מחיר, תפריט, התחייבות, בקשה מיוחדת</div></div></div>
      <div class="task"><div class="ico red">×</div><div><div class="task-title">אסור</div><div class="task-sub">להמציא מחיר, לסגור עסקה לבד, למחוק מידע</div></div></div>
    """)
elif page == "פרופיל עסק":
    simple("פרופיל עסק", "מקור האמת של ה־AI.", """
      <div class="task"><div class="ico gold">🖼</div><div><div class="task-title">לוגו / תמונת פרופיל</div><div class="task-sub">יופיע בהצעות ובצ׳אט</div></div></div>
      <div class="task"><div class="ico green">✓</div><div><div class="task-title">הבטחת שירות</div><div class="task-sub">שפע, סדר, הגעה בזמן, אפס התעסקות</div></div></div>
      <div class="task"><div class="ico blue">AI</div><div><div class="task-title">טון דיבור</div><div class="task-sub">מקצועי, רגוע, אישי, לא לוחץ</div></div></div>
    """)
else:
    home()

nav()
