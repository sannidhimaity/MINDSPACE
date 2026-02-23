import streamlit as st
import json
from datetime import datetime, date
from pathlib import Path

st.set_page_config(
    page_title="MindBloom – Your Mental Wellness Companion",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

is_logged_in = st.session_state.get("logged_in", False)

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {{
  --c1:#021024; --c2:#052659; --c3:#5483B3; --c4:#7DA0CA; --c5:#C1E8FF;
  --card-bg:rgba(5,38,89,0.45); --card-border:rgba(93,131,179,0.35);
  --radius:24px; --radius-sm:14px;
}}

html, body, [data-testid="stAppViewContainer"] {{
  background: linear-gradient(135deg,#021024 0%,#052659 45%,#0a3a7a 100%) !important;
  font-family: 'DM Sans', sans-serif;
  color: var(--c5);
}}

{"" if is_logged_in else """
[data-testid="stSidebar"],
[data-testid="collapsedControl"] {
  display: none !important;
  width: 0 !important;
  min-width: 0 !important;
}
"""}

{"" if not is_logged_in else """
[data-testid="stSidebar"] {
  display: block !important;
  visibility: visible !important;
  width: 260px !important;
  min-width: 260px !important;
  background: rgba(2,16,36,0.97) !important;
  border-right: 1px solid rgba(93,131,179,0.35) !important;
  backdrop-filter: blur(12px);
  transform: none !important;
}
[data-testid="collapsedControl"],
button[aria-label="Close sidebar"],
button[aria-label="Open sidebar"] {
  display: none !important;
}
"""}

[data-testid="stSidebar"] * {{ color: var(--c5) !important; }}
#MainMenu, footer, header {{ visibility: hidden; }}
.block-container {{ padding: 2rem 2rem 4rem 2rem !important; }}

.glass-card {{
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: var(--radius);
  padding: 28px 32px;
  backdrop-filter: blur(16px);
  margin-bottom: 20px;
  transition: transform .25s ease, box-shadow .25s ease;
  animation: fadeSlideIn .5s ease forwards;
}}
.glass-card:hover {{
  transform: translateY(-3px);
  box-shadow: 0 20px 60px rgba(0,0,0,.4), 0 0 40px rgba(93,131,179,.15);
}}
@keyframes fadeSlideIn {{
  from{{opacity:0;transform:translateY(24px)}} to{{opacity:1;transform:translateY(0)}}
}}

.stTextInput>div>div>input,
.stTextArea>div>div>textarea {{
  background: rgba(193,232,255,.07) !important;
  border: 1px solid rgba(93,131,179,0.5) !important;
  border-radius: 14px !important;
  color: var(--c5) !important;
  font-family: 'DM Sans',sans-serif !important;
  font-size: 15px !important;
  padding: 14px 18px !important;
  transition: border-color .2s, box-shadow .2s !important;
}}
.stTextInput>div>div>input:focus,
.stTextArea>div>div>textarea:focus {{
  border-color: #7DA0CA !important;
  box-shadow: 0 0 0 3px rgba(93,131,179,0.2) !important;
}}

.stButton>button {{
  background: linear-gradient(135deg,var(--c2),var(--c3)) !important;
  color: #fff !important; border: none !important;
  border-radius: 50px !important; padding: 12px 32px !important;
  font-family: 'DM Sans',sans-serif !important; font-weight:600 !important;
  font-size:15px !important; transition:all .25s !important;
  box-shadow:0 4px 20px rgba(93,131,179,.3) !important;
}}
.stButton>button:hover {{
  transform:translateY(-2px) !important;
  box-shadow:0 8px 30px rgba(93,131,179,.5) !important;
}}

[data-testid="stSidebar"] .stButton>button {{
  background: rgba(255,255,255,.04) !important;
  border: 1px solid rgba(93,131,179,.3) !important;
  border-radius: 12px !important;
  padding: 11px 16px !important;
  text-align: left !important;
  font-weight: 500 !important; font-size:15px !important;
  box-shadow: none !important; color:#C1E8FF !important;
  transform: none !important; margin-bottom:4px !important;
  width: 100% !important;
}}
[data-testid="stSidebar"] .stButton>button:hover {{
  background: rgba(93,131,179,.28) !important;
  border-color: #5483B3 !important;
  transform: none !important; box-shadow:none !important;
}}

.stTabs [data-baseweb="tab-list"] {{
  background: rgba(5,38,89,0.6);
  border-radius: 18px; padding: 5px;
  border: 1px solid rgba(93,131,179,0.3); gap: 4px;
}}
.stTabs [data-baseweb="tab"] {{
  color: var(--c4) !important; border-radius: 14px !important;
  padding: 10px 28px !important; font-size: 15px !important;
  font-weight: 500 !important; transition: all .2s !important;
}}
.stTabs [aria-selected="true"] {{
  background: linear-gradient(135deg,#052659,#5483B3) !important;
  color: #fff !important; box-shadow: 0 4px 16px rgba(84,131,179,.4) !important;
}}

[data-testid="metric-container"] {{
  background:var(--card-bg); border:1px solid var(--card-border);
  border-radius:var(--radius-sm); padding:16px 20px; backdrop-filter:blur(8px);
}}
[data-testid="metric-container"] label {{ color:var(--c4) !important; }}
[data-testid="metric-container"] [data-testid="stMetricValue"] {{ color:var(--c5) !important; font-size:2rem !important; }}

.stCheckbox label {{ color:var(--c5) !important; font-size:15px !important; }}
.stProgress>div>div>div {{ background:linear-gradient(90deg,var(--c3),var(--c4)) !important; border-radius:10px; }}
.stAlert {{ background:rgba(93,131,179,.2) !important; border:1px solid var(--c3) !important; border-radius:var(--radius-sm) !important; }}

::-webkit-scrollbar{{width:6px}} ::-webkit-scrollbar-track{{background:transparent}} ::-webkit-scrollbar-thumb{{background:var(--c3);border-radius:10px}}
h1,h2,h3 {{ font-family:'Playfair Display',serif; color:var(--c5); }}
h1 {{ font-size:2.6rem; }}

.deco-blob{{position:fixed;border-radius:50%;filter:blur(90px);opacity:.15;z-index:0;pointer-events:none}}
.blob1{{width:500px;height:500px;background:#5483B3;top:-150px;right:-100px}}
.blob2{{width:400px;height:400px;background:#7DA0CA;bottom:-100px;left:-100px}}
</style>
<div class='deco-blob blob1'></div>
<div class='deco-blob blob2'></div>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
for k,v in {"logged_in":False,"username":"","page":"login","users_db":{},"data":{}}.items():
    if k not in st.session_state:
        st.session_state[k] = v

DATA_FILE = Path("data/app_data.json")
DATA_FILE.parent.mkdir(exist_ok=True)

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE) as f:
            d=json.load(f)
            st.session_state.users_db=d.get("users_db",{})
            st.session_state.data=d.get("data",{})

def save_data():
    with open(DATA_FILE,"w") as f:
        json.dump({"users_db":st.session_state.users_db,"data":st.session_state.data},f,indent=2,default=str)

load_data()

def get_user_data(u):
    if u not in st.session_state.data:
        st.session_state.data[u]={"moods":{},"tasks":{},"journals":{}}
    return st.session_state.data[u]

def today_str(): return str(date.today())
def get_time_greeting():
    h=datetime.now().hour
    return "morning" if h<12 else ("afternoon" if h<17 else "evening")

MOODS = {
    "😊 Happy":    {"emoji":"😊","color":"#FFD93D","score":5},
    "😌 Calm":     {"emoji":"😌","color":"#7DA0CA","score":4},
    "😐 Neutral":  {"emoji":"😐","color":"#95A5A6","score":3},
    "😴 Lazy":     {"emoji":"😴","color":"#A29BFE","score":2},
    "😟 Anxious":  {"emoji":"😟","color":"#FDCB6E","score":2},
    "😢 Sad":      {"emoji":"😢","color":"#74B9FF","score":1},
    "😡 Angry":    {"emoji":"😡","color":"#FF7675","score":1},
    "🥰 Grateful": {"emoji":"🥰","color":"#FD79A8","score":5},
}
MOOD_TASKS = {
    "😊 Happy":    ["Call a friend to share your joy","Start that project you've been putting off","Go for a celebratory walk"],
    "😌 Calm":     ["Practice 10 min meditation","Read a chapter of your book","Tidy up your space mindfully"],
    "😐 Neutral":  ["Try a new hobby for 20 min","Take a 15-min walk outside","Write 3 things you're thankful for"],
    "😴 Lazy":     ["Drink a full glass of water","Do 5 min of gentle stretching","Write one small goal for tomorrow"],
    "😟 Anxious":  ["Try 4-7-8 breathing for 5 min","Write your worries on paper, then close the notebook","Watch something comforting"],
    "😢 Sad":      ["Give yourself a gentle hug 🤗","Listen to your comfort playlist","Text someone you trust"],
    "😡 Angry":    ["Take 10 deep breaths slowly","Write out your feelings (privately)","Do 10 jumping jacks to release energy"],
    "🥰 Grateful": ["Write a thank-you note to someone","Share a compliment with a stranger","Spend 10 min in nature"],
}

# ── LOGIN PAGE — simple, no scroll, no extra boxes ────────────────────────────
def page_login():
    # Vertically center everything
    st.markdown("<div style='height: 60px;'></div>", unsafe_allow_html=True)

    _, col, _ = st.columns([1, 1.2, 1])
    with col:
        # Title only — no flower, no tagline box
        st.markdown("""
        <div style='text-align:center; margin-bottom:32px;'>
          <h1 style='font-size:2.6rem; margin:0; letter-spacing:0.5px;'>MindBloom</h1>
          <p style='color:#7DA0CA; font-size:14px; margin-top:8px; letter-spacing:0.3px;'>
            Your mental wellness companion
          </p>
        </div>
        """, unsafe_allow_html=True)

        t1, t2 = st.tabs(["Sign In", "Register"])

        with t1:
            st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
            st.markdown("<p style='color:#7DA0CA;font-size:13px;margin:0 0 6px;font-weight:500;letter-spacing:0.5px;'>USERNAME</p>", unsafe_allow_html=True)
            user = st.text_input("user", placeholder="Enter your username", key="li_user", label_visibility="collapsed")

            st.markdown("<p style='color:#7DA0CA;font-size:13px;margin:14px 0 6px;font-weight:500;letter-spacing:0.5px;'>PASSWORD</p>", unsafe_allow_html=True)
            pwd = st.text_input("pass", type="password", placeholder="Enter your password", key="li_pass", label_visibility="collapsed")

            st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
            if st.button("Sign In →", key="login_btn", use_container_width=True):
                db = st.session_state.users_db
                if user in db and db[user]["password"] == pwd:
                    st.session_state.logged_in = True
                    st.session_state.username  = user
                    st.session_state.page      = "home"
                    st.balloons()
                    st.rerun()
                else:
                    st.error("Incorrect username or password.")

        with t2:
            st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
            st.markdown("<p style='color:#7DA0CA;font-size:13px;margin:0 0 6px;font-weight:500;letter-spacing:0.5px;'>USERNAME</p>", unsafe_allow_html=True)
            nu = st.text_input("u", placeholder="Choose a username", key="reg_user", label_visibility="collapsed")

            st.markdown("<p style='color:#7DA0CA;font-size:13px;margin:14px 0 6px;font-weight:500;letter-spacing:0.5px;'>MOBILE NUMBER</p>", unsafe_allow_html=True)
            nm = st.text_input("m", placeholder="+91 9999999999", key="reg_mob", label_visibility="collapsed")

            st.markdown("<p style='color:#7DA0CA;font-size:13px;margin:14px 0 6px;font-weight:500;letter-spacing:0.5px;'>PASSWORD</p>", unsafe_allow_html=True)
            np_ = st.text_input("p", type="password", placeholder="Create a password", key="reg_pass", label_visibility="collapsed")

            st.markdown("<p style='color:#7DA0CA;font-size:13px;margin:14px 0 6px;font-weight:500;letter-spacing:0.5px;'>CONFIRM PASSWORD</p>", unsafe_allow_html=True)
            cp = st.text_input("c", type="password", placeholder="Repeat your password", key="reg_conf", label_visibility="collapsed")

            st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
            if st.button("Create Account", key="reg_btn", use_container_width=True):
                if not nu or not np_:
                    st.error("Please fill in all fields.")
                elif np_ != cp:
                    st.error("Passwords don't match.")
                elif nu in st.session_state.users_db:
                    st.error("Username already taken.")
                else:
                    st.session_state.users_db[nu]={"password":np_,"mobile":nm,"created":str(date.today())}
                    save_data()
                    st.success("Account created! Switch to Sign In.")


# ── SIDEBAR NAV ───────────────────────────────────────────────────────────────
def sidebar_nav():
    with st.sidebar:
        st.markdown(f"""
        <div style='padding:28px 0 32px;text-align:center;'>
          <div style='font-size:3rem; filter:drop-shadow(0 0 16px rgba(193,232,255,0.3));'>🌸</div>
          <h2 style='margin:8px 0 2px;font-family:Playfair Display,serif;font-size:1.4rem;letter-spacing:0.5px;'>MindBloom</h2>
          <p style='color:#5483B3;font-size:13px;margin-top:4px;'>Hello, {st.session_state.username} 👋</p>
        </div>
        <div style='height:1px;background:linear-gradient(90deg,transparent,rgba(93,131,179,0.4),transparent);margin:0 16px 20px;'></div>
        """, unsafe_allow_html=True)

        pages = [
            ("🏠","Home","home"),
            ("😊","Mood Check-in","mood"),
            ("✅","Daily Tasks","tasks"),
            ("📊","Progress","progress"),
            ("📖","Journal","journal"),
            ("🤖","AI Therapist","therapist"),
        ]
        current=st.session_state.page

        for idx,(_,_,pg) in enumerate(pages):
            if pg==current:
                st.markdown(f"""
                <style>
                [data-testid="stSidebar"] .stButton:nth-of-type({idx+1})>button {{
                    background: linear-gradient(135deg,rgba(5,38,89,0.8),rgba(84,131,179,0.5)) !important;
                    border-color: rgba(125,160,202,0.7) !important;
                    font-weight: 600 !important;
                    color: #ffffff !important;
                    box-shadow: 0 4px 16px rgba(84,131,179,0.2) !important;
                }}
                </style>""", unsafe_allow_html=True)

        for emoji,label,pg in pages:
            if st.button(f"{emoji}  {label}", key=f"nav_{pg}", use_container_width=True):
                st.session_state.page=pg; st.rerun()

        st.markdown("<div style='height:1px;background:linear-gradient(90deg,transparent,rgba(93,131,179,0.3),transparent);margin:16px;'></div>", unsafe_allow_html=True)

        if st.button("🚪  Sign Out", key="signout", use_container_width=True):
            st.session_state.logged_in=False
            st.session_state.username=""
            st.session_state.page="login"
            st.rerun()


# ── HOME ──────────────────────────────────────────────────────────────────────
def page_home():
    u=st.session_state.username; udata=get_user_data(u); today=today_str()

    st.markdown(f"""
    <div class='glass-card' style='background:linear-gradient(135deg,rgba(5,38,89,0.7),rgba(93,131,179,0.3));'>
      <h1 style='margin:0;'>Good {get_time_greeting()}, {u}! 🌟</h1>
      <p style='color:#7DA0CA;margin-top:8px;font-size:1.1rem;'>Your mental wellness journey is blooming beautifully.</p>
    </div>""", unsafe_allow_html=True)

    c1,c2,c3=st.columns(3)
    today_mood=udata["moods"].get(today,{}).get("mood","—")
    tasks_today=udata["tasks"].get(today,[])
    completed=sum(1 for t in tasks_today if t.get("done"))
    with c1: st.metric("Today's Mood",     today_mood if today_mood!="—" else "Not set yet")
    with c2: st.metric("Tasks Done Today", f"{completed}/{len(tasks_today)}")
    with c3: st.metric("Journal Entries",  len(udata["journals"]))

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### 🌈 Quick Actions")
    q1,q2,q3=st.columns(3)
    with q1:
        if st.button("😊 Check-in Mood",use_container_width=True): st.session_state.page="mood"; st.rerun()
    with q2:
        if st.button("✅ View Tasks",use_container_width=True): st.session_state.page="tasks"; st.rerun()
    with q3:
        if st.button("📖 Write in Journal",use_container_width=True): st.session_state.page="journal"; st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    import random; random.seed(today)
    quotes=["🌱 Every day is a new beginning.","💙 You are doing better than you think.",
            "✨ Small steps lead to big changes.","🌸 Be gentle with yourself today.",
            "🌊 Emotions are waves — let them come and go."]
    st.markdown(f"""
    <div class='glass-card' style='text-align:center;border:1px solid rgba(125,160,202,0.5);'>
      <p style='font-size:1.3rem;font-family:Playfair Display,serif;color:#C1E8FF;margin:0;'>{random.choice(quotes)}</p>
    </div>""", unsafe_allow_html=True)


# ── MOOD ──────────────────────────────────────────────────────────────────────
def page_mood():
    st.markdown("<h1>How are you feeling today? 💙</h1>", unsafe_allow_html=True)
    u=st.session_state.username; udata=get_user_data(u); today=today_str()
    selected=udata["moods"].get(today,{}).get("mood",None)

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### Pick your mood 🎨\n*(tap the one that feels right)*")
    cols=st.columns(4)
    for i,mood in enumerate(MOODS):
        info=MOODS[mood]
        with cols[i%4]:
            border=f"3px solid {info['color']}" if selected==mood else "1px solid rgba(93,131,179,0.3)"
            bg    ="rgba(93,131,179,0.3)"        if selected==mood else "rgba(5,38,89,0.4)"
            shadow=f"0 0 20px {info['color']}44" if selected==mood else "none"
            st.markdown(f"""
            <div style='text-align:center;background:{bg};border:{border};border-radius:20px;
                        padding:20px 10px;margin:6px 0;box-shadow:{shadow};transition:all 0.2s;'>
              <div style='font-size:2.5rem;'>{info["emoji"]}</div>
              <div style='font-size:13px;color:#C1E8FF;margin-top:6px;'>{mood.split(" ",1)[1]}</div>
            </div>""", unsafe_allow_html=True)
            if st.button("Select", key=f"mood_{mood}", use_container_width=True):
                udata["moods"][today]={"mood":mood,"score":info["score"],"time":str(datetime.now())}
                save_data(); st.success(f"Mood set to {mood}! 🎉"); st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    if selected:
        st.markdown(f"""
        <div class='glass-card' style='text-align:center;'>
          <div style='font-size:4rem;'>{MOODS[selected]["emoji"]}</div>
          <h3>Today you're feeling: {selected}</h3>
          <p style='color:#7DA0CA;'>That's completely valid. Let's make the most of your day!</p>
        </div>""", unsafe_allow_html=True)


# ── TASKS ─────────────────────────────────────────────────────────────────────
def page_tasks():
    st.markdown("<h1>Your Daily Tasks ✅</h1>", unsafe_allow_html=True)
    u=st.session_state.username; udata=get_user_data(u); today=today_str()
    today_mood=udata["moods"].get(today,{}).get("mood")

    if not today_mood:
        st.markdown("""
        <div class='glass-card' style='text-align:center;'>
          <div style='font-size:3rem;'>🧭</div>
          <h3>Please check in your mood first!</h3>
          <p style='color:#7DA0CA;'>Your tasks are personalised to how you're feeling.</p>
        </div>""", unsafe_allow_html=True)
        if st.button("Go to Mood Check-in →"): st.session_state.page="mood"; st.rerun()
        return

    if today not in udata["tasks"] or not udata["tasks"][today]:
        udata["tasks"][today]=[{"text":t,"done":False,"type":"suggested"} for t in MOOD_TASKS.get(today_mood,[])]
        save_data()

    tasks=udata["tasks"][today]
    st.markdown(f"""
    <div class='glass-card'>
      <div style='display:flex;align-items:center;gap:12px;'>
        <span style='font-size:2rem;'>{MOODS[today_mood]["emoji"]}</span>
        <div>
          <h3 style='margin:0;'>Tasks for your {today_mood.split(" ",1)[1]} day</h3>
          <p style='color:#7DA0CA;margin:0;font-size:13px;'>Complete at least 3 tasks today. You've got this! 💪</p>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

    done_count=sum(1 for t in tasks if t["done"])
    st.progress(min(done_count/max(len(tasks),1),1.0))
    st.markdown(f"**{done_count} / {len(tasks)} tasks completed**")

    if done_count==len(tasks) and len(tasks)>0:
        st.markdown("""
        <div class='glass-card' style='text-align:center;background:linear-gradient(135deg,rgba(255,215,61,0.2),rgba(93,131,179,0.3));'>
          <div style='font-size:3rem;'>🎉🌟🎊</div><h3>ALL TASKS DONE! You're amazing!</h3>
        </div>""", unsafe_allow_html=True)
        st.balloons()

    for i,task in enumerate(tasks):
        cc,ct=st.columns([0.08,0.92])
        with cc: done=st.checkbox("",value=task["done"],key=f"task_{today}_{i}")
        with ct:
            s="text-decoration:line-through;color:#5483B3;" if done else "color:#C1E8FF;"
            st.markdown(f"<p style='{s}font-size:16px;margin:8px 0;'>{'✅' if done else '○'} {task['text']}</p>",unsafe_allow_html=True)
        if done!=task["done"]:
            tasks[i]["done"]=done; save_data(); st.rerun()

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("### ➕ Add a Custom Task")
    ci,cb=st.columns([3,1])
    with ci: nt=st.text_input("",placeholder="What do you want to accomplish?",key="new_task_input",label_visibility="collapsed")
    with cb:
        if st.button("Add Task",key="add_task"):
            if nt.strip(): tasks.append({"text":nt.strip(),"done":False,"type":"custom"}); save_data(); st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


# ── PROGRESS ──────────────────────────────────────────────────────────────────
def page_progress():
    import plotly.graph_objects as go
    from datetime import timedelta
    st.markdown("<h1>Your Progress 📊</h1>", unsafe_allow_html=True)
    u=st.session_state.username; udata=get_user_data(u)
    tw,tm=st.tabs(["📅 Weekly View","📆 Monthly View"])

    def weekly():
        td=date.today(); ws=td-timedelta(days=td.weekday())
        days=[ws+timedelta(days=i) for i in range(7)]
        labels,ms,tp=[],[],[]
        for d in days:
            ds=str(d); labels.append(d.strftime("%a"))
            ms.append(udata["moods"].get(ds,{}).get("score",0))
            t=udata["tasks"].get(ds,[])
            tp.append(sum(1 for x in t if x["done"])/len(t)*100 if t else 0)
        return labels,ms,tp

    with tw:
        labels,ms,tp=weekly()
        combined=[m/5*50+t/100*50 for m,t in zip(ms,tp)]
        fig=go.Figure()
        fig.add_trace(go.Bar(x=labels,y=combined,
            marker=dict(color=combined,colorscale=[[0,'#052659'],[0.5,'#5483B3'],[1,'#C1E8FF']],
                        line=dict(color='rgba(193,232,255,0.3)',width=1)),
            text=[f"{v:.0f}%" for v in combined],textposition='outside',
            hovertemplate='<b>%{x}</b><br>Score: %{y:.1f}%<extra></extra>'))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(5,38,89,0.3)',
            font=dict(color='#C1E8FF',family='DM Sans'),
            xaxis=dict(gridcolor='rgba(93,131,179,0.2)',tickfont=dict(size=13)),
            yaxis=dict(gridcolor='rgba(93,131,179,0.2)',range=[0,120]),
            title=dict(text='Weekly Wellness Score',font=dict(size=18,color='#C1E8FF')),
            margin=dict(t=50,b=30,l=30,r=30),showlegend=False,height=380)
        st.plotly_chart(fig,use_container_width=True)
        c1,c2,c3=st.columns(3)
        with c1: st.metric("Avg Mood Score",f"{sum(ms)/7:.1f}/5")
        with c2: st.metric("Avg Task Completion",f"{sum(tp)/7:.0f}%")
        with c3: st.metric("Best Day",labels[combined.index(max(combined))] if max(combined)>0 else "—")

    with tm:
        all_dates=sorted(list(set(list(udata["moods"].keys())+list(udata["tasks"].keys()))))
        if not all_dates: st.info("No data yet! Start tracking."); return
        ml,msc=[],[]
        for ds in all_dates[-30:]:
            m=udata["moods"].get(ds,{}).get("score",0)
            t=udata["tasks"].get(ds,[])
            msc.append(m/5*50+(sum(1 for x in t if x["done"])/len(t)*50 if t else 0))
            ml.append(ds[5:])
        fig2=go.Figure()
        fig2.add_trace(go.Scatter(x=ml,y=msc,mode='lines+markers',
            line=dict(color='#7DA0CA',width=3,shape='spline'),
            marker=dict(color='#C1E8FF',size=8),fill='tozeroy',fillcolor='rgba(93,131,179,0.2)'))
        fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(5,38,89,0.3)',
            font=dict(color='#C1E8FF',family='DM Sans'),
            xaxis=dict(gridcolor='rgba(93,131,179,0.2)',tickangle=-45),
            yaxis=dict(gridcolor='rgba(93,131,179,0.2)',range=[0,100]),
            title=dict(text='Monthly Wellness Trend',font=dict(size=18,color='#C1E8FF')),
            margin=dict(t=50,b=50,l=30,r=30),height=380)
        st.plotly_chart(fig2,use_container_width=True)
        mc={}
        for d in udata["moods"].values(): m=d.get("mood","?"); mc[m]=mc.get(m,0)+1
        if mc:
            fig3=go.Figure(go.Pie(labels=list(mc.keys()),values=list(mc.values()),hole=0.55,
                marker=dict(colors=['#021024','#052659','#5483B3','#7DA0CA','#C1E8FF','#a8d4f0','#d4edf7'])))
            fig3.update_layout(paper_bgcolor='rgba(0,0,0,0)',font=dict(color='#C1E8FF'),
                title=dict(text='Mood Distribution',font=dict(size=18,color='#C1E8FF')),
                showlegend=True,legend=dict(font=dict(color='#C1E8FF')),height=350)
            st.plotly_chart(fig3,use_container_width=True)


# ── JOURNAL ───────────────────────────────────────────────────────────────────
def page_journal():
    st.markdown("<h1>Your Journal 📖</h1>", unsafe_allow_html=True)
    u=st.session_state.username; udata=get_user_data(u); today=today_str()
    st.markdown("""
    <div class='glass-card' style='background:linear-gradient(135deg,rgba(5,38,89,0.6),rgba(93,131,179,0.2));'>
      <h3 style='margin:0;'>✍️ Write about your day</h3>
      <p style='color:#7DA0CA;margin-top:6px;'>This is your safe space. Write freely, without judgment.</p>
    </div>""", unsafe_allow_html=True)

    import random; random.seed(today+"p")
    prompt=random.choice(["What made you smile today?","What's one thing you're proud of?",
        "What emotion visited you most today?","Write a letter to your future self.",
        "What do you wish someone knew about how you feel?",
        "Describe your day in 3 words, then explain them.",
        "What would you tell a friend who's feeling what you feel?"])
    ee=udata["journals"].get(today,{})

    st.markdown(f"""
    <div style='background:rgba(125,160,202,0.15);border-left:4px solid #7DA0CA;
                border-radius:12px;padding:16px 20px;margin-bottom:16px;'>
      <p style='margin:0;color:#C1E8FF;font-style:italic;font-size:1.05rem;'>
        💬 Today's prompt: <strong>{prompt}</strong></p>
    </div>""", unsafe_allow_html=True)

    title=st.text_input("Entry title (optional)",value=ee.get("title",""),placeholder="Give today's entry a name...")
    entry=st.text_area("Your thoughts...",value=ee.get("text",""),height=280,
                       placeholder=f"Reflect on: {prompt}\n\nOr write anything on your mind...")
    c1,c2=st.columns([1,3])
    with c1:
        me=udata["moods"].get(today,{}).get("mood","😐")
        em=MOODS.get(me,{}).get('emoji','😐') if me in MOODS else '😐'
        st.markdown(f"<div style='font-size:2rem;text-align:center;padding:8px;'>{em}</div>",unsafe_allow_html=True)
    with c2:
        if st.button("💾 Save Journal Entry",use_container_width=True):
            if entry.strip():
                udata["journals"][today]={"title":title or f"Entry — {today}","text":entry,"mood":me,"time":str(datetime.now())}
                save_data(); st.success("✨ Journal entry saved beautifully!"); st.balloons()

    if udata["journals"]:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📚 Past Entries")
        for ds,ed in sorted(udata["journals"].items(),key=lambda x:x[0],reverse=True)[:10]:
            if ds==today: continue
            with st.expander(f"📅 {ds} — {ed.get('title','Untitled')}"):
                st.markdown(f"<p style='color:#C1E8FF;line-height:1.8;'>{ed.get('text','').replace(chr(10),'<br>')}</p>",unsafe_allow_html=True)


# ── AI THERAPIST ──────────────────────────────────────────────────────────────
def page_therapist():
    st.markdown("<h1>AI Therapist 🤖💙</h1>", unsafe_allow_html=True)
    st.markdown("""
    <div class='glass-card' style='background:linear-gradient(135deg,rgba(93,131,179,0.3),rgba(2,16,36,0.5));'>
      <h3>Your gentle, compassionate AI companion</h3>
      <p style='color:#7DA0CA;'>Share how you're feeling. Everything here is private and judgment-free.
      <br><em>Note: This is an AI assistant, not a replacement for professional mental health support.</em></p>
    </div>""", unsafe_allow_html=True)

    oai=st.text_input("🔑 OpenAI API Key",type="password",placeholder="sk-...",key="oai_key",
                       help="Stays in session only. Never stored.", label_visibility="collapsed")
    st.markdown("<p style='color:#7DA0CA;font-size:13px;margin:-8px 0 12px 2px;'>🔑 Enter OpenAI API Key for full AI responses (optional)</p>", unsafe_allow_html=True)

    if "chat_history" not in st.session_state: st.session_state.chat_history=[]

    st.markdown("<div style='min-height:200px;'>", unsafe_allow_html=True)
    for msg in st.session_state.chat_history:
        if msg["role"]=="user":
            st.markdown(f"""
            <div style='display:flex;justify-content:flex-end;margin:10px 0;'>
              <div style='background:linear-gradient(135deg,#052659,#5483B3);border-radius:20px 20px 4px 20px;
                          padding:14px 18px;max-width:72%;color:#C1E8FF;line-height:1.6;'>{msg["content"]}</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style='display:flex;justify-content:flex-start;margin:10px 0;gap:10px;align-items:flex-end;'>
              <div style='font-size:1.5rem;flex-shrink:0;'>🌸</div>
              <div style='background:rgba(5,38,89,0.7);border:1px solid rgba(93,131,179,0.35);
                          border-radius:20px 20px 20px 4px;padding:14px 18px;max-width:72%;color:#C1E8FF;line-height:1.6;'>{msg["content"]}</div>
            </div>""", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    cm,cs=st.columns([4,1])
    with cm: um=st.text_input("",placeholder="Share how you're feeling...",key="therapist_msg",label_visibility="collapsed")
    with cs: send=st.button("Send 💙",use_container_width=True)

    if send and um.strip():
        st.session_state.chat_history.append({"role":"user","content":um})
        if oai and oai.startswith("sk-"):
            try:
                from openai import OpenAI
                udata=get_user_data(st.session_state.username)
                tm_=udata["moods"].get(today_str(),{}).get("mood","unknown")
                sysp=f"You are MindBloom, a warm empathetic mental health companion. User feels {tm_} today. Be supportive, CBT-inspired, concise (2-4 sentences). Never diagnose. Use gentle emojis 💙🌸✨."
                resp=OpenAI(api_key=oai).chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role":"system","content":sysp}]+st.session_state.chat_history[-10:],
                    max_tokens=300)
                reply=resp.choices[0].message.content
            except Exception as e:
                reply=f"Trouble connecting ({str(e)[:60]}). Check your API key."
        else:
            import random
            reply=random.choice([
                "That sounds really meaningful. 💙 How long have you been feeling this way?",
                "I hear you — your feelings are completely valid. 🌸 What do you think triggered this?",
                "You're so brave for expressing this. ✨ What's one small thing that might help right now?",
                "That must be hard to carry. 💙 It's okay to ask for support from people you trust.",
                "I'm here with you. 🌸 Sometimes putting words to feelings is the first step toward healing.",
            ])+"  \n*(Add your OpenAI API key above for full AI responses)*"
        st.session_state.chat_history.append({"role":"assistant","content":reply})
        st.rerun()

    if st.session_state.chat_history:
        if st.button("🗑️ Clear Chat",key="clear_chat"):
            st.session_state.chat_history=[]; st.rerun()


# ── MAIN ──────────────────────────────────────────────────────────────────────
def main():
    if not st.session_state.logged_in:
        page_login()
        return

    sidebar_nav()

    pg=st.session_state.page
    if   pg=="home":      page_home()
    elif pg=="mood":      page_mood()
    elif pg=="tasks":     page_tasks()
    elif pg=="progress":  page_progress()
    elif pg=="journal":   page_journal()
    elif pg=="therapist": page_therapist()
    else:                 page_home()

main()
