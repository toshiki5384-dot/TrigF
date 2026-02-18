import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import japanize_matplotlib

# --- 0. 図形描画関数 (変更なしのため省略・前のコードと同じものを使用) ---

def draw_figure(fig_type, params=None):
    fig, ax = plt.subplots(figsize=(3, 2.2), dpi=100)
    
    def get_label(key, default_val):
        if params and "labels" in params and key in params["labels"]:
            return params["labels"][key]
        return default_val

    # 1. 直角三角形
    if fig_type == "triangle_basic":
        base = params.get("base", 4)
        height = params.get("height", 3)
        ax.plot([0, base, base, 0], [0, 0, height, 0], 'k-', lw=1.5)
        
        sq_size = min(base, height) * 0.15
        rect = patches.Rectangle((base - sq_size, 0), sq_size, sq_size, fill=False, edgecolor='black', lw=0.8)
        ax.add_patch(rect)
        arc_size = min(base, height) * 0.3
        ax.add_patch(patches.Arc((0, 0), arc_size*2, arc_size*2, theta1=0, theta2=np.degrees(np.arctan2(height, base)), color='black'))

        lbl_b = get_label("b", f"{base}")
        lbl_h = get_label("h", f"{height}")
        hypot_val = int(np.sqrt(base**2 + height**2))
        lbl_c = get_label("c", f"{hypot_val}")

        if lbl_b: ax.text(base/2, -0.15*height, lbl_b, ha='center', fontsize=10)
        if lbl_h: ax.text(base + 0.1, height/2, lbl_h, va='center', ha='left', fontsize=10)
        if lbl_c: ax.text(base/2 - 0.2, height/2 + 0.2, lbl_c, fontsize=10, color='blue', ha='right')
        
        angle_rad = np.arctan2(height, base)
        txt_dist = arc_size * 1.4
        ax.text(txt_dist * np.cos(angle_rad/2), txt_dist * np.sin(angle_rad/2), r"$\theta$", fontsize=10, ha='center', va='center')
        
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_xlim(-0.5, base + 1.0)
        ax.set_ylim(-0.5, height + 0.5)

    # 2. 解説用直角三角形 (x, y, r)
    elif fig_type == "explanation_triangle":
        base, height = 4, 3
        ax.plot([0, base, base, 0], [0, 0, height, 0], 'k-', lw=1.5)
        ax.add_patch(patches.Rectangle((base-0.4, 0), 0.4, 0.4, fill=False))
        ax.add_patch(patches.Arc((0, 0), 1.5, 1.5, theta1=0, theta2=36.8, color='black'))
        ax.text(2, -0.6, "底辺 (x)", ha='center', fontsize=9)
        ax.text(4.2, 1.5, "高さ (y)", va='center', fontsize=9)
        ax.text(1.8, 1.8, "斜辺 (r)", fontsize=9, color='blue')
        ax.text(0.8, 0.25, r"$\theta$", fontsize=10)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_xlim(-0.5, 5.5)
        ax.set_ylim(-0.5, 4)

    # 3. 一般的な鋭角三角形 (正弦定理・面積用)
    elif fig_type == "triangle_general":
        A = np.array([0, 0])
        B = np.array([4, 0])
        C = np.array([2.5, 2.5]) 
        ax.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], 'k-', lw=1.5)
        ax.add_patch(patches.Arc(A, 1.0, 1.0, theta1=0, theta2=45, color='black'))
        ax.text(0.4, 0.15, r"$A$", fontsize=10)
        
        lbl_a = get_label("a", "a") # BC
        lbl_b = get_label("b", "b") # AC
        lbl_c = get_label("c", "c") # AB
        
        ax.text(3.4, 1.3, lbl_a, fontsize=10, color='blue')
        ax.text(1.0, 1.5, lbl_b, fontsize=10, color='blue')
        ax.text(2.0, -0.4, lbl_c, fontsize=10, color='blue', ha='center')
        
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(-0.5, 3)

    # 4. 鈍角三角形 (余弦定理用)
    elif fig_type == "triangle_obtuse":
        # Cが鈍角の三角形
        A = np.array([0, 0])
        B = np.array([4, 0])
        C = np.array([3, 1.5]) # これは鋭角だ、修正
        # A(0,0), B(4,0), C(-1, 2) のようにする
        A = np.array([0, 0])
        B = np.array([5, 0]) # 底辺c
        C = np.array([-1.5, 2.59]) # b=3, A=120度
        
        ax.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], 'k-', lw=1.5)
        
        # 角Aのアーチ
        ax.add_patch(patches.Arc(A, 1.5, 1.5, theta1=120, theta2=0, color='black')) # 逆向き注意だが簡易表示
        ax.text(0.2, 0.5, r"$A$", fontsize=10)
        
        lbl_a = get_label("a", "a")
        lbl_b = get_label("b", "b")
        lbl_c = get_label("c", "c")
        
        ax.text(1.5, 1.5, lbl_a, fontsize=10, color='blue') # BC
        ax.text(-1.0, 1.2, lbl_b, fontsize=10, color='blue') # AC
        ax.text(2.5, -0.4, lbl_c, fontsize=10, color='blue', ha='center') # AB
        
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_xlim(-2, 5.5)
        ax.set_ylim(-0.5, 3)

    # 5. 正四角錐
    elif fig_type == "pyramid":
        A, B = [-1, -0.5], [1, -0.5]
        C, D = [1.5, 0.5], [-0.5, 0.5]
        P = [0.25, 2]
        
        ax.plot([A[0], B[0], P[0], A[0]], [A[1], B[1], P[1], A[1]], 'k-', lw=1.5) 
        ax.plot([B[0], C[0], P[0]], [B[1], C[1], P[1]], 'k-', lw=1.5) 
        ax.plot([A[0], D[0], P[0]], [A[1], D[1], P[1]], 'k--', lw=1, alpha=0.5) 
        ax.plot([D[0], C[0]], [D[1], C[1]], 'k--', lw=1, alpha=0.5) 
        
        H = [0.25, 0] 
        ax.plot([P[0], H[0]], [P[1], H[1]], 'r--', lw=1.5) 
        
        lbl_edge = get_label("edge", "edge")
        ax.text(-0.8, 0.8, lbl_edge, fontsize=9)
        lbl_h = get_label("h", "h")
        ax.text(0.4, 1.0, lbl_h, color='red', fontsize=9)
        
        ax.set_aspect('equal')
        ax.axis('off')

    # 6. 直方体 (Box)
    elif fig_type == "box":
        # 簡易的な直方体描画
        # 前面
        ax.plot([0, 3, 3, 0, 0], [0, 0, 2, 2, 0], 'k-', lw=1.5)
        # 後面
        ax.plot([1, 4, 4, 1, 1], [1, 1, 3, 3, 1], 'k--', lw=1, alpha=0.5)
        # 稜線
        ax.plot([0, 1], [2, 3], 'k-', lw=1.5)
        ax.plot([3, 4], [2, 3], 'k-', lw=1.5)
        ax.plot([3, 4], [0, 1], 'k-', lw=1.5)
        ax.plot([0, 1], [0, 1], 'k--', lw=1, alpha=0.5)
        
        # 対角線 (左下前 -> 右上後)
        ax.plot([0, 4], [0, 3], 'r--', lw=1.5)
        
        lbl_a = get_label("a", "a") # 横
        lbl_b = get_label("b", "b") # 奥行き
        lbl_c = get_label("c", "c") # 高さ
        
        ax.text(1.5, -0.3, lbl_a, ha='center', fontsize=9)
        ax.text(3.7, 0.3, lbl_b, ha='center', fontsize=9)
        ax.text(-0.3, 1, lbl_c, va='center', fontsize=9)
        
        ax.set_aspect('equal')
        ax.axis('off')

    # 7. ビル測量
    elif fig_type == "building":
        lbl_h = get_label("h", "? (h)")
        h = 10 * np.sqrt(3)
        ax.plot([0, 10, 10, 0], [0, 0, h, 0], 'k-', lw=1.5)
        ax.plot([10, 10], [0, h], 'b-', lw=3, alpha=0.3)
        ax.add_patch(patches.Arc((0, 0), 4, 4, theta1=0, theta2=60, color='blue'))
        ax.text(5, -2, "10m", ha='center', fontsize=9)
        ax.text(2.5, 1.0, r"$60^\circ$", fontsize=9)
        ax.text(10.5, 5, lbl_h, color='red', fontsize=9, ha='left')
        ax.set_aspect('equal')
        ax.axis('off')

    # 8. 単位円
    elif fig_type == "unit_circle_obtuse":
        angle_deg = params.get("angle", 120)
        angle_rad = np.radians(angle_deg)
        theta = np.linspace(0, 2*np.pi, 100)
        ax.plot(np.cos(theta), np.sin(theta), 'gray', alpha=0.5, lw=1)
        ax.axhline(0, color='black', lw=0.8)
        ax.axvline(0, color='black', lw=0.8)
        x, y = np.cos(angle_rad), np.sin(angle_rad)
        ax.plot([0, x], [0, y], 'r-', lw=1.5)
        ax.plot(x, y, 'ro', ms=4)
        lbl_p = get_label("p", "P")
        ax.text(x*1.2, y*1.1, lbl_p, fontsize=9, ha='center')
        arc_scale = 0.3
        ax.add_patch(patches.Arc((0, 0), arc_scale*2, arc_scale*2, theta1=0, theta2=angle_deg, color='blue', lw=1))
        mid_angle = angle_rad / 2
        lbl_dist = arc_scale * 1.5
        ax.text(lbl_dist*np.cos(mid_angle), lbl_dist*np.sin(mid_angle), f"{angle_deg}" + r"$^\circ$", fontsize=8, ha='center', va='center')
        ax.set_aspect('equal')
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.3, 1.3)
        ax.axis('off')

    # 9. 一次関数
    elif fig_type == "graph_linear":
        x = np.linspace(-0.5, 2.5, 10)
        y = 2*x + 1
        ax.plot(x, y, 'b-', label='y=2x+1', lw=1.5)
        ax.axhline(0, color='black', lw=0.8)
        ax.axvline(0, color='black', lw=0.8)
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.plot([1, 2, 2], [3, 3, 5], 'k--', lw=1)
        ax.text(1.5, 2.8, "1", ha='center', fontsize=8)
        ax.text(2.1, 4, "2", ha='left', fontsize=8)
        lbl_slope = get_label("slope", "slope=2")
        ax.text(0.5, 4.5, lbl_slope, fontsize=9)
    return fig

# --- 1. データセット (v8と同じ内容) ---
problems = [
    # ---------------- Theme 1: sin, cos の基本 ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】座標と三角比",
        "question": "点 $P(3, 4)$ を通る動径について、$\\sin \\theta$ の値は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 3, "height": 4, "labels": {"c": "?", "b": "3", "h": "4"}},
        "type": "math_choice",
        "choices": ["\\frac{3}{5}", "\\frac{4}{5}", "\\frac{3}{4}", "\\frac{4}{3}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n斜辺 $r = \\sqrt{3^2+4^2} = 5$。\n$\\sin \\theta = \\frac{y}{r} = \\frac{4}{5}$ です。",
        "hints": ["斜辺 $r$ を求めて、$\\frac{y}{r}$ を計算します。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】sinとcosの読み取り",
        "question": "直角三角形において、斜辺が $10$、高さが $6$ のとき、$\\sin A$ は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 8, "height": 6, "labels": {"c": "10", "h": "6", "b": ""}},
        "type": "math_choice",
        "choices": ["0.6", "0.8", "0.75", "1.33"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$\\sin A = \\frac{\\text{高さ}}{\\text{斜辺}} = \\frac{6}{10} = 0.6$ です。",
        "hints": ["高さ $\\div$ 斜辺 です。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】cosの定義",
        "question": "直角三角形で、$\\frac{\\text{底辺}}{\\text{斜辺}}$ で表される三角比は [ A ] である。（英字3文字）",
        "fig_type": "explanation_triangle", "fig_params": {},
        "type": "text_input",
        "answer": "cos",
        "explanation": "**【解説】**\n底辺に関係するのはコサイン（cos）です。",
        "hints": ["Cから始まります。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】三平方の計算",
        "question": "斜辺が $13$、他の一辺が $5$ の直角三角形の、残りの辺の長さは？",
        "fig_type": "triangle_basic", "fig_params": {"base": 12, "height": 5, "labels": {"c": "13", "h": "5", "b": "?"}},
        "type": "math_choice",
        "choices": ["8", "11", "12", "\\sqrt{194}"],
        "answer_index": 2,
        "explanation": "**【解説】**\n$x^2 + 5^2 = 13^2 \\to x^2 = 169 - 25 = 144$。",
        "hints": ["$169 - 25$ を計算します。"]
    },
    # ---------------- Theme 2: 正接(tan)の基本 ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】傾きの計算",
        "question": "直線 $y = \\sqrt{3}x + 2$ が $x$軸の正の向きとなす角 $\\theta$ は何度か？",
        "fig_type": "graph_linear", "fig_params": {"labels": {"slope": "√3"}},
        "type": "math_choice",
        "choices": ["30^\\circ", "45^\\circ", "60^\\circ", "120^\\circ"],
        "answer_index": 2,
        "explanation": "**【解説】**\n直線の傾きは $\\tan \\theta$ と等しくなります。",
        "hints": ["傾き = $\\sqrt{3}$ です。", "$\\tan$ が $\\sqrt{3}$ になる角度を思い出そう。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】タンジェントの値",
        "question": "$\\tan 45^\\circ$ の値は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 1, "height": 1},
        "type": "math_choice",
        "choices": ["\\frac{1}{\\sqrt{3}}", "1", "\\sqrt{3}", "\\frac{1}{2}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$45^\\circ$ の直角三角形は直角二等辺三角形（$1:1:\\sqrt{2}$）です。",
        "hints": ["底辺と高さが同じ長さになります。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】tanの定義",
        "question": "直角三角形において、$\\tan A = \\frac{\\text{高さ}}{\\text{[ A ]}}$ である。",
        "fig_type": "triangle_basic", "fig_params": {"base": 4, "height": 3, "labels": {"b": "?", "h": "高さ", "c": ""}},
        "type": "text_input",
        "answer": "底辺",
        "explanation": "**【解説】**\nタンジェントは「底辺」に対する高さの割合です。",
        "hints": ["分母に来る辺です。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】傾きの意味",
        "question": "傾きが $1$ のグラフはどれか？",
        "fig_type": "graph_linear", "fig_params": {"labels": {"slope": "1"}},
        "type": "math_choice",
        "choices": ["y=x", "y=2x", "y=-x", "y=0.5x"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$y=x$ は $x$ が1増えると $y$ も1増えるので、傾き1です。",
        "hints": ["xの前の数字が1です。"]
    },
    # ---------------- Theme 3: 正接(tan)の利用 ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】木の高さ",
        "question": "ある木から $10m$ 離れた地点から木の先端を見上げると $30^\\circ$ であった。木の高さは何mか？",
        "fig_type": "building", "fig_params": {"labels": {"h": "?"}},
        "type": "math_choice",
        "choices": ["10\\sqrt{3}", "\\frac{10}{\\sqrt{3}}", "5", "5\\sqrt{3}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n高さ $h = 10 \\times \\tan 30^\\circ$。",
        "hints": ["$h = \\text{底辺} \\times \\tan \\theta$"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】影の長さ",
        "question": "高さ $2m$ の棒が地面に垂直に立っている。太陽の高度が $45^\\circ$ のとき、影の長さは何mか？",
        "fig_type": "triangle_basic", "fig_params": {"base": 2, "height": 2, "labels": {"h": "2", "b": "?"}},
        "type": "math_choice",
        "choices": ["1m", "2m", "\\sqrt{2}m", "2\\sqrt{3}m"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$45^\\circ$ のときは底辺（影）と高さ（棒）が同じ長さになります。",
        "hints": ["直角二等辺三角形になります。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】測量の基本",
        "question": "水平面より上にある点を見るとき、視線と水平面のなす角を [ A ] 角という。",
        "fig_type": "building", "fig_params": {"labels": {"h": ""}}, 
        "type": "text_input",
        "answer": "仰",
        "explanation": "**【解説】**\n上を見る角を「仰角（ぎょうかく）」、下を見る角を「俯角（ふかく）」といいます。",
        "hints": ["「仰ぐ（あおぐ）」という漢字を使います。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】縮図",
        "question": "実際の長さの $\\frac{1}{100}$ で描かれた地図上の長さが $5cm$ のとき、実際の距離は？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"b": "5cm", "c": "?m"}},
        "type": "math_choice",
        "choices": ["50cm", "5m", "50m", "500m"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$5cm \\times 100 = 500cm = 5m$ です。",
        "hints": ["100倍してcmをmに直します。"]
    },

    

    # ---------------- Theme 4: 相互関係①（基礎） ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】sinからcosを求める",
        "question": "$\\theta$ が鋭角で、$\\sin \\theta = \\frac{1}{3}$ のとき、$\\cos \\theta$ の値は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 2.82, "height": 1, "labels": {"c": "3", "h": "1", "b": "?"}},
        "type": "math_choice",
        "choices": ["\\frac{2}{3}", "\\frac{2\\sqrt{2}}{3}", "\\frac{8}{9}", "\\frac{\\sqrt{2}}{3}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$\\cos^2 \\theta = 1 - (\\frac{1}{3})^2 = \\frac{8}{9}$。",
        "hints": ["2乗して1から引き、ルートをつけます。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】tanを求める",
        "question": "$\\sin A = \\frac{3}{5}, \\cos A = \\frac{4}{5}$ のとき、$\\tan A$ は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 4, "height": 3, "labels": {"c": "5", "h": "3", "b": "4"}},
        "type": "math_choice",
        "choices": ["\\frac{3}{4}", "\\frac{4}{3}", "\\frac{3}{5}", "\\frac{4}{5}"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$\\tan A = \\frac{\\sin A}{\\cos A} = \\frac{3/5}{4/5} = \\frac{3}{4}$ です。",
        "hints": ["$\\frac{\\sin}{\\cos}$ を計算します。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】相互関係式",
        "question": "$\\sin^2 \\theta + \\cos^2 \\theta = [ A ]$ （半角数字1文字）",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 45},
        "type": "text_input",
        "answer": "1",
        "explanation": "**【解説】**\n単位円上の点 $(x, y)$ について $x^2+y^2=1$ が成り立つことと同じです。",
        "hints": ["足すといくつになる？"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】分数の計算",
        "question": "$1 - \\frac{9}{25}$ の計算結果は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 4, "height": 3},
        "type": "math_choice",
        "choices": ["\\frac{16}{25}", "\\frac{14}{25}", "\\frac{4}{5}", "\\frac{9}{16}"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$1 = \\frac{25}{25}$ なので、$\\frac{25-9}{25} = \\frac{16}{25}$ です。",
        "hints": ["通分して引き算します。"]
    },

    # ---------------- Theme 5: 相互関係②（応用） ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】式の展開",
        "question": "$(1 + \\sin \\theta)(1 - \\sin \\theta)$ を簡単にすると？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 30},
        "type": "math_choice",
        "choices": ["1", "\\sin^2 \\theta", "\\cos^2 \\theta", "2\\sin \\theta"],
        "answer_index": 2,
        "explanation": "**【解説】**\n展開すると $1 - \\sin^2 \\theta$。\n相互関係より $1 - \\sin^2 \\theta = \\cos^2 \\theta$ です。",
        "hints": ["$(a+b)(a-b) = a^2 - b^2$ の形です。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】tanからcosを求める",
        "question": "$\\tan \\theta = 2$ のとき、$\\cos^2 \\theta$ の値は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 1, "height": 2, "labels": {"h": "2", "b": "1"}},
        "type": "math_choice",
        "choices": ["\\frac{1}{5}", "\\frac{1}{3}", "\\frac{4}{5}", "\\frac{1}{2}"],
        "answer_index": 0,
        "explanation": "**【解説】**\n公式 $1 + \\tan^2 \\theta = \\frac{1}{\\cos^2 \\theta}$ を使います。",
        "hints": ["$1 + \\tan^2$ の公式を使います。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】第3の公式",
        "question": "$1 + \\tan^2 \\theta = \\frac{1}{[ A ]^2 \\theta}$ （英字3文字）",
        "fig_type": "triangle_basic", "fig_params": {},
        "type": "text_input",
        "answer": "cos",
        "explanation": "**【解説】**\nタンジェントとコサインを結ぶ公式です。",
        "hints": ["分母に来るのは sin, cos どっち？"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】文字式の展開",
        "question": "$(x+y)^2$ の展開式は？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"a": "x", "b": "y"}},
        "type": "math_choice",
        "choices": ["x^2 + y^2", "x^2 + 2xy + y^2", "x^2 + xy + y^2", "x^2 - y^2"],
        "answer_index": 1,
        "explanation": "**【解説】**\n真ん中の $2xy$ を忘れないようにしましょう。",
        "hints": ["2倍の積が入ります。"]
    },

    # ---------------- Theme 6: 鈍角の三角比①（値） ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】135°の値",
        "question": "$\\sin 135^\\circ$ の値は？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 135},
        "type": "math_choice",
        "choices": ["\\frac{1}{2}", "\\frac{\\sqrt{3}}{2}", "\\frac{1}{\\sqrt{2}}", "-\\frac{1}{\\sqrt{2}}"],
        "answer_index": 2,
        "explanation": "**【解説】**\n$135^\\circ$ は $45^\\circ$ のペアです。第2象限でも $\\sin$ (高さ) はプラスなので、$\\frac{1}{\\sqrt{2}}$。",
        "hints": ["$45^\\circ$ と同じ値になります。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】150°の値",
        "question": "$\\cos 150^\\circ$ の値は？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 150},
        "type": "math_choice",
        "choices": ["-\\frac{1}{2}", "-\\frac{\\sqrt{3}}{2}", "\\frac{\\sqrt{3}}{2}", "-\\frac{1}{\\sqrt{2}}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$150^\\circ$ は $30^\\circ$ のペア。第2象限なので $\\cos$ はマイナス。$-\\frac{\\sqrt{3}}{2}$ です。",
        "hints": ["30度と同じ数字で、符号はマイナスです。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】180°-θ",
        "question": "$\\sin(180^\\circ - \\theta)$ はどれと等しいか？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 120},
        "type": "math_choice",
        "choices": ["\\sin \\theta", "-\\sin \\theta", "\\cos \\theta", "-\\cos \\theta"],
        "answer_index": 0,
        "explanation": "**【解説】**\n高さ($\\sin$)は左右対称なので、符号も含めて同じになります。",
        "hints": ["高さは変わりません。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】補角",
        "question": "一直線の角度は $180^\\circ$ である。$60^\\circ$ の反対側の角は？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 120},
        "type": "math_choice",
        "choices": ["90^\\circ", "100^\\circ", "120^\\circ", "300^\\circ"],
        "answer_index": 2,
        "explanation": "**【解説】**\n$180 - 60 = 120$ です。",
        "hints": ["180から引きます。"]
    },

    # ---------------- Theme 7: 鈍角の三角比②（方程式） ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】方程式",
        "question": "$0^\\circ \\le \\theta \\le 180^\\circ$ のとき、$\\cos \\theta = -\\frac{1}{2}$ を満たす $\\theta$ は？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 120, "labels": {"p": "?"}},
        "type": "math_choice",
        "choices": ["60^\\circ", "120^\\circ", "150^\\circ", "135^\\circ"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$\\cos$ がマイナスなので鈍角です。大きさは $1/2$ ($60^\\circ$系) なので、$180-60=120^\\circ$。",
        "hints": ["x座標がマイナス0.5になる角度です。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】tanの方程式",
        "question": "$\\tan \\theta = -1$ ($0^\\circ \\le \\theta \\le 180^\\circ$) の解は？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 135},
        "type": "math_choice",
        "choices": ["45^\\circ", "135^\\circ", "90^\\circ", "120^\\circ"],
        "answer_index": 1,
        "explanation": "**【解説】**\n傾きが $-1$ なので、$45^\\circ$ の反対側、$135^\\circ$ です。",
        "hints": ["傾きがマイナスなので鈍角です。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】存在範囲",
        "question": "$0^\\circ \\le \\theta \\le 180^\\circ$ のとき、$\\cos \\theta$ がとりうる値の範囲は？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 180},
        "type": "math_choice",
        "choices": ["0 から 1", "-1 から 1", "-1 から 0", "1以上"],
        "answer_index": 1,
        "explanation": "**【解説】**\n単位円の $x$ 座標は、右端 $1$ から左端 $-1$ まで動きます。",
        "hints": ["最大値は1、最小値は-1です。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】不等号",
        "question": "「$x$ は $-1$ 以上 $1$ 以下」を表す式は？",
        "fig_type": "graph_linear", "fig_params": {},
        "type": "math_choice",
        "choices": ["-1 < x < 1", "-1 <= x <= 1", "x >= -1", "x <= 1"],
        "answer_index": 1,
        "explanation": "**【解説】**\n「以上・以下」はイコールを含みます。",
        "hints": ["イコールがついているものを選びます。"]
    },

    # ---------------- Theme 8: 正弦定理 ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】外接円の半径",
        "question": "$a=10, A=30^\\circ$ のとき、外接円の半径 $R$ は？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"a": "10", "c": "", "b": ""}},
        "type": "math_choice",
        "choices": ["5", "10", "20", "10\\sqrt{3}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n正弦定理 $\\frac{a}{\\sin A} = 2R$ より、$\\frac{10}{1/2} = 20 = 2R$。\nよって $R=10$。",
        "hints": ["$\\frac{10}{\\sin 30^\\circ}$ は直径(2R)になります。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】辺を求める",
        "question": "$\\triangle ABC$ で $b=4\\sqrt{2}, B=45^\\circ, C=60^\\circ$ のとき、辺 $c$ は？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"b": "4√2", "c": "?"}},
        "type": "math_choice",
        "choices": ["4", "4\\sqrt{3}", "8", "4\\sqrt{6}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$\\frac{c}{\\sin 60^\\circ} = \\frac{4\\sqrt{2}}{\\sin 45^\\circ}$ より $c=4\\sqrt{3}$。",
        "hints": ["比の式を作ります。$c$ と $\\sin 60^\\circ$ がペアです。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】公式の形",
        "question": "正弦定理の式に含まれる $R$ は何の半径か？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 90},
        "type": "text_input",
        "answer": "外接円",
        "explanation": "**【解説】**\n三角形の3つの頂点を通る「外接円」の半径です。",
        "hints": ["外側に接する円です。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】円の性質",
        "question": "円周上の点と中心を結ぶ線の長さを何というか？",
        "fig_type": "unit_circle_obtuse", "fig_params": {},
        "type": "text_input",
        "answer": "半径",
        "explanation": "**【解説】**\n基本用語ですが重要です。",
        "hints": ["直径の半分です。"]
    },

    # ---------------- Theme 9: 余弦定理①（辺） ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】辺の計算",
        "question": "$b=3, c=4, A=60^\\circ$ のとき、$a^2$ の値は？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"b": "3", "c": "4", "a": "?"}},
        "type": "math_choice",
        "choices": ["13", "25", "37", "19"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$a^2 = 9 + 16 - 2(3)(4)(1/2) = 25 - 12 = 13$。",
        "hints": ["$3^2 + 4^2 - \\dots$ を計算します。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】鈍角の場合",
        "question": "$a=3, b=5, C=120^\\circ$ のとき、辺 $c$ は？",
        "fig_type": "triangle_obtuse", "fig_params": {"labels": {"a": "3", "b": "5", "c": "?"}},
        "type": "math_choice",
        "choices": ["7", "8", "\\sqrt{19}", "\\sqrt{49}"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$c^2 = 9 + 25 - 2(3)(5)(-1/2) = 34 + 15 = 49$。",
        "hints": ["$\\cos 120^\\circ$ がマイナスになるので、引き算が足し算になります。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】使いどころ",
        "question": "「2辺とその間の角」から、残りの辺を求める定理は [ A ] 定理。",
        "fig_type": "triangle_general", "fig_params": {"labels": {"b": "○", "c": "○", "a": "?"}},
        "type": "text_input",
        "answer": "余弦",
        "explanation": "**【解説】**\n挟む角がわかれば対辺が求まるのが余弦定理です。",
        "hints": ["コサインを使う定理です。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】展開",
        "question": "$(3\\sqrt{2})^2$ の値は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 4.24, "height": 4.24},
        "type": "math_choice",
        "choices": ["6", "12", "18", "9"],
        "answer_index": 2,
        "explanation": "**【解説】**\n$3^2 \\times (\\sqrt{2})^2 = 9 \\times 2 = 18$。",
        "hints": ["3も2乗、ルート2も2乗します。"]
    },

    # ---------------- Theme 10: 余弦定理②（角） ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】角を求める",
        "question": "3辺が $a=7, b=5, c=3$ のとき、角 $A$ は何度か？",
        "fig_type": "triangle_obtuse", "fig_params": {"labels": {"a": "7", "b": "5", "c": "3"}},
        "type": "math_choice",
        "choices": ["60^\\circ", "120^\\circ", "150^\\circ", "90^\\circ"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$\\cos A = \\frac{25+9-49}{30} = -\\frac{1}{2}$。よって $120^\\circ$。",
        "hints": ["分子は $b^2+c^2-a^2$ です。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】cosの値",
        "question": "3辺が $2, 3, 4$ の三角形の最大角の $\\cos$ の値は？",
        "fig_type": "triangle_obtuse", "fig_params": {"labels": {"a": "4", "b": "3", "c": "2"}},
        "type": "math_choice",
        "choices": ["\\frac{1}{4}", "-\\frac{1}{4}", "\\frac{7}{8}", "-\\frac{1}{3}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$\\cos \\theta = \\frac{4+9-16}{12} = -\\frac{1}{4}$。",
        "hints": ["一番長い辺 $4$ を引く側($a$)にします。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】変形公式",
        "question": "余弦定理を変形した式 $\\cos A = \\frac{b^2+c^2-a^2}{[ A ]bc}$。分母の係数は？",
        "fig_type": "explanation_triangle", "fig_params": {},
        "type": "math_choice",
        "choices": ["1", "2", "3", "4"],
        "answer_index": 1,
        "explanation": "**【解説】**\n分母は $2bc$ です。",
        "hints": ["展開公式の 2ab と似ています。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】最大辺と最大角",
        "question": "三角形において、最も長い辺の向かいにある角は、最も[ A ]。",
        "fig_type": "triangle_obtuse", "fig_params": {"labels": {"a": "長", "b": "短"}},
        "type": "text_input",
        "answer": "大きい",
        "explanation": "**【解説】**\n辺が長いほど、口（角）も大きく開きます。",
        "hints": ["大・小どっち？"]
    },

    # ---------------- Theme 11: 三角形の決定 ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】三角形の形状",
        "question": "三角形の3辺が $3, 4, 5$ のとき、この三角形は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 4, "height": 3, "labels": {"c": "5"}},
        "type": "math_choice",
        "choices": ["鋭角三角形", "直角三角形", "鈍角三角形", "二等辺三角形"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$3^2+4^2 = 25$ が成り立つので直角三角形です。",
        "hints": ["三平方の定理が成り立つか確認します。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】鋭角・鈍角の判定",
        "question": "$a^2 > b^2 + c^2$ が成り立つとき、角 $A$ は？",
        "fig_type": "triangle_obtuse", "fig_params": {},
        "type": "math_choice",
        "choices": ["鋭角 (<90)", "直角 (=90)", "鈍角 (>90)"],
        "answer_index": 2,
        "explanation": "**【解説】**\n対辺 $a$ が三平方の時より長いので、鈍角です。",
        "hints": ["口が大きく開いているイメージです。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】成立条件",
        "question": "長さ $2, 3, 6$ の棒を使って三角形は作れるか？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"a": "6", "b": "3", "c": "2"}},
        "type": "math_choice",
        "choices": ["作れる", "作れない"],
        "answer_index": 1,
        "explanation": "**【解説】**\n最大辺 $6$ は他の和 $5$ より大きいため作れません。",
        "hints": ["一番長い辺が、他の2つの合計より短くないといけません。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】二等辺三角形",
        "question": "二等辺三角形の底角は[ A ]。",
        "fig_type": "triangle_basic", "fig_params": {"base": 3, "height": 3},
        "type": "text_input",
        "answer": "等しい",
        "explanation": "**【解説】**\n2つの底角の大きさは同じになります。",
        "hints": ["同じ、等しい。"]
    },

    # ---------------- Theme 12: 三角形の面積① ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】面積計算",
        "question": "$b=4, c=5, A=30^\\circ$ の三角形の面積は？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"b": "4", "c": "5"}},
        "type": "math_choice",
        "choices": ["5", "10", "10\\sqrt{3}", "20"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$S = \\frac{1}{2} \\times 4 \\times 5 \\times \\sin 30^\\circ = 5$。",
        "hints": ["$S = \\frac{1}{2}bc \\sin A$ です。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】公式の確認",
        "question": "面積公式 $S = \\frac{1}{2}bc \\sin A$ で、$\\sin A$ が使われる理由は？",
        "fig_type": "triangle_general", "fig_params": {},
        "type": "math_choice",
        "choices": ["底辺を求めるため", "高さを求めるため", "斜辺を求めるため"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$b \\times \\sin A$ が「高さ」になるからです。",
        "hints": ["面積には「高さ」が必要です。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】sinの値",
        "question": "面積を求めるとき、$\\sin 90^\\circ$ の値はいくつか？",
        "fig_type": "unit_circle_obtuse", "fig_params": {"angle": 90},
        "type": "text_input",
        "answer": "1",
        "explanation": "**【解説】**\n$\\sin 90^\\circ = 1$。",
        "hints": ["数字の1です。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】面積",
        "question": "底辺3、高さ4の三角形の面積は？",
        "fig_type": "triangle_basic", "fig_params": {"base": 3, "height": 4, "labels": {"b": "3", "h": "4"}},
        "type": "math_choice",
        "choices": ["6", "12", "7"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$3 \\times 4 \\div 2 = 6$。",
        "hints": ["2で割るのを忘れずに。"]
    },

    # ---------------- Theme 13: 三角形の面積②（応用） ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】鈍角の面積",
        "question": "$a=3, b=2, C=150^\\circ$ の面積は？",
        "fig_type": "triangle_obtuse", "fig_params": {"labels": {"a": "3", "b": "2"}},
        "type": "math_choice",
        "choices": ["\\frac{3}{2}", "\\frac{3\\sqrt{3}}{2}", "3", "1.5"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$S = \\frac{1}{2} \\times 3 \\times 2 \\times \\sin 150^\\circ = \\frac{3}{2}$。",
        "hints": ["$\\sin 150^\\circ = \\frac{1}{2}$ です。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】平行四辺形",
        "question": "隣り合う2辺が $4, 5$ で、その間の角が $60^\\circ$ の平行四辺形の面積は？",
        "fig_type": "triangle_general", "fig_params": {"labels": {"b": "4", "c": "5"}},
        "type": "math_choice",
        "choices": ["$10\\sqrt{3}$", "$5\\sqrt{3}$", "10", "20"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$4 \\times 5 \\times \\sin 60^\\circ = 10\\sqrt{3}$。",
        "hints": ["三角形の面積の2倍です。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】ヘロンの公式",
        "question": "3辺の長さだけから面積を求める公式を「[ A ]の公式」という。",
        "fig_type": "triangle_general", "fig_params": {"labels": {"a": "a", "b": "b", "c": "c"}},
        "type": "text_input",
        "answer": "ヘロン",
        "explanation": "**【解説】**\n鳥の名前と同じ「ヘロンの公式」です。",
        "hints": ["カタカナ3文字。鳥の名前と同じです。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】特別な直角三角形",
        "question": "1辺が2の正三角形の高さは？",
        "fig_type": "triangle_basic", "fig_params": {"base": 1, "height": 1.73},
        "type": "math_choice",
        "choices": ["1", "\\sqrt{3}", "2", "\\sqrt{2}"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$1:2:\\sqrt{3}$ の比を使います。",
        "hints": ["半分に切ると $1:2:\\sqrt{3}$ になります。"]
    },

    # ---------------- Theme 14: 空間図形① ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】立方体の対角線",
        "question": "1辺が $a$ の立方体の対角線の長さは？",
        "fig_type": "box", "fig_params": {"labels": {"a": "a", "b": "a", "c": "a"}},
        "type": "math_choice",
        "choices": ["$\\sqrt{2}a$", "$\\sqrt{3}a$", "$2a$", "$3a$"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$\\sqrt{a^2+a^2+a^2} = \\sqrt{3}a$。",
        "hints": ["3回三平方を使います（あるいは公式）。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】直方体の対角線",
        "question": "縦2, 横3, 高さ6 の直方体の対角線は？",
        "fig_type": "box", "fig_params": {"labels": {"a": "3", "b": "2", "c": "6"}},
        "type": "math_choice",
        "choices": ["7", "8", "11", "\\sqrt{40}"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$\\sqrt{4+9+36} = \\sqrt{49} = 7$。",
        "hints": ["2乗して全部足します。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】平面と角",
        "question": "空間図形で直線の長さを求めるときは、その直線を含む「[ A ]図形」を取り出して考える。",
        "fig_type": "pyramid", "fig_params": {},
        "type": "text_input",
        "answer": "平面",
        "explanation": "**【解説】**\n立体をスライスして平面（三角形）にするのがコツです。",
        "hints": ["立体ではなく..."]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】立体の対角線",
        "question": "立方体の対角線を引くとき、その両端はどこにあるか？",
        "fig_type": "box", "fig_params": {},
        "type": "math_choice",
        "choices": ["隣り合う頂点", "同じ面の反対側", "最も遠い頂点同士"],
        "answer_index": 2,
        "explanation": "**【解説】**\n内部を突き抜けて、一番遠い点をつなぎます。",
        "hints": ["一番離れているところです。"]
    },

    # ---------------- Theme 15: 空間図形② ----------------
    {
        "level": "上級 (Advanced)",
        "desc": "【練習】四面体の高さ",
        "question": "すべての辺が $2$ の正四面体の高さは？",
        "fig_type": "pyramid", "fig_params": {"labels": {"edge": "2"}}, 
        "type": "math_choice",
        "choices": ["\\sqrt{2}", "\\frac{\\sqrt{6}}{3}", "\\frac{2\\sqrt{6}}{3}", "\\sqrt{3}"],
        "answer_index": 2,
        "explanation": "**【解説】**\n公式を使うと $\\frac{\\sqrt{6}}{3} \\times 2 = \\frac{2\\sqrt{6}}{3}$。",
        "hints": ["重心までの距離と三平方を使います。"]
    },
    {
        "level": "中級 (Standard)",
        "desc": "【例題】正四角錐の高さ",
        "question": "底面が1辺2の正方形、側面が4の二等辺三角形の正四角錐の高さは？",
        "fig_type": "pyramid", "fig_params": {"labels": {"edge": "4", "h": "?"}},
        "type": "math_choice",
        "choices": ["\\sqrt{14}", "\\sqrt{12}", "3", "\\sqrt{15}"],
        "answer_index": 0,
        "explanation": "**【解説】**\n$h = \\sqrt{16-2} = \\sqrt{14}$。",
        "hints": ["底面の対角線の半分は $\\sqrt{2}$ です。"]
    },
    {
        "level": "初級 (Basic)",
        "desc": "【知識の確認】角錐の体積",
        "question": "角錐の体積は、(底面積) × (高さ) × [ A ] である。",
        "fig_type": "pyramid", "fig_params": {},
        "type": "math_choice",
        "choices": ["1/2", "1/3", "1/4"],
        "answer_index": 1,
        "explanation": "**【解説】**\nとがった立体の体積は $\\frac{1}{3}$ を掛けます。",
        "hints": ["3分の1です。"]
    },
    {
        "level": "復習 (Review)",
        "desc": "【中学】体積計算",
        "question": "底面積が12、高さが5の角錐の体積は？",
        "fig_type": "pyramid", "fig_params": {},
        "type": "math_choice",
        "choices": ["60", "20", "30"],
        "answer_index": 1,
        "explanation": "**【解説】**\n$12 \\times 5 \\div 3 = 20$。",
        "hints": ["3で割るのを忘れずに。"]
    }
]

# --- 2. セッション状態の管理 (機能強化) ---
if 'current_index' not in st.session_state:
    st.session_state.current_index = 1
if 'hint_count' not in st.session_state:
    st.session_state.hint_count = 0
if 'solved' not in st.session_state:
    st.session_state.solved = False
if 'solved_history' not in st.session_state:
    st.session_state.solved_history = set() # 正解した問題のインデックスを記録

# テーマ名リストの作成
themes = [
    "1. sin, cos の基本","2. 正接(tan)の基本", "3. 正接(tan)の利用",  
    "4. 相互関係①（基礎）", "5. 相互関係②（応用）", "6. 鈍角の三角比①", 
    "7. 鈍角の三角比②", "8. 正弦定理", "9. 余弦定理①（辺）", 
    "10. 余弦定理②（角）", "11. 三角形の決定", "12. 三角形の面積①", 
    "13. 三角形の面積②", "14. 空間図形①", "15. 空間図形②"
]

def get_status(index):
    theme_id = index // 4
    level_id = index % 4
    return theme_id, level_id

# --- 3. アプリのUI構築 ---

# --- サイドバー：学習メニュー ---
with st.sidebar:
    st.title("📚 学習メニュー")
    
    # 公式集の表示切り替え
    show_formulas = st.toggle("📖 公式・定義を確認する", value=False)
    
    st.markdown("---")
    st.markdown("**単元を選んで移動**")
    
    # 目次の作成
    # 完了したテーマにはチェックマークをつける
    theme_options = []
    for i, theme_name in enumerate(themes):
        # そのテーマの4問すべて正解していれば完了マーク
        theme_start_idx = i * 4
        is_completed = all((theme_start_idx + k) in st.session_state.solved_history for k in range(4))
        mark = "✅ " if is_completed else "⬜ "
        theme_options.append(f"{mark} {theme_name}")

    # 現在のテーマを取得
    current_theme_id, _ = get_status(st.session_state.current_index)
    
    # セレクトボックスでジャンプ
    selected_theme_str = st.selectbox(
        "学習する単元を選択:", 
        options=theme_options, 
        index=current_theme_id
    )
    
    # 選択されたらインデックスを更新（まだ移動していない場合のみ）
    selected_theme_id = theme_options.index(selected_theme_str)
    if selected_theme_id != current_theme_id:
        st.session_state.current_index = selected_theme_id * 4 + 1
        st.session_state.solved = False
        st.session_state.hint_count = 0
        st.rerun()

    st.markdown("---")
    # 全体の進捗率
    total_solved = len(st.session_state.solved_history)
    total_problems = len(problems)
    progress = total_solved / total_problems
    st.caption(f"全体の進捗: {total_solved} / {total_problems} 問クリア")
    st.progress(progress)
    
    if st.button("🗑️ 進捗をリセット", help="正解履歴を消去して最初から始めます"):
        st.session_state.solved_history = set()
        st.session_state.current_index = 0
        st.session_state.solved = False
        st.rerun()

# --- メインエリア：公式集（トグルで表示） ---
if show_formulas:
    st.info("💡 **学習のポイント（定義・公式集）**")
    tab1, tab2, tab3 = st.tabs(["基本定義", "相互関係・拡張", "定理・面積"])
    
    with tab1:
        c1, c2 = st.columns([1.5, 1]) # テキストと図の比率を調整
        with c1:
            st.markdown("""
            **直角三角形の辺の比**
            
            * **$\\sin$ (正弦)** $= \\frac{\\text{高さ}(y)}{\\text{斜辺}(r)}$
            * **$\\cos$ (余弦)** $= \\frac{\\text{底辺}(x)}{\\text{斜辺}(r)}$
            * **$\\tan$ (正接)** $= \\frac{\\text{高さ}(y)}{\\text{底辺}(x)}$
            """)
            st.info("$\\tan$ (タンジェント) は「直線の傾き」と同じ意味です。")

        with c2:
            st.markdown("**図解：**")
            # ここで図形を描画します
            fig = draw_figure("explanation_triangle")
            st.pyplot(fig, use_container_width=True)

    with tab2:
        st.markdown("""
        * $\\sin^2\\theta + \\cos^2\\theta = 1$
        * $\\tan\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$
        * **鈍角**: 第2象限では $\\cos\\theta < 0$
        """)
        
    with tab3:
        st.markdown("""
        * **正弦定理**: $\\frac{a}{\\sin A} = 2R$
        * **余弦定理**: $a^2 = b^2 + c^2 - 2bc\\cos A$
        * **面積**: $S = \\frac{1}{2}bc\\sin A$
        """)
    st.markdown("---")

# --- メインエリア：問題表示 ---

# 終了判定
if st.session_state.current_index >= len(problems):
    st.balloons()
    st.success("🎉 おめでとうございます！すべての問題をクリアしました！")
    st.stop()

curr_idx = st.session_state.current_index
data = problems[curr_idx]
theme_id, level_id = get_status(curr_idx)
level_map = ["★★★★ 練習問題", "★★★☆ 例題", "★★☆☆ 知識の確認", "★☆☆☆ 基礎復習"]

# ヘッダー表示
st.title(f"{themes[theme_id]}")
st.caption(f"レベル: {level_map[level_id]}")

# プログレスバー（この単元内での位置）
st.progress((4 - level_id) / 4)

# 問題カラムと図形カラム
col1, col2 = st.columns([1.5, 1])

with col1:
    st.subheader(f"Q. {data['desc']}")
    st.markdown(f"#### {data['question']}")

with col2:
    if data.get("fig_type"):
        # 【改善】例題(Lv1)や基礎(Lv2,3)は、最初から図を開いた状態にする
        # 上級(Lv0)はヒントになるので閉じておく
        default_open = (level_id >= 1)
        
        with st.expander("🖼️ 図を表示する", expanded=default_open):
            # ここで draw_figure 関数を呼び出して描画します
            # ※ 前回のコードではここがコメントアウトされていました
            fig_params = data.get("fig_params", {})
            fig = draw_figure(data["fig_type"], fig_params)
            st.pyplot(fig, use_container_width=True)

# --- 回答エリア ---
st.markdown("---")
is_correct = False
user_action = False

# 既に正解済みの問題かチェック
is_already_solved = curr_idx in st.session_state.solved_history

if is_already_solved and not st.session_state.solved:
    # 過去に正解しているが、再訪問した場合の表示
    st.success("✅ この問題はクリア済みです！")
    if st.button("もう一度解く"):
        # 特になにもせずフォームを表示
        pass
    else:
        st.session_state.solved = True # 解説表示モードへ

if not st.session_state.solved:
    # まだ解いていない、または再挑戦中
    if data['type'] == "math_choice":
        formatted_choices = [f"$${c}$$" for c in data['choices']]
        selected_option = st.radio("選択肢:", formatted_choices, index=None) # index=Noneで未選択状態
        
        # スマホで押しやすいように full_width
        if st.button("回答する", type="primary", use_container_width=True):
            user_action = True
            if selected_option in formatted_choices:
                selected_index = formatted_choices.index(selected_option)
                is_correct = (selected_index == data['answer_index'])
            else:
                st.warning("選択肢を選んでください")
                user_action = False
                
    elif data['type'] == "text_input":
        user_input = st.text_input("回答:", key=f"input_{curr_idx}")
        if st.button("回答する", type="primary", use_container_width=True):
            user_action = True
            clean_input = user_input.replace(" ", "").replace("　", "")
            clean_answer = data['answer'].replace(" ", "")
            if clean_answer in clean_input: 
                is_correct = True
            else:
                is_correct = False

# --- 判定と解説 ---
if user_action:
    if is_correct:
        st.success("⭕ 正解です！")
        st.markdown(data['explanation'])
        st.session_state.solved = True
        st.session_state.solved_history.add(curr_idx) # 履歴に追加
    else:
        st.error("❌ 不正解です...")
        if level_id < 3:
            st.info("💡 難しい場合は、レベルを下げて基礎を確認できます。")

# 既に正解状態で解説を表示している場合（履歴からの表示含む）
if st.session_state.solved and not user_action:
    st.markdown(data['explanation'])


# --- ナビゲーションボタン（スマホ対応レイアウト） ---
st.markdown("---")

if st.session_state.solved:
    # 正解後のアクション
    col_nav1, col_nav2 = st.columns(2)
    with col_nav1:
        # 上のレベルへ挑戦（最上級でなければ）
        if level_id > 0:
            if st.button("🔥 レベルアップ", use_container_width=True):
                st.session_state.current_index -= 1
                st.session_state.solved = False
                st.session_state.hint_count = 0
                st.rerun()
        else:
            st.button("👑 最上級クリア", disabled=True, use_container_width=True)

    with col_nav2:
        # 次の単元へ（4問飛ばして次のテーマの最上級へ）
        # 現在のテーマの開始インデックス
        base_idx = theme_id * 4
        next_theme_idx = base_idx + 4 + 1
        
        if next_theme_idx < len(problems):
            if st.button("➡ 次の単元へ", type="primary", use_container_width=True):
                st.session_state.current_index = next_theme_idx
                st.session_state.solved = False
                st.session_state.hint_count = 0
                st.rerun()
        else:
            st.button("🎉 全制覇！", disabled=True, use_container_width=True)

else:
    # ★★★ ここを修正（回答前のボタン配置） ★★★
    
    # 3つのカラムを作成（ヒント / レベルアップ / レベルダウン）
    nav_cols = st.columns(3)
    
    # 1. ヒントボタン
    with nav_cols[0]:
        if st.button("💡 ヒント", use_container_width=True):
            if st.session_state.hint_count < len(data['hints']):
                st.session_state.hint_count += 1
            else:
                st.toast("これ以上ヒントはありません")
    
    # 2. レベルアップボタン（回答前でもスキップ可能に！）
    with nav_cols[1]:
        # 上級（Level 0）でない場合のみ表示
        if level_id > 0:
            if st.button("🔥 難問へ", help="簡単すぎる？この問題をスキップして上のレベルへ！", use_container_width=True):
                st.session_state.current_index -= 1 # 難易度を上げる（インデックスを減らす）
                st.session_state.hint_count = 0
                st.rerun()
        else:
            # 既に最上級の場合は表示しないか、無効ボタン
            st.button("最上級", disabled=True, use_container_width=True)

    # 3. レベルダウンボタン
    with nav_cols[2]:
        # 復習（Level 3）でない場合のみ表示
        if level_id < 3:
            if st.button("⬇ 解説へ", help="難しい？レベルを下げて基礎を確認", use_container_width=True):
                st.session_state.current_index += 1 # 難易度を下げる（インデックスを増やす）
                st.session_state.hint_count = 0
                st.rerun()
        else:
             st.button("基礎", disabled=True, use_container_width=True)

# ヒント表示
if st.session_state.hint_count > 0:
    st.info("💡 ヒント")
    for i in range(st.session_state.hint_count):
        st.write(f"・{data['hints'][i]}")