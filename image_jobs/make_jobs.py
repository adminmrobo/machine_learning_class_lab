# -*- coding: utf-8 -*-
"""하루봇 3 · 판단 편 그림 작업 목록(jobs.jsonl) 만들기."""
import json, re

STYLE = ("Style: high-resolution 16-bit RPG pixel art drawn natively at 1536 px wide, small dense pixels so faces, hands and props are finely detailed; "
         "bold dark outlines, 2-3 tone shading; bright white research-lab setting (white walls and floor, light teal and soft orange accents), clean white background; "
         "match the art style and character designs of the attached reference cover exactly. Do not draw on a small grid and upscale; no big chunky square blocks.")
BASE = ("All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.\n"
        "Broadcast-safe, general TV level: natural adult body shapes, fitted everyday clothing and swimwear (one-piece or bikini) in pool or beach scenes are fine, in any pose or camera angle; no nudity, no underwear or lingerie, no see-through clothing, nothing explicit.\n"
        "No school uniforms or school clothing.\n"
        "Not resembling any real person or famous character; no text, letters, numbers or logos in the image.")
CHAR = {
 "Dr": ("dr", "Dr: adult man with spiky black hair with one white streak and a small ponytail, teal-rimmed glasses, white lab coat over a black vest and tie"),
 "Haru": ("haru", "Haru: adult woman in her twenties, long pink hair with two round buns and a navy-blue streak at the center of her bangs, blue eyes, lavender hoodie under a white lab coat"),
 "the fruit-fly researcher": ("fly", "the fruit-fly researcher: a small humanoid fruit fly with a black body, big red compound eyes, a blue helmet with a gold line and pink/blue cables trailing back, white lab coat, transparent lavender wings"),
 "AbaBot": ("aba", "AbaBot: a boxy robot with a cream square head, a green screen face with simple smiling eyes, a short antenna with an orange ball, an abacus panel on its chest, grey arms and tank tracks"),
 "Sia": ("sia", "Sia: adult woman in her twenties, long straight black hair, black long-sleeve work dress with a grey bow and a white frilled apron"),
 "Moa": ("moa", "Moa: adult woman in her twenties, long light-brown hair with a white frilled headpiece and a white ribbon above her left ear, mustard cardigan with a red bow, white frilled apron"),
 "X1": ("x1", "X1, X2, X3: three faceless all-black silhouette adult clients (one with a pink bow, one with round glasses, one with a cat-ear hood)"),
 "Harubot 3": ("hb3", "Harubot 3: not a humanoid robot — an orange-framed desk monitor showing Haru's smiling face, connected by a short cable on its right side to a separate dark-green 'judgment circuit board' panel with 15 square sockets in rows of 4, 4, 4 and 3 (filled sockets hold small tool icons: notebook, scale, ruler, basket, lens, chair, tree, road sign, connection board, gear, compound-eye filter, memo, detection box, speech translator, compass); match the attached Harubot 3 reference picture exactly")}
PAT = {"Dr": r"\bDr\b", "Haru": r"\bHaru\b(?!bot)", "the fruit-fly researcher": r"fruit-fly researcher", "AbaBot": r"\bAbaBot\b", "Sia": r"\bSia\b", "Moa": r"\bMoa\b", "X1": r"\bX[123]\b", "Harubot 3": r"Harubot 3"}
def chars_in(s):
    return [CHAR[k] for k in CHAR if re.search(PAT[k], s)]

jobs = []
def add(key, scene, size, page, part, alt, cover=False):
    cs = chars_in(scene)
    lines = ["Website top cover illustration, wide 16:9 (keep the main action in the central 16:9 area)." if cover else ("Illustration, wide 16:9 (keep the main action in the central 16:9 area)." if key.startswith("ch_") else "Illustration, landscape 3:2."),
             STYLE, "Scene: " + scene]
    if cs: lines.append("Characters (keep these fixed designs): " + "; ".join(d for _, d in cs) + ".")
    lines.append("Screens, papers, charts and signs show only simple shapes, lines and color blocks.")
    lines.append(BASE)
    refs = ["refs/style_cover_harubot2.png"] + ([] if key == "cover" else ["out:cover"])
    cs = sorted(cs, key=lambda z: z[0] != "hb3"); refs += [("refs/harubot3_site.png" if r == "hb3" else f"refs/face_{r}.png") for r, _ in cs if r][:7]
    jobs.append(dict(key=key, size=size, refs=refs, prompt="\n".join(lines), page=page, part=part, alt=alt))

add("cover", "A bright white lab. In the center stands Harubot 3 (the orange monitor with Haru's face, cabled to its dark-green circuit board whose 15 sockets are still empty and glowing). From the left, the fruit-fly researcher runs in carrying one small glowing tool (a tiny notebook) to plug in; from the right, AbaBot hauls a huge stack of gadgets (a scale, a ruler, baskets, a magnifying lens) toward it. Haru holds her head in comic panic beside the robot. Dr leans in with a magnifying glass, fascinated. Sia and Moa clap at the side holding small toolboxes. In the far background X1, X2 and X3 watch with hopeful sparkles. Cheerful, busy, comedic mood.",
    "1536x1024", "index.html", "처음 화면 표지", "하루봇 3 · 판단 편 표지 — 판단 회로판의 빈자리 열다섯에 도구를 끼우려는 연구소 식구들", cover=True)

W = {
1: ("w01_what_is_ml.html", "규칙 대신 데이터로 판단한다",
    "A fish-market sorting desk inside the lab. On the left a whiteboard with a long hand-written rule table (only lines and boxes) is crossed out with one big red stroke. In the center Dr holds up a glowing notebook-shaped tool while fish on a tray turn into rows of colored bars (data). Haru plugs the notebook into the first socket of Harubot 3, which lights up.",
    ["Haru tries to sort fish with a long hand-written rule list that keeps growing off the desk, while AbaBot sorts the same fish quickly by looking at a scatter of colored dots on a screen.",
     "Fish on a tray each turn into a short row of three colored measuring bars (length, height, width); the rows stack into a neat table. Dr points at one row; the fruit-fly researcher measures a fish with a ruler.",
     "A huge sea full of fish on the left; Haru scoops a small net of five fish on the right. Two small nets from the same sea give slightly different average sizes, shown as two bars of different heights. Sia compares the nets.",
     "A fish is lit by a spotlight from one direction and casts a shadow on the wall; Dr turns the spotlight to find the direction where shadows of two fish kinds separate best. Moa holds the lamp.",
     "Five drawers in a row; each turn one drawer is pulled out as a test while the other four are used for study. AbaBot and the fruit-fly researcher take turns grading, and five small score cards are averaged on a board.",
     "A wiggly line that passes through every training dot but swings wildly between them, next to a gentle smooth curve. The fruit-fly researcher frowns at the wiggly one; AbaBot proudly hugs it; Dr raises a cautionary finger."]),
2: ("w02_classification_bayes_knn.html", "확률로 나눌까, 이웃에게 물을까",
    "Two fish kinds stand on either side of a giant balance scale; probability weights tip it to one side. Next to it a new fish is surrounded by its nearest neighbor fish in circles. The fruit-fly researcher plugs a small balance-scale tool into the second socket of Harubot 3.",
    ["Two smooth bell-shaped hills of different colors overlap on a big chart; Dr marks where one hill becomes taller than the other. Haru holds a fish whose measurement falls right at the crossing.",
     "A balance scale where one pan holds three fish tokens of a common kind and the other holds one token of a rare kind; the boundary line on the floor shifts toward the rare side. Sia moves the boundary tape.",
     "Several colored oval clouds of points on a floor map, each with a center flag; some ovals are round, some tilted. AbaBot measures distances to each flag with a tape.",
     "Haru adds more and more measuring tools to a fish (rulers, scales, calipers) until a tiny data table becomes huge and wobbly; the fruit-fly researcher steadies the tower of papers.",
     "A new fish stands in the middle of a crowd of fish; three nearest ones raise hands to vote and the new fish gets their color. The fruit-fly researcher counts the votes.",
     "Dr adjusts a dial labeled only with dots (K) while Moa compares two roads on a map: a straight probability road and a neighbor-asking road; small trophy cups for both."]),
3: ("w03_regression_linear_logistic.html", "선을 그어 값을 맞히고, 확률로 바꾼다",
    "Dots of fish length and weight on a big wall chart; a straight glowing ruler is laid along them. Next to it an S-shaped curve bends the ruler into probabilities between a floor and a ceiling. Haru plugs a ruler-shaped tool into the third socket of Harubot 3.",
    ["Seven dots on a chart; AbaBot draws a wild curve through every dot that shoots off the chart, while the fruit-fly researcher lays a calm straight ruler along the trend.",
     "Short vertical sticks connect each dot to the straight line; Dr squares each stick into a small square tile and stacks the tiles, looking for the line with the smallest stack.",
     "Haru holds a fish never seen before; the line predicts its weight with a pointer, and a small gap shows between prediction and the real scale reading.",
     "A line becomes a tilted flat plane floating over a 3D grid of dots with two input axes; Sia and Moa hold the corners of the plane.",
     "A straight ramp bends into an S-shaped slide between a floor (0) and ceiling (1); a ball rolls along it. Dr explains with a pointer.",
     "Many candidate S-curves are tried like keys on a ring; the one that makes the observed yes/no fish most likely glows. The fruit-fly researcher turns a dial step by step."]),
4: ("w04_clustering_kmeans_hierarchy.html", "정답 없이 비슷한 것끼리 묶는다",
    "Fish without name tags are scattered on the floor; flags move to the center of each group and baskets collect similar fish. A family-tree-like branching diagram grows on the wall. The fruit-fly researcher plugs a small basket tool into the fourth socket of Harubot 3.",
    ["A pile of fish with their name tags covered by tape; Haru squints, trying to group them by shape alone. Dr peels one tag halfway to tease.",
     "Two flags on a floor of dots; dots run to the nearest flag, then each flag walks to the middle of its crowd. AbaBot carries one flag, the fruit-fly researcher the other.",
     "The same floor grouped three different ways from three different flag starting spots; Haru compares three snapshots pinned on a board, puzzled.",
     "A bendy line chart like an elbow on a whiteboard; Dr taps the bend. Sia holds cards showing two, three and four baskets.",
     "Pairs of closest fish hold hands, then pairs join into bigger circles, step by step; Moa draws joining lines on the floor.",
     "A tall branching diagram on the wall with a horizontal red cut line; below it a pixel picture is recolored with just four colors. The fruit-fly researcher holds a pair of scissors at the cut line."]),
5: ("w05_feature_pca_lda.html", "무엇을 볼지 줄인다",
    "A cloud of many floating measurement bars is focused through a big lens into just two bright beams that separate fish kinds. Haru plugs a lens tool into the fifth socket of Harubot 3.",
    ["Haru is buried under dozens of measuring sheets about one fish; a few useful sheets glow while many are faded noise. AbaBot keeps adding more sheets.",
     "A 3D cloud of dots casts a flat shadow onto a wall screen; Dr rotates a flashlight to choose the shadow direction. Sia watches the shadow.",
     "A stretched elliptical cloud of dots with a long glowing arrow along its widest spread and a short arrow across it; the fruit-fly researcher holds the long arrow.",
     "Two colored groups of dots; one arrow direction makes their shadows overlap, another keeps them apart. Moa picks the separating arrow, AbaBot holds the overlapping one.",
     "Only two dots in a huge empty 3D room; Dr looks worried while Haru adds a small cushion block to a wobbly table so it stops tipping (a fix).",
     "A rolled-up sheet of paper with dots on it; the fruit-fly researcher walks along the paper surface while AbaBot jumps straight across the gap, showing two different distances."]),
6: ("w06_ensemble_bagging_boosting.html", "여럿이 모이면 더 잘 판단할까",
    "A committee of small judges sits on a row of chairs, each raising a colored card; the majority color glows. The fruit-fly researcher plugs a small chair tool into the sixth socket of Harubot 3.",
    ["Three small judges each give a guess; two agree and their combined answer glows brighter. Dr explains with three cards.",
     "Haru draws photos from a hat, putting each back after drawing, so some photos repeat and one is missing; many small tree saplings grow from different draws.",
     "Three very different judges (a scale, a ruler, a magnifying lens character) vote together at a round table; Sia counts the votes.",
     "A line of small judges where each new judge focuses on the mistakes left by the previous one, highlighted with spotlights. AbaBot directs the spotlights.",
     "Photos on a table grow bigger when they were misjudged; a weight tag is added to each judge depending on its accuracy. Moa adjusts the sizes.",
     "On the left, many tree saplings averaged into a calm forest; on the right, judges keep chasing a few noisy mislabeled photos. Dr compares both sides on a seesaw."]),
7: ("w07_tree_random_forest.html", "질문을 이어 판단한다",
    "A big glowing tree whose branches are yes/no forks; a fish slides down the branches to a leaf basket. Behind it a forest of many such trees. Haru plugs a small tree tool into the seventh socket of Harubot 3.",
    ["A fish rides down a branching slide with two yes/no forks into a leaf basket; the fruit-fly researcher waves it through each fork.",
     "Two buckets of mixed fish: one nearly pure, one half-and-half; Dr measures how mixed each bucket is with a dial.",
     "Two candidate questions split the same bucket in two different ways; one split makes two neat buckets, the other two messy ones. AbaBot and Sia each hold a split.",
     "A tree that has grown wildly with tiny branches for every single fish; Haru trims it with pruning shears into a tidy smaller tree.",
     "A forest of many slightly different trees each giving a vote; Moa collects the votes in a basket. Some trees see only a few of the measuring tools.",
     "A tree predicting fish weight with flat steps; a huge fish beyond the chart still gets the same last step value. The fruit-fly researcher points at the flat end, puzzled."]),
8: ("w08_svm_kernel.html", "가장 넓은 길을 낸다",
    "Two groups of fish on the floor separated by the widest possible road with dashed edges; a few fish stand right on the road edges. A road-sign tool is plugged into the eighth socket of Harubot 3 by the fruit-fly researcher.",
    ["Many possible lines could separate two groups; AbaBot draws one hugging a group closely while the fruit-fly researcher paints a wide road down the middle.",
     "The widest road with dashed edges; only the fish touching the edges glow (support). Dr measures the road width with a tape.",
     "A few fish stand inside the road; Haru allows them with a small penalty ticket, adjusting a strictness dial.",
     "Dots on a line that cannot be split by one point are lifted onto a curved bowl, where a flat plane splits them. Sia lifts the dots.",
     "Two kernels compared: a gentle curved boundary and a very wiggly boundary around single points. Moa turns a dial controlling wiggliness.",
     "Seven fish kinds; many small one-versus-one matches are played on mini fields and the results tallied. AbaBot referees."]),
9: ("w09_neural_network_mlp.html", "사람이 그리던 경계를 배우게 한다",
    "A glowing network of nodes connected by lines (input, hidden, output layers) learns to bend a boundary around fish groups. Haru plugs a connection-board tool into the ninth socket of Harubot 3.",
    ["One artificial neuron: input lines with different thicknesses join into a round node with a step switch; Dr flips the switch on.",
     "The neuron makes a mistake on a fish and Haru turns small screws on its input lines; on a correct answer she leaves them alone.",
     "Four corner dots in a checker pattern (two of each color) that a single straight line cannot split; the fruit-fly researcher uses two lines and AbaBot fails with one.",
     "Layers of nodes passing signals left to right like a bucket brigade; different switch shapes (S-curve, ramp) on nodes. Sia watches signals flow.",
     "Hidden nodes each draw their own line on the fish chart; together the lines carve a region. Moa outlines the region.",
     "Many small S-shaped bumps are added together to trace a wavy curve on a big board; AbaBot stacks bumps, the fruit-fly researcher compares with the target curve."]),
10: ("w10_backprop_digits.html", "틀린 만큼 거꾸로 고친다",
    "A network of gears passes an error signal backward from the output to the input, and handwritten digit cards are being read. The fruit-fly researcher plugs a gear tool into the tenth socket of Harubot 3.",
    ["A ball rolls down a bowl-shaped valley step by step toward the bottom; Dr adjusts the step size, Haru watches the ball.",
     "Two gears in a chain: turning the outer gear turns the inner one; the speeds multiply. AbaBot cranks the outer gear.",
     "An error signal flows backward through a network like light traveling back along wires; Haru follows it with a flashlight.",
     "Three balls roll down the same valley with different step sizes: tiny steps, good steps, and giant jumps that bounce out. Sia and Moa cheer the middle ball.",
     "Handwritten digit cards on a board; small heat-map images of what hidden neurons look at float above. The fruit-fly researcher holds a card.",
     "Two curves on a monitor (practice error going down, test error turning up); Dr presses a big stop button at the turning point."]),
11: ("w11_deep_learning_cnn.html", "깊게 쌓으면 생기는 문제와 해법",
    "A tall tower of network layers; a small compound-eye filter scans a photo tile by tile. Haru plugs a compound-eye filter tool into the eleventh socket of Harubot 3.",
    ["A message passed down a very long line of layers gets fainter and fainter; a ramp-shaped switch keeps it strong. AbaBot shouts, the fruit-fly researcher listens at the end.",
     "Dr sets the starting weights of a tower: too small and the signal dies, too large and it explodes, just right and it flows. Three small towers side by side.",
     "Several neurons in a layer are randomly switched off during practice; Haru flips switches while Sia keeps working with the rest.",
     "Balls rolling down a long narrow valley: one zigzags, one with momentum glides smoothly. Moa pushes the gliding ball.",
     "A small 3x3 filter window slides over a photo of a digit and produces a smaller map; a pooling step keeps the strongest value in each block. The fruit-fly researcher slides the window.",
     "Layers of filters stacked like a building, each floor seeing bigger shapes (edges, curves, digits); AbaBot rides an elevator up."]),
12: ("w12_rnn_lstm_gru.html", "순서를 기억하며 판단한다",
    "A chain of memory boxes passes a glowing memo along a timeline of sunspot waves; small gates open and close. The fruit-fly researcher plugs a memo tool into the twelfth socket of Harubot 3.",
    ["A wave of yearly values on a long paper strip; Haru predicts the next value from the last few. Dr checks with a ruler.",
     "A row of boxes along a timeline; each box hands a glowing memo note to the next. AbaBot passes the memo.",
     "A message whispered back along a long line of boxes fades to almost nothing by the start; the fruit-fly researcher strains to hear.",
     "A memory box with three small doors (forget, write, read) controlling a conveyor of memory; Sia operates the doors.",
     "A simpler memory box with two doors; Moa compares it side by side with the three-door box.",
     "Sunspot-like waves on a big monitor; a simple old forecasting machine and a fancy memory machine draw predictions; the fruit-fly researcher's simple machine is slightly closer."]),
13: ("w13_computer_vision.html", "사진에서 무엇을 어디에서 찾는다",
    "A big photo on the wall with several digit shapes, each surrounded by a bounding box; a grid overlay divides the photo into nine regions. Haru plugs a detection-box tool into the thirteenth socket of Harubot 3.",
    ["Two overlapping square frames on a photo; the overlap area glows and Dr measures it against the combined area.",
     "The fruit-fly researcher slides a small window across every position of a photo; many boxes pile up around each digit, then extras are erased.",
     "A curve on a board traced point by point as predictions are accepted in order; AbaBot and Haru tally hits and misses.",
     "A photo divided into a 3x3 grid; each region answers at once with a small light; AbaBot looks proud.",
     "Every pixel of a photo is painted a color by its digit while the background stays white; Sia paints with a fine brush.",
     "Moa borrows a box of filters from a big library shelf and fits it into a new small model with only a few example photos."]),
14: ("w14_nlp_llm.html", "글을 숫자로 바꿔 판단한다",
    "Speech bubbles from customers flow into a translator machine and come out as rows of colored number blocks; connecting arcs between words glow. The fruit-fly researcher plugs a translator tool into the fourteenth socket of Harubot 3.",
    ["Customer message bubbles are poured into a bag; the words inside are counted, and common words shrink while rare important words grow. X2 holds the messages.",
     "Words float on a map; words that appear together drift close (clusters of similar words). Haru connects nearby words with string.",
     "Words in a sentence send glowing arcs to each other of different brightness; Dr points out which word looks at which.",
     "Word blocks are given position number badges (only dots) before entering a transformer machine; AbaBot adds the badges.",
     "A machine guesses the next word block in a chain, with several candidate blocks floating with different sizes; Haru turns a temperature dial.",
     "Haru searches a filing cabinet of policy documents, pulls out the right page and hands it with an answer to X2; the fruit-fly researcher double-checks the page."]),
15: ("w15_reinforcement_q.html", "해 보고 보상으로 배운다",
    "A factory floor grid with a transport robot learning a path from start to goal while a gap in the conveyor lies along the bottom; glowing arrows show the learned route. Haru plugs a compass tool into the last socket of Harubot 3, completing all 15 sockets.",
    ["A grid floor with a start tile and goal tile and a dangerous gap row between; a small robot gets small coins for reaching the goal and loses coins for each step. X1 watches.",
     "Numbers (shown only as color brightness) spread backward from the goal tile across the grid like warmth; Dr traces the warm path.",
     "The robot tries moves, falls into the gap, returns, and slowly fills a table of arrows; the fruit-fly researcher updates the table on a clipboard.",
     "The robot at a fork: mostly takes the known path but sometimes explores a new tile when a die roll comes up; Haru rolls the die.",
     "A neural network replaces the table, taking the robot's position and outputting four arrow scores; a memory box replays past experiences. AbaBot feeds memories in.",
     "Two robots learn while working: one takes the shortest path right along the gap and sometimes slips in; the other takes a safer path one row up and rarely falls. The fruit-fly researcher's safe robot keeps delivering; AbaBot's robot falls with a splash of sparks."]),
}
for w, (page, title, ch, lvs) in W.items():
    add(f"ch_w{w:02d}", ch, "1536x1024", page, f"{w}주 머리 그림", f"{w}주 {title} — 연구소 식구 그림")
    for n, sc in enumerate(lvs, 1):
        add(f"lv_w{w:02d}_s{n}", sc, "1536x1024", page, f"{w}주 {n}단계", f"{w}주 {n}단계 — 연구소 식구 그림")

add("ch_mid", "The first field request: Sia and Moa each present their own version of Harubot 3 side by side on a stage, while X1, X2 and X3 hand over three request folders. Dr and Haru sit as judges with score boards. The board has 8 tools plugged in.", "1536x1024", "midterm_boss.html", "중간 보스 머리 그림", "중간 보스 — 연구소 식구 그림")
add("lv_mid_ta", "X1 brings a box of seven fish kinds to be sorted. Sia's sorting machine measures distance with raw centimeters so one measurement dominates; Moa rescales the rulers so each measurement counts equally. Haru compares results.", "1536x1024", "midterm_boss.html", "의뢰 A", "의뢰 A — X1의 물고기 7종 선별기")
add("lv_mid_tb", "X2 brings a huge stack of survey sheets. Moa picks favorite questions from the whole stack before testing, accidentally peeking at the test sheets; Sia keeps the test sheets sealed in an envelope. Dr spots the peek.", "1536x1024", "midterm_boss.html", "의뢰 B", "의뢰 B — X2의 고객 설문 해지 예측")
add("lv_mid_tc", "X3 brings an enormous fish bigger than any seen before. Moa's forest of trees can only predict up to the biggest fish it has seen, while Sia's straight-line method extends to the giant. The fruit-fly researcher looks up at the giant fish.", "1536x1024", "midterm_boss.html", "의뢰 C", "의뢰 C — X3의 큰 물고기 무게 예측")

add("ch_fin", "The final field-deployment exam: Harubot 3 with all 15 sockets glowing stands at the center of a stage. Sia and Moa each present their version; this time Moa raises a winner's flag while Sia studies her notes. X1, X2 and X3 hand over three request folders; Dr stamps a large approval seal (only a round shape). Haru beams with a full gauge.", "1536x1024", "final_boss.html", "최종 보스 머리 그림", "최종 보스 — 연구소 식구 그림")
add("lv_fin_ta", "X1's factory camera shakes over a conveyor of boxes with handwritten digit shapes; the photos come out slightly shifted. Sia's reader works only on neat still photos and gets confused; Moa trains hers with slightly shifted photos and reads them correctly. Haru compares results.", "1536x1024", "final_boss.html", "기말 의뢰 A", "의뢰 A — X1의 공장 카메라 숫자 판독기")
add("lv_fin_tb", "X2 shows a wave chart of yearly sunspot activity next to a satellite dish. Sia's forecast sneaks a peek at next year's page in a calendar (a small hand lifting a future page); Moa forecasts only from past pages. The fruit-fly researcher catches the peek with a magnifying glass.", "1536x1024", "final_boss.html", "기말 의뢰 B", "의뢰 B — X2의 내년 흑점 수 예측")
add("lv_fin_tc", "X3's warehouse floor is slippery; a transport robot trained on a dry practice floor drives right along the edge of a conveyor gap and slips, while Moa's robot, trained on the slippery floor, takes a safer route one row away. AbaBot watches, surprised.", "1536x1024", "final_boss.html", "기말 의뢰 C", "의뢰 C — X3의 창고 운반 로봇")

with open("jobs.jsonl", "w", encoding="utf-8") as f:
    for j in jobs: f.write(json.dumps(j, ensure_ascii=False) + "\n")
print(len(jobs), "jobs")
