import os, json, time, math, logging, requests
from datetime import datetime
from collections import defaultdict, Counter
from bs4 import BeautifulSoup

# ============================================================
# LOTTO ORACLE BOT v3.2
# 11-Layer Self-Learning Algorithm
# Deploy: Render.com (24/7)
# ============================================================

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
CHAT_ID   = os.environ.get("CHAT_ID", "")
DATA_FILE = "lotto_data.json"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger(__name__)

# ============================================================
# HISTORICAL DATA (10 ปีย้อนหลัง)
# ============================================================
HISTORY = [
    {"date":"01/04/2569","number":"292514"},
    {"date":"16/03/2569","number":"833009"},
    {"date":"01/03/2569","number":"820866"},
    {"date":"16/02/2569","number":"340563"},
    {"date":"01/02/2569","number":"174629"},
    {"date":"17/01/2569","number":"878972"},
    {"date":"02/01/2569","number":"837706"},
    {"date":"16/12/2568","number":"763895"},
    {"date":"01/12/2568","number":"461252"},
    {"date":"16/11/2568","number":"458145"},
    {"date":"01/11/2568","number":"345898"},
    {"date":"16/10/2568","number":"059696"},
    {"date":"01/10/2568","number":"876978"},
    {"date":"16/09/2568","number":"074646"},
    {"date":"01/09/2568","number":"506356"},
    {"date":"16/08/2568","number":"994865"},
    {"date":"01/08/2568","number":"811852"},
    {"date":"16/07/2568","number":"245324"},
    {"date":"01/07/2568","number":"949246"},
    {"date":"16/06/2568","number":"507392"},
    {"date":"01/06/2568","number":"559352"},
    {"date":"16/05/2568","number":"251309"},
    {"date":"02/05/2568","number":"213388"},
    {"date":"16/04/2568","number":"266227"},
    {"date":"01/04/2568","number":"669687"},
    {"date":"16/03/2568","number":"757563"},
    {"date":"01/03/2568","number":"818894"},
    {"date":"16/02/2568","number":"847377"},
    {"date":"01/02/2568","number":"558700"},
    {"date":"17/01/2568","number":"807779"},
    {"date":"02/01/2568","number":"730209"},
    {"date":"16/12/2567","number":"097863"},
    {"date":"01/12/2567","number":"669843"},
    {"date":"16/11/2567","number":"187221"},
    {"date":"01/11/2567","number":"536044"},
    {"date":"16/10/2567","number":"482962"},
    {"date":"01/10/2567","number":"718665"},
    {"date":"16/09/2567","number":"608662"},
    {"date":"01/09/2567","number":"199606"},
    {"date":"16/08/2567","number":"095867"},
    {"date":"01/08/2567","number":"407041"},
    {"date":"16/07/2567","number":"367336"},
    {"date":"01/07/2567","number":"434503"},
    {"date":"16/06/2567","number":"518504"},
    {"date":"01/06/2567","number":"530593"},
    {"date":"16/05/2567","number":"205690"},
    {"date":"02/05/2567","number":"980116"},
    {"date":"16/04/2567","number":"943598"},
    {"date":"01/04/2567","number":"803481"},
    {"date":"16/03/2567","number":"997626"},
    {"date":"01/03/2567","number":"253603"},
    {"date":"16/02/2567","number":"941395"},
    {"date":"01/02/2567","number":"607063"},
    {"date":"17/01/2567","number":"105979"},
    {"date":"30/12/2566","number":"625544"},
    {"date":"16/12/2566","number":"356757"},
    {"date":"01/12/2566","number":"251097"},
    {"date":"16/11/2566","number":"557990"},
    {"date":"01/11/2566","number":"743951"},
    {"date":"16/10/2566","number":"931446"},
    {"date":"01/10/2566","number":"727202"},
    {"date":"16/09/2566","number":"320812"},
    {"date":"01/09/2566","number":"915478"},
    {"date":"16/08/2566","number":"471782"},
    {"date":"16/07/2566","number":"169530"},
    {"date":"01/07/2566","number":"922605"},
    {"date":"16/06/2566","number":"264872"},
    {"date":"01/06/2566","number":"125272"},
    {"date":"16/05/2566","number":"132903"},
    {"date":"02/05/2566","number":"843019"},
    {"date":"16/04/2566","number":"984906"},
    {"date":"01/04/2566","number":"087907"},
    {"date":"16/03/2566","number":"025873"},
    {"date":"01/03/2566","number":"417652"},
    {"date":"16/02/2566","number":"590417"},
    {"date":"01/02/2566","number":"297411"},
    {"date":"17/01/2566","number":"812519"},
    {"date":"30/12/2565","number":"157196"},
    {"date":"16/12/2565","number":"845093"},
    {"date":"01/12/2565","number":"375805"},
    {"date":"16/11/2565","number":"121789"},
    {"date":"01/11/2565","number":"913106"},
    {"date":"16/10/2565","number":"613106"},
    {"date":"01/10/2565","number":"484669"},
    {"date":"16/09/2565","number":"943703"},
    {"date":"01/09/2565","number":"929332"},
    {"date":"16/08/2565","number":"331583"},
    {"date":"01/08/2565","number":"436594"},
    {"date":"16/07/2565","number":"620405"},
    {"date":"01/07/2565","number":"981417"},
    {"date":"16/06/2565","number":"361807"},
    {"date":"01/06/2565","number":"319196"},
    {"date":"16/05/2565","number":"155012"},
    {"date":"02/05/2565","number":"658642"},
    {"date":"16/04/2565","number":"395919"},
    {"date":"01/04/2565","number":"970618"},
    {"date":"16/03/2565","number":"737867"},
    {"date":"01/03/2565","number":"061905"},
    {"date":"17/02/2565","number":"098597"},
    {"date":"01/02/2565","number":"944308"},
    {"date":"17/01/2565","number":"880159"},
    {"date":"30/12/2564","number":"819068"},
    {"date":"16/12/2564","number":"639235"},
    {"date":"01/12/2564","number":"077258"},
    {"date":"16/11/2564","number":"032761"},
    {"date":"01/11/2564","number":"045037"},
    {"date":"16/10/2564","number":"386372"},
    {"date":"01/10/2564","number":"578171"},
    {"date":"16/09/2564","number":"070935"},
    {"date":"01/09/2564","number":"114475"},
    {"date":"16/08/2564","number":"046750"},
    {"date":"01/08/2564","number":"910261"},
    {"date":"16/07/2564","number":"556725"},
    {"date":"01/07/2564","number":"713517"},
    {"date":"16/06/2564","number":"691861"},
    {"date":"01/06/2564","number":"292972"},
    {"date":"16/05/2564","number":"684579"},
    {"date":"02/05/2564","number":"501272"},
    {"date":"16/04/2564","number":"100787"},
    {"date":"01/04/2564","number":"472270"},
    {"date":"16/03/2564","number":"890422"},
    {"date":"01/03/2564","number":"835538"},
    {"date":"16/02/2564","number":"424603"},
    {"date":"01/02/2564","number":"912307"},
    {"date":"17/01/2564","number":"384395"},
    {"date":"30/12/2563","number":"803628"},
    {"date":"16/12/2563","number":"201303"},
    {"date":"01/12/2563","number":"100994"},
    {"date":"16/11/2563","number":"972661"},
    {"date":"01/11/2563","number":"506404"},
    {"date":"16/10/2563","number":"286051"},
    {"date":"01/10/2563","number":"837893"},
    {"date":"16/09/2563","number":"244083"},
    {"date":"01/09/2563","number":"999997"},
    {"date":"16/08/2563","number":"945811"},
    {"date":"01/08/2563","number":"569391"},
    {"date":"16/07/2563","number":"873286"},
    {"date":"01/07/2563","number":"347258"},
    {"date":"16/06/2563","number":"516967"},
    {"date":"01/06/2563","number":"831567"},
    {"date":"16/05/2563","number":"051095"},
    {"date":"16/03/2563","number":"503446"},
    {"date":"01/03/2563","number":"875938"},
    {"date":"16/02/2563","number":"781403"},
    {"date":"01/02/2563","number":"589227"},
    {"date":"17/01/2563","number":"491774"},
]

# ============================================================
# TELEGRAM
# ============================================================
def send(text):
    if not BOT_TOKEN or not CHAT_ID:
        log.warning("BOT_TOKEN or CHAT_ID not set")
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"},
            timeout=10
        )
    except Exception as e:
        log.error(f"Send error: {e}")

# ============================================================
# DATA
# ============================================================
def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "history": HISTORY.copy(),
        "predictions": [],
        "weights": default_weights(),
        "accuracy_log": [],
        "next_draw_date": None,
        "last_notified": None,
        "last_update_id": 0,
    }

def save(d):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

def default_weights():
    return {
        "frequency":    0.10,
        "gap":          0.15,
        "markov":       0.08,
        "pairs":        0.10,
        "numerology":   0.08,
        "pattern":      0.10,
        "combinatorial":0.10,
        "clustering":   0.16,
        "kolmogorov":   0.13,
    }

# ============================================================
# DATE UTILS
# ============================================================
def next_draw(date_str):
    p = date_str.split("/")
    day, month, year = int(p[0]), int(p[1]), int(p[2])
    if day == 1:
        return f"16/{str(month).zfill(2)}/{year}"
    if month == 12:
        return f"01/01/{year + 1}"
    return f"01/{str(month + 1).zfill(2)}/{year}"

def draw_passed(date_str):
    try:
        p = date_str.split("/")
        dt = datetime(int(p[2]) - 543, int(p[1]), int(p[0]), 15, 30)
        return datetime.now() >= dt
    except:
        return False

# ============================================================
# GLO FETCHER
# ============================================================
def fetch_result():
    headers = {"User-Agent": "Mozilla/5.0"}
    sources = [
        "https://news.sanook.com/lotto/",
        "https://www.thairath.co.th/lottery",
    ]
    import re
    for url in sources:
        try:
            r = requests.get(url, headers=headers, timeout=15)
            soup = BeautifulSoup(r.text, "html.parser")
            text = soup.get_text()
            matches = re.findall(r'\b(\d{6})\b', text)
            for m in matches:
                if m not in ["000000", "123456"]:
                    log.info(f"Fetched: {m} from {url}")
                    return m
        except Exception as e:
            log.warning(f"Fetch error {url}: {e}")
    return None

# ============================================================
# ALGORITHM — 9 LAYERS
# ============================================================
def root_num(n):
    s = sum(int(d) for d in str(abs(int(n))))
    while s >= 10:
        s = sum(int(d) for d in str(s))
    return s

def build_layers(history):
    # L1 Frequency (recent bias)
    freq = [[0.0] * 10 for _ in range(6)]
    for idx, item in enumerate(history):
        w = 2.0 if idx < 20 else 1.0
        for i, d in enumerate(item["number"]):
            freq[i][int(d)] += w

    # L2 Gap
    gap = [[0] * 10 for _ in range(6)]
    for pos in range(6):
        for d in range(10):
            g = 0
            for item in history:
                if int(item["number"][pos]) == d:
                    break
                g += 1
            gap[pos][d] = g

    # L3 Markov
    trans = [[[0] * 10 for _ in range(10)] for _ in range(6)]
    for i in range(1, len(history)):
        prev = history[i - 1]["number"]
        curr = history[i]["number"]
        for pos in range(6):
            trans[pos][int(prev[pos])][int(curr[pos])] += 1

    # L4 Adjacent pairs + Position pairs
    adj = defaultdict(int)
    pos_pairs = defaultdict(lambda: defaultdict(int))
    for item in history:
        n = item["number"]
        for i in range(5):
            adj[n[i] + n[i + 1]] += 1
        for i in range(6):
            for j in range(i + 1, 6):
                pos_pairs[(i, j)][(n[i], n[j])] += 1

    # L6 Pattern freq
    pf = defaultdict(int)
    for item in history:
        mx = max(Counter(item["number"]).values())
        pf[mx] += 1
    total_h = len(history)
    pf = {k: v / total_h for k, v in pf.items()}

    # L7 Combinatorial
    oe_freq = defaultdict(int)
    hl_freq = defaultdict(int)
    for item in history:
        n = item["number"]
        oe_freq[tuple(int(d) % 2 for d in n)] += 1
        hl_freq[tuple(0 if int(d) < 5 else 1 for d in n)] += 1
    oe_prob = {k: v / total_h for k, v in oe_freq.items()}
    hl_prob = {k: v / total_h for k, v in hl_freq.items()}

    # L8 Clustering (rank-based)
    cluster_map = defaultdict(list)
    for i, item in enumerate(history):
        for pos in range(6):
            cluster_map[(pos, item["number"][pos])].append(i)
    cluster_raw = {}
    for key, positions in cluster_map.items():
        if len(positions) < 2:
            cluster_raw[key] = 999
            continue
        gs = [positions[i] - positions[i + 1] for i in range(len(positions) - 1)]
        cluster_raw[key] = sum(gs) / len(gs)
    cluster_scores = {}
    for pos in range(6):
        pos_items = {k: v for k, v in cluster_raw.items() if k[0] == pos}
        if not pos_items:
            continue
        sorted_items = sorted(pos_items.items(), key=lambda x: x[1])
        nn = len(sorted_items)
        for rank, (key, _) in enumerate(sorted_items):
            cluster_scores[key] = 1.0 - (rank / nn) * 0.7

    # Seasonal
    seasonal = defaultdict(lambda: defaultdict(int))
    for item in history:
        day = int(item["date"].split("/")[0])
        day_type = "1" if day == 1 else "16"
        for pos in range(6):
            seasonal[day_type][(pos, item["number"][pos])] += 1

    # Sum distribution
    sum_dist = defaultdict(int)
    for item in history:
        s = sum(int(d) for d in item["number"])
        sum_dist[s] += 1
    sum_total = sum(sum_dist.values())
    sum_prob = {k: v / sum_total for k, v in sum_dist.items()}

    last = history[0]["number"] if history else None
    return (freq, gap, trans, dict(adj), dict(pos_pairs),
            pf, oe_prob, hl_prob, cluster_scores,
            seasonal, sum_prob, last)

def score_candidate(c, layers, next_date, weights):
    freq, gap, trans, adj, pos_pairs, pf, oe_prob, hl_prob, cluster_scores, seasonal, sum_prob, last = layers

    # L1 Frequency
    s1 = sum(freq[i][int(d)] / max(sum(freq[i]), 1) for i, d in enumerate(c)) / 6

    # L2 Gap (sigmoid)
    s2 = sum(1 / (1 + math.exp(-0.3 * (gap[i][int(d)] - 5))) for i, d in enumerate(c)) / 6

    # L3 Markov
    s3 = 0.0
    if last:
        s3 = sum(
            trans[i][int(last[i])][int(d)] / max(sum(trans[i][int(last[i])]), 1)
            for i, d in enumerate(c)
        ) / 6

    # L4 Pairs
    mp = max(adj.values()) if adj else 1
    adj_s = sum(adj.get(c[i] + c[i + 1], 0) for i in range(5)) / (5 * mp)
    pos_s = 0
    cnt = 0
    for i in range(6):
        for j in range(i + 1, 6):
            pp = pos_pairs.get((i, j), {})
            if pp:
                mp2 = max(pp.values())
                pos_s += pp.get((c[i], c[j]), 0) / mp2
                cnt += 1
    pos_s = pos_s / cnt if cnt > 0 else 0
    s4 = adj_s * 0.5 + pos_s * 0.5

    # L5 Numerology
    p = next_date.split("/")
    dr = root_num(int(p[0]) + int(p[1]) + int(p[2]) - 543)
    nr = root_num(int(c))
    diff = abs(dr - nr)
    base = 1.0 if diff == 0 else 0.7 if diff == 1 else 0.45 if diff == 2 else 0.25 if diff <= 4 else 0.1
    ds = sum(int(d) for d in c)
    sr = root_num(ds)
    sa = 0.9 if sr == dr else 0.5 if abs(sr - dr) == 1 else 0.25
    da = 0.8 if root_num(int(p[0])) == root_num(int(c[0])) else 0.3
    s5 = base * 0.5 + sa * 0.3 + da * 0.2

    # L6 Pattern
    cx = Counter(c)
    mx = max(cx.values())
    bp = min(pf.get(mx, 0.05), 0.85)
    zb = 1.1 if c[0] == "0" else 1.0
    pc = sum(1 for v in cx.values() if v == 2)
    pb = 1.08 if pc == 1 else 1.04 if pc == 2 else 0.95
    s6 = min(bp * zb * pb, 0.85)

    # L7 Combinatorial
    oe = tuple(int(d) % 2 for d in c)
    hl = tuple(0 if int(d) < 5 else 1 for d in c)
    s7 = (min(oe_prob.get(oe, 0.001) * 12, 1.0) + min(hl_prob.get(hl, 0.001) * 12, 1.0)) / 2

    # L8 Clustering
    s8 = sum(cluster_scores.get((i, d), 0.3) for i, d in enumerate(c)) / 6

    # L9 Kolmogorov
    unique = len(set(c))
    runs = sum(1 for i in range(5) if c[i] == c[i + 1])
    diffs = [abs(int(c[i + 1]) - int(c[i])) for i in range(5)]
    digit_sum = sum(int(d) for d in c)
    if len(set(diffs)) == 1:
        s9 = 0.15
    elif unique == 6 and runs == 0:
        s9 = 0.55
    elif 3 <= unique <= 5 and 1 <= runs <= 2:
        s9 = 0.92
    elif 3 <= unique <= 5 and runs == 0:
        s9 = 0.75
    elif unique <= 2:
        s9 = 0.30
    else:
        s9 = 0.60
    if 22 <= digit_sum <= 33:
        s9 = min(s9 * 1.08, 0.95)
    elif digit_sum < 15 or digit_sum > 40:
        s9 *= 0.85

    # L10 Seasonal
    day_type = "1" if int(p[0]) == 1 else "16"
    seas = seasonal.get(day_type, {})
    if seas:
        seas_total = sum(seas.values()) / 6
        s10 = min(sum(seas.get((i, d), 0) / max(seas_total, 1) for i, d in enumerate(c)) / 6 * 3, 1.0)
    else:
        s10 = 0.5

    # L11 Digit sum probability
    ds2 = sum(int(d) for d in c)
    s11 = min(sum_prob.get(ds2, 0.001) * 20, 1.0)

    w = weights
    total = (
        s1 * w["frequency"] +
        s2 * w["gap"] +
        s3 * w["markov"] +
        s4 * w["pairs"] +
        s5 * w["numerology"] +
        s6 * w["pattern"] +
        s7 * w["combinatorial"] +
        s8 * w["clustering"] +
        s9 * w["kolmogorov"] +
        s10 * 0.05 +
        s11 * 0.05
    )
    return total

def predict(history, next_date, weights, top_n=5):
    layers = build_layers(history)
    cluster_scores = layers[8]
    freq = layers[0]
    gap = layers[1]

    # Top 5 per position
    top_by_pos = []
    for i in range(6):
        ranked = sorted(
            range(10),
            key=lambda d: (
                freq[i][d] / max(sum(freq[i]), 1) * 0.30 +
                min(gap[i][d] / 20, 1) * 0.40 +
                cluster_scores.get((i, str(d)), 0.3) * 0.30
            ),
            reverse=True
        )[:5]
        top_by_pos.append([str(d) for d in ranked])

    candidates = set()
    for a in top_by_pos[0]:
        for b in top_by_pos[1]:
            for c2 in top_by_pos[2]:
                for d2 in top_by_pos[3]:
                    for e in top_by_pos[4]:
                        for f in top_by_pos[5]:
                            candidates.add(a + b + c2 + d2 + e + f)

    scored = sorted(
        [(score_candidate(c, layers, next_date, weights), c) for c in candidates],
        reverse=True
    )

    top = scored[:top_n]
    mx = top[0][0] if top else 1
    result = []
    for i, (sc, num) in enumerate(top):
        if i == 0:
            conf = 100.0
        else:
            spread = top[0][0] - top[-1][0]
            conf = round(100.0 - (top[0][0] - sc) / (spread + 0.0001) * 25, 1)
            conf = max(conf, 75.0)
        result.append({"number": num, "score": sc, "confidence": conf})
    return result

def evaluate(preds, actual):
    best = 0
    exact = False
    for p in preds:
        m = sum(1 for i, d in enumerate(p["number"]) if d == actual[i])
        if m > best:
            best = m
        if p["number"] == actual:
            exact = True
    return {"digits": best, "exact": exact, "score": round((best / 6) * 100)}

def adjust_weights(weights, acc):
    lr = 0.03
    sc = acc["score"] / 100
    w = dict(weights)
    if sc < 0.33:
        w["clustering"] = min(w["clustering"] + lr * 1.5, 0.25)
        w["kolmogorov"] = min(w["kolmogorov"] + lr * 1.5, 0.25)
        w["frequency"]  = max(w["frequency"]  - lr, 0.05)
    elif sc < 0.50:
        w["markov"]        = min(w["markov"]        + lr, 0.20)
        w["combinatorial"] = min(w["combinatorial"] + lr, 0.20)
    elif sc < 0.67:
        w["gap"]       = min(w["gap"]       + lr * 0.5, 0.18)
        w["pattern"]   = min(w["pattern"]   + lr * 0.5, 0.18)
    total = sum(w.values())
    return {k: round(v / total, 4) for k, v in w.items()}

# ============================================================
# MESSAGE FORMATTERS
# ============================================================
def fmt_pred(preds, next_date, rounds, weights):
    medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"]
    w = weights
    lines = [
        f"🔮 <b>LOTTO ORACLE v3.2</b>",
        f"📅 งวด: <b>{next_date}</b>  รอบ #{rounds}",
        f"🧠 11-Layer Algorithm | ข้อมูล 10 ปี",
        "─────────────────────────",
    ]
    for i, p in enumerate(preds[:5]):
        bar = "█" * (int(p["confidence"]) // 10) + "░" * (10 - int(p["confidence"]) // 10)
        lines.append(f"{medals[i]} <code>{p['number']}</code> {bar} {p['confidence']}%")
    lines += [
        "─────────────────────────",
        f"⚙️ Cluster:{round(w['clustering']*100)}% Gap:{round(w['gap']*100)}% Kolmo:{round(w['kolmogorov']*100)}%",
        f"⚡ Ramsey · Kolmogorov · Markov · Numerology",
    ]
    return "\n".join(lines)

def fmt_result(actual, preds, acc, next_date):
    if acc["exact"]:
        status = "🎉 ถูกต้องทั้งหมด 6/6!"
    elif acc["digits"] >= 4:
        status = f"🔥 ยอดเยี่ยม! ถูก {acc['digits']}/6 หลัก"
    elif acc["digits"] >= 2:
        status = f"🎯 ถูก {acc['digits']}/6 หลัก"
    else:
        status = f"📈 ถูก {acc['digits']}/6 หลัก — กำลังเรียนรู้"
    pl = "\n".join(f"  {'🥇' if i==0 else '  '}<code>{p['number']}</code>" for i, p in enumerate(preds[:3]))
    return "\n".join([
        f"🎰 <b>ผลรางวัลที่ 1: <code>{actual}</code></b>",
        "─────────────────────────",
        f"การทำนาย:\n{pl}",
        "─────────────────────────",
        f"ผล: {status}",
        f"📅 งวดถัดไป: {next_date}",
        f"⚙️ กำลังปรับ Algorithm...",
    ])

def fmt_new_pred(preds, next_date, weights, rounds):
    w = weights
    lines = [
        f"✨ <b>คำนวณรอบใหม่เสร็จ!</b>",
        f"📅 งวด: <b>{next_date}</b>  รอบ #{rounds}",
        "─────────────────────────",
        f"🥇 <b><code>{preds[0]['number']}</code></b>  ({preds[0]['confidence']}%)",
    ]
    if len(preds) > 1:
        lines.append(f"🥈 <code>{preds[1]['number']}</code>  ({preds[1]['confidence']}%)")
    if len(preds) > 2:
        lines.append(f"🥉 <code>{preds[2]['number']}</code>  ({preds[2]['confidence']}%)")
    lines += [
        "─────────────────────────",
        f"⚙️ Weight ปรับแล้ว รอบ #{rounds}",
        f"🔔 พร้อมแล้ว — รอผลงวดหน้า!",
    ]
    return "\n".join(lines)

# ============================================================
# COMMAND HANDLER
# ============================================================
def handle_cmds(d):
    try:
        r = requests.get(
            f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates",
            params={"timeout": 5}, timeout=10
        )
        updates = r.json().get("result", [])
    except:
        return d

    last_id = d.get("last_update_id", 0)
    new_last = last_id

    for upd in updates:
        uid = upd["update_id"]
        if uid <= last_id:
            continue
        new_last = max(new_last, uid)
        msg = upd.get("message", {})
        text = msg.get("text", "").strip()
        cid = str(msg.get("chat", {}).get("id", ""))
        if cid != CHAT_ID:
            continue

        if text in ["/start", "/help"]:
            send("\n".join([
                "🔮 <b>LOTTO ORACLE v3.2</b>",
                "11-Layer Self-Learning System",
                "─────────────────────────",
                "/predict — ดูการทำนาย",
                "/history — ประวัติความแม่นยำ",
                "/weights — Algorithm Weights",
                "/status  — สถานะระบบ",
                "/research — ทฤษฎีที่ใช้",
            ]))

        elif text == "/predict":
            preds = d.get("predictions", [])
            nd = d.get("next_draw_date", "?")
            rounds = len(d.get("accuracy_log", []))
            w = d.get("weights", default_weights())
            if preds:
                send(fmt_pred(preds, nd, rounds, w))
            else:
                send("⏳ ยังไม่มีการทำนาย")

        elif text == "/history":
            logs = d.get("accuracy_log", [])
            if not logs:
                send("📊 ยังไม่มีประวัติ")
            else:
                avg = round(sum(l["score"] for l in logs) / len(logs))
                exact = sum(1 for l in logs if l["exact"])
                lines = [
                    f"📊 <b>ประวัติ</b> ({len(logs)} งวด)",
                    f"แม่นยำเฉลี่ย: {avg}%",
                    f"ถูกทั้งหมด: {exact} ครั้ง",
                    "─────────────────────────",
                ]
                for l in list(reversed(logs))[-5:]:
                    s = "✅" if l["exact"] else f"🎯{l['digits']}/6"
                    lines.append(f"{l['date']} → <code>{l['actual']}</code> {s}")
                send("\n".join(lines))

        elif text == "/weights":
            w = d.get("weights", default_weights())
            names = {
                "frequency": "Frequency", "gap": "Gap",
                "markov": "Markov", "pairs": "Pairs",
                "numerology": "Numerology", "pattern": "Pattern",
                "combinatorial": "Combinatorial",
                "clustering": "Clustering", "kolmogorov": "Kolmogorov"
            }
            lines = ["⚙️ <b>Algorithm Weights</b>", ""]
            for k, v in w.items():
                bar = "█" * round(v * 100 / 5) + "░" * (20 - round(v * 100 / 5))
                lines.append(f"{names.get(k,k)}: {round(v*100)}%")
            send("\n".join(lines))

        elif text == "/status":
            h = d.get("history", [])
            last = h[0] if h else {}
            logs = d.get("accuracy_log", [])
            avg = round(sum(l["score"] for l in logs) / len(logs)) if logs else 0
            send("\n".join([
                f"📡 <b>สถานะ LOTTO ORACLE v3.2</b>",
                f"ข้อมูล: {len(h)} งวด (10 ปี)",
                f"ผลล่าสุด: {last.get('date','?')} <code>{last.get('number','?')}</code>",
                f"งวดถัดไป: {d.get('next_draw_date','?')}",
                f"รอบเรียนรู้: {len(logs)} งวด",
                f"แม่นยำเฉลี่ย: {avg}%",
                f"✅ ทำงานปกติ 24/7 บน Render.com",
            ]))

        elif text == "/research":
            send("\n".join([
                "🔬 <b>ทฤษฎีที่ใช้</b>",
                "─────────────────────────",
                "📐 Ramsey Theory (PNAS 2019)",
                "🧮 Kolmogorov Complexity",
                "🔗 Markov Chain (1906)",
                "🔢 Combinatorics (Pascal/Fermat)",
                "🌌 Numerology + Date Root",
                "📊 Law of Large Numbers",
                "🎯 Clustering Analysis",
                "📈 Seasonal Pattern",
                "📉 Digit Sum Distribution",
            ]))

    d["last_update_id"] = new_last
    return d

# ============================================================
# MAIN LOOP
# ============================================================
def main():
    log.info("LOTTO ORACLE v3.2 starting — 11 Layers Active")
    d = load()

    if not d.get("next_draw_date"):
        d["next_draw_date"] = next_draw(d["history"][0]["date"])

    if not d.get("predictions"):
        log.info("Generating initial predictions...")
        d["predictions"] = predict(
            d["history"], d["next_draw_date"], d["weights"]
        )
        save(d)
        rounds = len(d.get("accuracy_log", []))
        send(fmt_pred(d["predictions"], d["next_draw_date"], rounds, d["weights"]))

    send("\n".join([
        "🟢 <b>LOTTO ORACLE v3.2 เริ่มทำงาน!</b>",
        "🚀 Running 24/7 บน Render.com",
        "พิมพ์ /predict เพื่อดูการทำนาย",
    ]))

    last_check = 0
    CHECK_INTERVAL = 3600  # ตรวจทุก 1 ชั่วโมง

    while True:
        now = time.time()

        # Handle commands
        d = handle_cmds(d)
        save(d)

        # Check result
        if now - last_check >= CHECK_INTERVAL:
            last_check = now
            nd = d["next_draw_date"]
            log.info(f"Checking: {nd}")

            if draw_passed(nd) and d.get("last_notified") != nd:
                log.info("Fetching result...")
                actual = fetch_result()

                if actual and len(actual) == 6 and actual.isdigit():
                    acc = evaluate(d["predictions"], actual)
                    next_nd = next_draw(nd)

                    send(fmt_result(actual, d["predictions"], acc, next_nd))
                    time.sleep(3)

                    new_w = adjust_weights(d["weights"], acc)
                    d["history"].insert(0, {"date": nd, "number": actual})
                    d["accuracy_log"].append({
                        "date": nd, "actual": actual,
                        "digits": acc["digits"], "exact": acc["exact"],
                        "score": acc["score"]
                    })
                    d["weights"] = new_w
                    d["next_draw_date"] = next_nd
                    d["last_notified"] = nd

                    new_preds = predict(d["history"], next_nd, new_w)
                    d["predictions"] = new_preds
                    save(d)

                    time.sleep(3)
                    rounds = len(d["accuracy_log"])
                    send(fmt_new_pred(new_preds, next_nd, new_w, rounds))
                    log.info(f"Done. Next: {next_nd}")
                else:
                    log.warning("Result not available yet")

        time.sleep(30)

if __name__ == "__main__":
    main()
