
import json
import statistics as stats
import streamlit as st
from math import sqrt, exp

# =============================
# Config
# =============================
SPARKS = ["pattern_recognition","storytelling","curiosity","creativity","numerical"]

TAG_TO_SPARK = {
    "Pattern Recognition": "pattern_recognition",
    "Sequencing": "pattern_recognition",
    "Logic": "pattern_recognition",
    "Storytelling": "storytelling",
    "Roleplay": "storytelling",
    "Curiosity": "curiosity",
    "Why/How": "curiosity",
    "Creativity": "creativity",
    "Drawing": "creativity",
    "Image Generation": "creativity",
    "Numerical": "numerical",
    "Counting": "numerical",
    "Comparison": "numerical"
}

CATEGORY_TO_SPARKS = {
    "Storytelling": ["storytelling","creativity"],
    "Drawing": ["creativity","pattern_recognition"],
    "Puzzle": ["pattern_recognition","numerical"],
    "Q&A": ["curiosity"],
    "Audio Quest": ["storytelling"],
    "SEL/STEAM": ["numerical","curiosity"]
}

ADJ = {
    "Storytelling": ["Audio Quest","Drawing"],
    "Drawing": ["Puzzle","Storytelling"],
    "Puzzle": ["Drawing","Q&A"],
    "Q&A": ["Audio Conversation","SEL/STEAM"],
    "Audio Quest": ["Storytelling","SEL/STEAM"],
    "SEL/STEAM": ["Q&A","Puzzle"]
}

# ----------- Built-in default video library (15 items) -----------
DEFAULT_VIDEOS = [
  {"id":"V001","title":"Storytime: The Brave Little Robot","format":"video","category":"Storytelling","subtype":"Video Story",
   "skills":["Storytelling","Creativity"],"topics":["friendship","perseverance"],"modality":"Visual","duration_sec":420,
   "age_range":["5-6","7-8"],"video_url":"https://example.com/videos/brave-robot","thumbnail_url":"https://example.com/thumbs/brave-robot.jpg",
   "transcript_keywords":["story","robot","adventure"]},
  {"id":"V002","title":"Pattern Play: Find the Next Shape","format":"video","category":"Puzzle","subtype":"Explainer",
   "skills":["Pattern Recognition","Numerical"],"topics":["sequences","shapes"],"modality":"Visual","duration_sec":360,
   "age_range":["5-6","7-8","9-10"],"video_url":"https://example.com/videos/pattern-play","thumbnail_url":"https://example.com/thumbs/pattern-play.jpg",
   "transcript_keywords":["pattern","sequence","next"]},
  {"id":"V003","title":"How to Draw a Dragon (Step-by-Step)","format":"video","category":"Drawing","subtype":"How-To",
   "skills":["Creativity","Pattern Recognition"],"topics":["drawing","fantasy"],"modality":"Visual","duration_sec":480,
   "age_range":["7-8","9-10"],"video_url":"https://example.com/videos/draw-dragon","thumbnail_url":"https://example.com/thumbs/draw-dragon.jpg",
   "transcript_keywords":["draw","lines","shapes"]},
  {"id":"V004","title":"Ask a Scientist: Why Is the Sky Blue?","format":"video","category":"Q&A","subtype":"Interview",
   "skills":["Curiosity"],"topics":["light","science"],"modality":"Visual","duration_sec":300,
   "age_range":["5-6","7-8","9-10"],"video_url":"https://example.com/videos/sky-blue","thumbnail_url":"https://example.com/thumbs/sky-blue.jpg",
   "transcript_keywords":["why","sky","blue"]},
  {"id":"V005","title":"Math Mini: Count by Twos and Fives","format":"video","category":"SEL/STEAM","subtype":"Mini-Lesson",
   "skills":["Numerical","Pattern Recognition"],"topics":["skip counting","numbers"],"modality":"Visual","duration_sec":330,
   "age_range":["5-6","7-8"],"video_url":"https://example.com/videos/count-by-twos-fives","thumbnail_url":"https://example.com/thumbs/skip-count.jpg",
   "transcript_keywords":["count","two","five"]},
  {"id":"V006","title":"Story Seeds: Finish the Tale!","format":"video","category":"Storytelling","subtype":"Prompt",
   "skills":["Storytelling","Creativity"],"topics":["open-ended","prompts"],"modality":"Visual","duration_sec":240,
   "age_range":["5-6","7-8","9-10"],"video_url":"https://example.com/videos/story-seeds","thumbnail_url":"https://example.com/thumbs/story-seeds.jpg",
   "transcript_keywords":["imagine","continue","ending"]},
  {"id":"V007","title":"Shape Detective: Spot the Odd One Out","format":"video","category":"Puzzle","subtype":"Practice",
   "skills":["Pattern Recognition"],"topics":["comparison","visual search"],"modality":"Visual","duration_sec":270,
   "age_range":["5-6","7-8"],"video_url":"https://example.com/videos/odd-one-out","thumbnail_url":"https://example.com/thumbs/odd-one.jpg",
   "transcript_keywords":["find","different","pattern"]},
  {"id":"V008","title":"Feelings 101: Naming Emotions","format":"video","category":"SEL/STEAM","subtype":"Story-Lesson",
   "skills":["Curiosity"],"topics":["emotions","empathy"],"modality":"Visual","duration_sec":420,
   "age_range":["5-6","7-8"],"video_url":"https://example.com/videos/feelings-101","thumbnail_url":"https://example.com/thumbs/feelings.jpg",
   "transcript_keywords":["happy","sad","calm"]},
  {"id":"V009","title":"Numbers in Nature","format":"video","category":"SEL/STEAM","subtype":"Explainer",
   "skills":["Numerical","Curiosity"],"topics":["patterns","nature"],"modality":"Visual","duration_sec":390,
   "age_range":["7-8","9-10"],"video_url":"https://example.com/videos/numbers-in-nature","thumbnail_url":"https://example.com/thumbs/nature-numbers.jpg",
   "transcript_keywords":["pattern","nature","count"]},
  {"id":"V010","title":"Quick Doodle: Invent a Creature","format":"video","category":"Drawing","subtype":"Prompt",
   "skills":["Creativity","Pattern Recognition"],"topics":["creatures","imagination"],"modality":"Visual","duration_sec":210,
   "age_range":["5-6","7-8","9-10"],"video_url":"https://example.com/videos/invent-creature","thumbnail_url":"https://example.com/thumbs/creature.jpg",
   "transcript_keywords":["draw","invent","combine"]},
  {"id":"V011","title":"Storytime: Journey Under the Ocean","format":"video","category":"Storytelling","subtype":"Video Story",
   "skills":["Storytelling"],"topics":["ocean","adventure"],"modality":"Visual","duration_sec":450,
   "age_range":["7-8","9-10"],"video_url":"https://example.com/videos/ocean-journey","thumbnail_url":"https://example.com/thumbs/ocean-journey.jpg",
   "transcript_keywords":["ocean","journey","story"]},
  {"id":"V012","title":"Math Challenge: Compare Quantities","format":"video","category":"Puzzle","subtype":"Challenge",
   "skills":["Numerical","Pattern Recognition"],"topics":["compare","bigger/smaller"],"modality":"Visual","duration_sec":300,
   "age_range":["7-8","9-10"],"video_url":"https://example.com/videos/compare-quantities","thumbnail_url":"https://example.com/thumbs/compare.jpg",
   "transcript_keywords":["more","less","compare"]},
  {"id":"V013","title":"Ask a Dino: How Big Were Dinosaurs?","format":"video","category":"Q&A","subtype":"Character Q&A",
   "skills":["Curiosity","Numerical"],"topics":["dinosaurs","measurement"],"modality":"Visual","duration_sec":330,
   "age_range":["5-6","7-8"],"video_url":"https://example.com/videos/ask-dino","thumbnail_url":"https://example.com/thumbs/ask-dino.jpg",
   "transcript_keywords":["how many","how big","measure"]},
  {"id":"V014","title":"Build a Bridge: Engineering Basics","format":"video","category":"SEL/STEAM","subtype":"Mini-Lesson",
   "skills":["Curiosity","Pattern Recognition"],"topics":["engineering","structures"],"modality":"Visual","duration_sec":420,
   "age_range":["7-8","9-10"],"video_url":"https://example.com/videos/bridge-basics","thumbnail_url":"https://example.com/thumbs/bridge.jpg",
   "transcript_keywords":["bridge","strong","design"]},
  {"id":"V015","title":"Express Yourself: Drawing Feelings","format":"video","category":"Drawing","subtype":"How-To",
   "skills":["Creativity","Curiosity"],"topics":["emotions","art"],"modality":"Visual","duration_sec":360,
   "age_range":["5-6","7-8"],"video_url":"https://example.com/videos/drawing-feelings","thumbnail_url":"https://example.com/thumbs/drawing-feelings.jpg",
   "transcript_keywords":["feelings","draw","express"]}
]

# =============================
# Utils
# =============================
def sigmoid(x):
    try:
        return 1.0 / (1.0 + exp(-x))
    except OverflowError:
        return 0.0 if x < 0 else 1.0

def cosine(a, b):
    num = sum(a.get(k,0)*b.get(k,0) for k in SPARKS)
    da = sqrt(sum(a.get(k,0)**2 for k in SPARKS))
    db = sqrt(sum(b.get(k,0)**2 for k in SPARKS))
    return 0.0 if da==0 or db==0 else num/(da*db)

def seed_sparks_from_interests(interests):
    v = {k:0.0 for k in SPARKS}
    for cat in interests:
        for s in CATEGORY_TO_SPARKS.get(cat, []):
            v[s]+=0.4
    n = sqrt(sum(x*x for x in v.values())) or 1.0
    return {k:v[k]/n for k in SPARKS}

def item_spark_vector(item):
    v = {k:0.0 for k in SPARKS}
    for tag in item.get("skills", []):
        s = TAG_TO_SPARK.get(tag)
        if s:
            v[s]+=1.0
    n = sqrt(sum(x*x for x in v.values())) or 1.0
    return {k:v[k]/n for k in SPARKS}

def interest_match(category, interests):
    if category in interests: return 1.0
    if any(category in ADJ.get(i, []) for i in interests): return 0.5
    return 0.0

def score_item(item, child, u_sparks, weights):
    alpha,beta,gamma,delta,epsilon = weights
    interests = child["preferences"]["interests"]
    pref_mods = child["preferences"]["preferred_modalities"]
    i_m = interest_match(item["category"], interests)
    s_m = cosine(u_sparks, item_spark_vector(item))
    m_m = 1.0 if (pref_mods and item.get("modality") in pref_mods) else 0.0
    a_f = 1.0 if child["age_band"] in item.get("age_range",[]) else 0.0
    n_v = 1.0  # for demo
    return alpha*i_m + beta*s_m + gamma*m_m + delta*a_f + epsilon*n_v, {"interest":i_m,"spark_sim":round(s_m,3),"modality":m_m,"age_fit":a_f,"novelty":n_v}

def mmr_select(scored, k=3, lam=0.75):
    picked = []
    remaining = scored[:]
    while remaining and len(picked) < k:
        if not picked:
            picked.append(remaining.pop(0))
            continue
        best_idx, best_val = None, None
        for idx, cand in enumerate(remaining):
            cand_vec = item_spark_vector(cand["item"])
            sim_to_picked = 0.0
            for p in picked:
                p_vec = item_spark_vector(p["item"])
                sim_to_picked = max(sim_to_picked, cosine(cand_vec, p_vec))
            mmr = lam*cand["score"] - (1-lam)*sim_to_picked
            if best_val is None or mmr > best_val:
                best_val, best_idx = mmr, idx
        picked.append(remaining.pop(best_idx))
    return picked

def _ensure_list(ev):
    if isinstance(ev, list): return ev
    if isinstance(ev, dict): return [ev]
    return []

# =============================
# Interactions → Sparks
# =============================
def compute_pattern_from_interactions(activities, age_band, w1=2.0, w2=1.0, w3=1.0, w4=1.0):
    """pattern = σ(+w1*completion_rate − w2*time_to_solve_z − w3*hint_rate − w4*error_rate)"""
    evs = []
    for item in activities or []:
        if item.get("category") not in ("Puzzle","Drawing"): continue
        if item.get("age_range") and age_band not in item["age_range"]: continue
        for ev in _ensure_list(item.get("interactions", [])):
            solved = 1 if ev.get("solved") else 0
            evs.append({
                "solved": solved,
                "time": ev.get("time_to_solve_sec"),
                "hints": ev.get("hints_used", 0) or 0,
                "mistakes": ev.get("mistakes", 0) or 0
            })
    if not evs:
        return None, {"completion_rate": None, "time_z": None, "hint_rate": None, "error_rate": None}

    solved = sum(e["solved"] for e in evs)
    mistakes = sum(e["mistakes"] for e in evs)
    attempts = solved + mistakes if (solved + mistakes)>0 else max(1, len(evs))
    completion_rate = solved/attempts
    hint_rate = (sum(e["hints"] for e in evs))/attempts
    error_rate = mistakes/attempts

    times = [e["time"] for e in evs if e["time"] is not None]
    if len(times) >= 2:
        mean_t = sum(times)/len(times)
        var_t = sum((t-mean_t)**2 for t in times)/len(times)
        std_t = (var_t**0.5) or 1.0
        latest = times[-1]
        time_z = (latest - mean_t)/std_t
        time_z = max(min(time_z, 3.0), -3.0)
    else:
        time_z = 0.0

    lin = +w1*completion_rate - w2*time_z - w3*hint_rate - w4*error_rate
    score = sigmoid(lin)
    return score, {"completion_rate": round(completion_rate,3), "time_z": round(time_z,3), "hint_rate": round(hint_rate,3), "error_rate": round(error_rate,3), "linear": round(lin,3)}

def compute_other_sparks(activities, age_band):
    # Storytelling from Audio Quest
    aq_choices=aq_depth=aq_completed=aq_n=0
    for item in activities or []:
        if item.get("category")!="Audio Quest" or (item.get("age_range") and age_band not in item["age_range"]):
            continue
        for ev in _ensure_list(item.get("interactions", [])):
            aq_n += 1
            aq_choices += ev.get("choices",0) or 0
            aq_depth   += ev.get("max_depth",0) or 0
            aq_completed += 1 if ev.get("completed") else 0
    storytelling = None
    if aq_n:
        storytelling = sigmoid(0.3*(aq_choices/aq_n) + 0.6*(aq_depth/aq_n) + 0.5*(aq_completed/aq_n))

    # Curiosity from Q&A / AI Conversation
    qa_turns=qa_why=qa_follow=qa_n=0
    for item in activities or []:
        if item.get("category") not in ("Q&A","AI Conversation") or (item.get("age_range") and age_band not in item["age_range"]):
            continue
        for ev in _ensure_list(item.get("interactions", [])):
            qa_n += 1
            qa_turns += ev.get("turns",0) or 0
            qa_why   += ev.get("why_how_qs",0) or 0
            qa_follow+= ev.get("followups",0) or 0
    curiosity = None
    if qa_n:
        curiosity = sigmoid(0.1*(qa_turns/qa_n) + 0.6*(qa_why/qa_n) + 0.4*(qa_follow/qa_n))

    # Creativity from Drawing/Image
    img_created, div_vals, img_n = 0, [], 0
    for item in activities or []:
        if item.get("category") not in ("Drawing","Image","Drawing & Puzzle Quests") or (item.get("age_range") and age_band not in item["age_range"]):
            continue
        for ev in _ensure_list(item.get("interactions", [])):
            img_n += 1
            img_created += ev.get("images_created",0) or 0
            if ev.get("prompt_diversity") is not None:
                div_vals.append(ev["prompt_diversity"])
    creativity = None
    if img_n:
        div = sum(div_vals)/len(div_vals) if div_vals else 0.0
        creativity = sigmoid(0.3*(img_created/max(1,img_n)) + 1.0*div)

    # Numerical from Numerical-tagged puzzles
    num_solved=num_mistakes=0; num_times=[]
    for item in activities or []:
        if "Numerical" not in item.get("skills", []): continue
        if item.get("age_range") and age_band not in item["age_range"]: continue
        for ev in _ensure_list(item.get("interactions", [])):
            num_solved += 1 if ev.get("solved") else 0
            num_mistakes += ev.get("mistakes",0) or 0
            if ev.get("time_to_solve_sec") is not None:
                num_times.append(ev["time_to_solve_sec"])
    numerical = None
    if num_solved + num_mistakes > 0:
        comp = num_solved / (num_solved + num_mistakes)
        if len(num_times) >= 2:
            mean_t = sum(num_times)/len(num_times)
            var_t = sum((t-mean_t)**2 for t in num_times)/len(num_times)
            std_t = (var_t**0.5) or 1.0
            t_z = (num_times[-1] - mean_t)/std_t
            t_z = max(min(t_z, 3.0), -3.0)
        else:
            t_z = 0.0
        numerical = sigmoid(2.0*comp - 1.0*t_z)

    return storytelling, curiosity, creativity, numerical

def compute_sparks(activities, age_band, interests, w1, w2, w3, w4):
    # pattern from requested formula
    pattern_score, pattern_details = compute_pattern_from_interactions(activities, age_band, w1, w2, w3, w4)
    storytelling, curiosity, creativity, numerical = compute_other_sparks(activities, age_band)

    # If nothing is computable, fall back to interest seeding
    if all(v is None for v in [pattern_score, storytelling, curiosity, creativity, numerical]):
        return seed_sparks_from_interests(interests), {"mode":"seeded_from_interests"}

    # Fill missing with small priors, normalize
    priors = seed_sparks_from_interests(interests)
    u = {
        "pattern_recognition": pattern_score if pattern_score is not None else 0.3*priors["pattern_recognition"],
        "storytelling": storytelling if storytelling is not None else 0.3*priors["storytelling"],
        "curiosity": curiosity if curiosity is not None else 0.3*priors["curiosity"],
        "creativity": creativity if creativity is not None else 0.3*priors["creativity"],
        "numerical": numerical if numerical is not None else 0.3*priors["numerical"],
    }
    n = sqrt(sum(u[k]*u[k] for k in SPARKS)) or 1.0
    for k in SPARKS: u[k] /= n
    return u, {"mode":"computed_from_interactions", "pattern_details": pattern_details}

# =============================
# Streamlit UI
# =============================
st.set_page_config(page_title="Ainia Video Recommender (Default Library)", page_icon="🎬", layout="wide")
st.title("Ainia — Video Recommender from Child Interactions (Default Library)")
st.caption("Paste or upload a child's interaction payload. We derive sparks, rank our built-in video library, and generate a parent report.")

with st.sidebar:
    st.header("Child Profile")
    age_band = st.selectbox("Age Band", ["5-6","7-8","9-10"], index=1)
    interests = st.multiselect("Interests", ["Storytelling","Drawing","Puzzle","Q&A","Audio Quest","SEL/STEAM"], default=["Storytelling","Drawing"])
    pref_mods = st.multiselect("Preferred Modalities", ["Audio","Visual","Interactive","Conversation"], default=["Visual"])

    st.markdown("---")
    st.subheader("Pattern Spark Weights")
    w1 = st.slider("w1 · completion", 0.0, 4.0, 2.0, 0.1)
    w2 = st.slider("w2 · time_z (penalty)", 0.0, 4.0, 1.0, 0.1)
    w3 = st.slider("w3 · hint_rate (penalty)", 0.0, 4.0, 1.0, 0.1)
    w4 = st.slider("w4 · error_rate (penalty)", 0.0, 4.0, 1.0, 0.1)

    st.markdown("---")
    st.subheader("Ranking Weights")
    alpha = st.slider("α Interest", 0.0, 1.0, 0.35, 0.05)
    beta  = st.slider("β SparkSim", 0.0, 1.0, 0.35, 0.05)
    gamma = st.slider("γ Modality", 0.0, 1.0, 0.10, 0.05)
    delta = st.slider("δ AgeFit", 0.0, 1.0, 0.15, 0.05)
    epsilon = st.slider("ε Novelty", 0.0, 1.0, 0.05, 0.05)
    weights = (alpha, beta, gamma, delta, epsilon)

st.markdown("### 1) Child Interaction Payload (JSON)")
inter_file = st.file_uploader("Upload interactions JSON (optional)", type=["json"])
inter_text = st.text_area("Or paste interactions JSON here", height=180, placeholder='[ { "id": "...", "category": "Puzzle", "interactions":[ ... ] }, ... ]')

activities = None
if inter_file is not None:
    try:
        activities = json.load(inter_file)
        st.success(f"Loaded {len(activities)} items from uploaded interactions JSON.")
    except Exception as e:
        st.error(f"Failed to parse uploaded interactions JSON: {e}")
elif inter_text.strip():
    try:
        activities = json.loads(inter_text)
        st.success(f"Loaded {len(activities)} items from pasted interactions JSON.")
    except Exception as e:
        st.error(f"Failed to parse pasted interactions JSON: {e}")
else:
    st.info("No interactions provided — we will seed sparks from interests for cold-start.")

st.markdown("### 2) Video Library")
st.success(f"Using built-in default library with {len(DEFAULT_VIDEOS)} videos.")
with st.expander("Preview library"):
    st.table([{"id":v["id"], "title": v["title"], "category": v["category"], "skills": ", ".join(v.get("skills",[])), "age_range": ", ".join(v.get("age_range",[]))} for v in DEFAULT_VIDEOS])

st.markdown("### 3) Generate")
if st.button("Recommend Videos", type="primary"):
    # Build child profile
    child = {"age_band": age_band, "preferences": {"interests": interests, "preferred_modalities": pref_mods}}

    # Compute sparks (from interactions if provided, else seed from interests)
    if activities:
        u_sparks, spark_meta = compute_sparks(activities, age_band, interests, w1, w2, w3, w4)
    else:
        u_sparks = seed_sparks_from_interests(interests)
        spark_meta = {"mode":"seeded_from_interests"}

    # Score all videos from DEFAULT_VIDEOS
    scored = []
    for item in DEFAULT_VIDEOS:
        s, parts = score_item(item, child, u_sparks, weights)
        scored.append({"item": item, "score": round(s,3), "parts": parts})
    scored.sort(key=lambda x: x["score"], reverse=True)

    # MMR + ensure 1 explore
    def mmr_select_local(scored, k=3, lam=0.75):
        picked, remaining = [], scored[:]
        while remaining and len(picked) < k:
            if not picked:
                picked.append(remaining.pop(0))
                continue
            best_idx, best_val = None, None
            for idx, cand in enumerate(remaining):
                cand_vec = item_spark_vector(cand["item"])
                sim_to_picked = 0.0
                for p in picked:
                    p_vec = item_spark_vector(p["item"])
                    sim_to_picked = max(sim_to_picked, cosine(cand_vec, p_vec))
                mmr = lam*cand["score"] - (1-lam)*sim_to_picked
                if best_val is None or mmr > best_val:
                    best_val, best_idx = mmr, idx
            picked.append(remaining.pop(best_idx))
        return picked

    top_candidates = scored[:10]
    picks = mmr_select_local(top_candidates, k=3, lam=0.75)

    interest_set = set(interests)
    if all(p["item"]["category"] in interest_set for p in picks):
        for c in scored:
            if c["item"]["category"] not in interest_set:
                picks[-1] = c
                break

    # Display top-3
    cols = st.columns(3)
    for c, rec in zip(cols, picks):
        it = rec["item"]
        with c:
            st.metric(it["title"], rec["score"])
            st.caption(f"Category: **{it['category']}**  \nSkills: {', '.join(it.get('skills',[]))}  \nModality: {it.get('modality','-')}  \nAge Fit: {'✔' if age_band in it.get('age_range',[]) else '—'}")
            with st.expander("Scoring breakdown"):
                st.json(rec["parts"])

    # Parent report
    st.markdown("---")
    sorted_sparks = sorted(u_sparks.items(), key=lambda kv: kv[1], reverse=True)[:2]
    spark_names = [s for s,_ in sorted_sparks]
    titles = [p["item"]["title"] for p in picks]

    st.subheader("📣 Parent Report")
    if spark_meta.get("mode") == "computed_from_interactions":
        pdets = spark_meta.get("pattern_details", {})
        extra = f" (pattern: completion={pdets.get('completion_rate')}, time_z={pdets.get('time_z')}, hints={pdets.get('hint_rate')}, errors={pdets.get('error_rate')})"
    else:
        extra = ""
    st.write(f"This week, your child is showing sparks in **{', '.join(spark_names)}**. We recommend: **{', '.join(titles)}**.{extra}")

    # Show sparks
    st.subheader("🧠 Derived Sparks")
    st.json(u_sparks)

    # All ranked
    st.markdown("---")
    st.subheader("All videos (ranked)")
    st.dataframe(
        [{"title": r["item"]["title"], "category": r["item"]["category"], "skills": ", ".join(r["item"].get("skills",[])), "score": r["score"]} for r in scored],
        use_container_width=True
    )
else:
    st.caption("Paste or upload interactions, set profile & weights, then click **Recommend Videos**.")
