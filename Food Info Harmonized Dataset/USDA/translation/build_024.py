# -*- coding: utf-8 -*-
import csv, re, io, sys

BASE = r"C:\Users\Admin\WorkBuddy\FIHD\Food Info Harmonized Dataset\USDA\translation"
IN = BASE + r"\chunks\foods_024.tsv"
OUT = BASE + r"\chunks\foods_024.zh.tsv"
REF = BASE + r"\chunks\foods_023.zh.tsv"

# read input
rows = []
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if not line:
            continue
        fid, name = line.split("\t")
        rows.append((fid, name))

with open(REF, encoding="utf-8") as f:
    header = f.readline().rstrip("\n")
print("header:", header, file=sys.stderr)
print("rows:", len(rows), file=sys.stderr)


def enum(parts):
    if not parts:
        return ""
    if len(parts) == 1:
        return parts[0]
    out = parts[0]
    for i, p in enumerate(parts[1:], 1):
        last = (i == len(parts) - 1)
        if last and ("和" not in p) and ("或" not in p):
            out += "和" + p
        else:
            out += "、" + p
    return out


def tokens(text):
    """split on commas (dropping leading 'and') then on ' and ' but not ' and/or '"""
    res = []
    for seg in re.split(r",\s*(?:and\s+)?", text):
        seg = seg.strip()
        for t in re.split(r"\s+and\s+(?!/or\s)", seg):
            t = t.strip()
            if t:
                res.append(t)
    return res


TOK = {
    # vegetables / sauces (rice + pasta families)
    "corn": "玉米",
    "peas": "豌豆",
    "carrots": "胡萝卜",
    "tomatoes": "番茄",
    "tomato-based sauce": "番茄底酱汁",
    "tomato based sauce": "番茄底酱汁",
    "tomatoes and/or tomato-based sauce": "番茄和/或番茄底酱汁",
    "tomatoes and/or tomato based sauce": "番茄和/或番茄底酱汁",
    "dark green vegetables": "深绿色蔬菜",
    "other vegetables": "其他蔬菜",
    "vegetables": "蔬菜",
    "lentils": "扁豆",
    "gravy": "肉汁",
    "cheese": "奶酪",
    "cheese and/or cream based sauce": "奶酪和/或奶油基酱汁",
    "cream based sauce": "奶油基酱汁",
    "soy-based sauce": "大豆基酱汁",
    "beans or lentils": "豆类或扁豆",
    # pasta proteins
    "meat": "肉",
    "poultry": "禽肉",
    "seafood": "海鲜",
    "added vegetables": "添加蔬菜",
    "cream sauce": "奶油酱",
    "sauce": "酱汁",
}

FAT = {
    "NS as to fat": "脂肪未指定",
    "no added fat": "未添加脂肪",
    "fat added": "添加脂肪",
}

SUF = {
    "restaurant": "来自餐厅",
    "home recipe": "家常做法",
    "from home recipe": "家常做法",
    "ready-to-heat": "即热",
}


def tr_rice(name):
    m = re.match(r"^Rice, (white|brown), with (.+?), (NS as to fat|no added fat|fat added)$", name)
    if not m:
        return None
    color = "白米" if m.group(1) == "white" else "糙米"
    body = m.group(2)
    tk = tokens(body)
    try:
        cn = [TOK[t] for t in tk]
    except KeyError:
        return None
    return "米饭，%s，含%s，%s" % (color, enum(cn), FAT[m.group(3)])


def tr_pasta(name):
    prefix = "意面"
    rest = name
    if rest.startswith("Pasta, whole grain, "):
        prefix = "意面，全谷物"
        rest = "Pasta " + rest[len("Pasta, whole grain, "):]
    m = re.match(r"^Pasta with (.+?)(?:, (restaurant|home recipe|from home recipe|ready-to-heat))?$", rest)
    if not m:
        return None
    core, suf = m.group(1), m.group(2)
    tk = tokens(core)
    try:
        cn = [TOK[t] for t in tk]
    except KeyError:
        return None
    zh = prefix + "，含" + enum(cn)
    if suf:
        zh += "，" + SUF[suf]
    return zh


# explicit translations: english name -> (zh, grade, note)
S = {}


def add(name, zh, q="Q1", note=""):
    if name in S:
        raise SystemExit("dup special: " + name)
    S[name] = (zh, q, note)


# --- turnovers / pockets ---
add("Turnover or hot pocket, meatless", "酥皮点心或热口袋，无肉", note="hot pocket")
add("Turnover or hot pocket, beef", "酥皮点心或热口袋，牛肉", note="hot pocket")
add("Turnover or hot pocket, ham", "酥皮点心或热口袋，火腿", note="hot pocket")
add("Turnover or hot pocket, pizza pocket, meat", "酥皮点心或热口袋，披萨口袋，肉", note="hot pocket")
add("Turnover or hot pocket, pizza pocket", "酥皮点心或热口袋，披萨口袋", note="hot pocket")
add("Turnover or hot pocket, chicken", "酥皮点心或热口袋，鸡肉", note="hot pocket")
add("Turnover, seafood", "酥皮点心，海鲜")
add("Turnover or lean pocket", "酥皮点心或低脂口袋", note="lean pocket")
add("Turnover or breakfast pocket, egg", "酥皮点心或早餐口袋，蛋")

# --- dressing / stuffing ---
add("Biscuit with gravy", "比司吉含肉汁")
add("Chicken cornbread", "鸡肉玉米面包")
add("Cornmeal dressing with chicken or turkey and vegetables",
    "玉米面填料，含鸡肉或火鸡肉和蔬菜", note="dressing（填料）")
add("Dressing with oysters", "填料，含牡蛎", note="dressing（填料）")
add("Dressing with chicken or turkey and vegetables", "填料，含鸡肉或火鸡肉和蔬菜", note="dressing（填料）")
add("Dressing with meat and vegetables", "填料，含肉和蔬菜", note="dressing（填料）")

# --- lasagna ---
add("Lasagna with meat", "千层面含肉")
add("Lasagna with meat, canned", "千层面含肉，罐装")
add("Lasagna with meat, from restaurant", "千层面含肉，来自餐厅")
add("Lasagna with meat, home recipe", "千层面含肉，家常做法")
add("Lasagna with meat, frozen", "千层面含肉，冷冻")
add("Lasagna with meat and spinach", "千层面含肉和菠菜")
add("Lasagna with chicken or turkey", "千层面含鸡肉或火鸡肉")
add("Lasagna, with chicken or turkey, and spinach", "千层面，含鸡肉或火鸡肉和菠菜")
add("Lasagna, meatless", "千层面，无肉")
add("Lasagna, meatless, with vegetables", "千层面，无肉，含蔬菜")

# --- ravioli ---
rv = [
    ("Ravioli, NS as to filling, no sauce", "意式小饺，馅料未指定，不含酱汁"),
    ("Ravioli, NS as to filling, with tomato sauce", "意式小饺，馅料未指定，含番茄酱"),
    ("Ravioli, NS as to filling, with cream sauce", "意式小饺，馅料未指定，含奶油酱"),
    ("Ravioli, meat-filled, no sauce", "意式小饺，肉馅，不含酱汁"),
    ("Ravioli, meat-filled, with tomato sauce or meat sauce", "意式小饺，肉馅，含番茄酱或肉酱"),
    ("Ravioli, meat-filled, with tomato sauce or meat sauce, canned", "意式小饺，肉馅，含番茄酱或肉酱，罐装"),
    ("Ravioli, meat-filled, with cream sauce", "意式小饺，肉馅，含奶油酱"),
    ("Ravioli, cheese-filled, no sauce", "意式小饺，奶酪馅，不含酱汁"),
    ("Ravioli, cheese-filled, with tomato sauce", "意式小饺，奶酪馅，含番茄酱"),
    ("Ravioli, cheese-filled, with tomato sauce, canned", "意式小饺，奶酪馅，含番茄酱，罐装"),
    ("Ravioli, cheese-filled, with meat sauce", "意式小饺，奶酪馅，含肉酱"),
    ("Ravioli, cheese-filled, with cream sauce", "意式小饺，奶酪馅，含奶油酱"),
    ("Ravioli, cheese and spinach-filled, no sauce", "意式小饺，奶酪菠菜馅，不含酱汁"),
    ("Ravioli, cheese and spinach-filled, with cream sauce", "意式小饺，奶酪菠菜馅，含奶油酱"),
    ("Ravioli, cheese and spinach filled, with tomato sauce", "意式小饺，奶酪菠菜馅，含番茄酱"),
]
for en, zh in rv:
    add(en, zh, note="ravioli")

# --- manicotti ---
for en, zh in [
    ("Manicotti, cheese-filled, no sauce", "意式大管面，奶酪馅，不含酱汁"),
    ("Manicotti, cheese-filled, with tomato sauce, meatless", "意式大管面，奶酪馅，含番茄酱，无肉"),
    ("Manicotti, cheese-filled, with meat sauce", "意式大管面，奶酪馅，含肉酱"),
    ("Manicotti, vegetable- and cheese-filled, with tomato sauce, meatless", "意式大管面，蔬菜奶酪馅，含番茄酱，无肉"),
]:
    add(en, zh, note="manicotti")

# --- stuffed shells ---
for en, zh in [
    ("Stuffed shells, cheese-filled, no sauce", "意式贝壳面，奶酪馅，不含酱汁"),
    ("Stuffed shells, cheese-filled, with tomato sauce, meatless", "意式贝壳面，奶酪馅，含番茄酱，无肉"),
    ("Stuffed shells, cheese-filled, with meat sauce", "意式贝壳面，奶酪馅，含肉酱"),
    ("Stuffed shells, cheese- and spinach- filled, no sauce", "意式贝壳面，奶酪菠菜馅，不含酱汁"),
    ("Stuffed shells, with chicken, with tomato sauce", "意式贝壳面，含鸡肉，含番茄酱"),
    ("Stuffed shells, with fish and/or shellfish, with tomato sauce", "意式贝壳面，含鱼和/或贝类，含番茄酱"),
]:
    add(en, zh, note="stuffed shells")

# --- tortellini ---
for en, zh in [
    ("Tortellini, meat-filled, with tomato sauce", "意式环饺，肉馅，含番茄酱"),
    ("Tortellini, meat-filled, with tomato sauce, canned", "意式环饺，肉馅，含番茄酱，罐装"),
    ("Tortellini, cheese-filled, meatless, with tomato sauce", "意式环饺，奶酪馅，无肉，含番茄酱"),
    ("Tortellini, cheese-filled, meatless, with tomato sauce, canned", "意式环饺，奶酪馅，无肉，含番茄酱，罐装"),
]:
    add(en, zh, note="tortellini")
add("Tortellini, cheese-filled, meatless, with vinaigrette dressing", "意式环饺，奶酪馅，无肉，含油醋汁", note="tortellini, vinaigrette")
for en, zh in [
    ("Tortellini, meat-filled, no sauce", "意式环饺，肉馅，不含酱汁"),
    ("Tortellini, cheese-filled, with cream sauce", "意式环饺，奶酪馅，含奶油酱"),
    ("Tortellini, cheese-filled, no sauce", "意式环饺，奶酪馅，不含酱汁"),
    ("Tortellini, spinach-filled, with tomato sauce", "意式环饺，菠菜馅，含番茄酱"),
    ("Tortellini, spinach-filled, no sauce", "意式环饺，菠菜馅，不含酱汁"),
]:
    add(en, zh, note="tortellini")

add("Cannelloni, cheese- and spinach-filled, no sauce", "意式管面，奶酪菠菜馅，不含酱汁", note="cannelloni")

# --- noodles ---
add("Chow fun noodles with meat and vegetables", "炒河粉，含肉和蔬菜")
add("Chow fun noodles with vegetables, meatless", "炒河粉，含蔬菜，无肉")
add("Lo mein, NFS", "捞面，未进一步说明")
add("Lo mein, meatless", "捞面，无肉")
add("Lo mein, with shrimp", "捞面，含虾")
add("Lo mein, with pork", "捞面，含猪肉")
add("Lo mein, with beef", "捞面，含牛肉")
add("Lo mein, with chicken", "捞面，含鸡肉")
add("Pad Thai, NFS", "泰式炒河粉，未进一步说明")
add("Pad Thai, meatless", "泰式炒河粉，无肉")
add("Pad Thai with chicken", "泰式炒河粉含鸡肉")
add("Pad Thai with seafood", "泰式炒河粉含海鲜")
add("Pad Thai with meat", "泰式炒河粉含肉")
add("Adobo, with noodles", "阿斗波，含面条", q="Q2", note="adobo")
add("Adobo, with rice", "阿斗波，含米饭", q="Q2", note="adobo")

# --- macaroni ---
add("Macaroni with tuna, Puerto Rican style", "通心粉含金枪鱼，波多黎各式")
add("Macaroni or noodles with cheese", "通心粉或面条含奶酪")
add("Macaroni or noodles with cheese, from restaurant", "通心粉或面条含奶酪，来自餐厅")
add("Macaroni or noodles with cheese, made from packaged mix", "通心粉或面条含奶酪，由包装混合物制成")
add("Macaroni or noodles with cheese, canned", "通心粉或面条含奶酪，罐装")
add("Macaroni or noodles with cheese, Easy Mac type", "通心粉或面条含奶酪，Easy Mac 型", note="Easy Mac")
add("Macaroni or noodles with cheese, made from reduced fat packaged mix", "通心粉或面条含奶酪，由低脂包装混合物制成")
add("Macaroni or noodles with cheese and tuna", "通心粉或面条含奶酪和金枪鱼")
add("Macaroni or noodles with cheese and meat", "通心粉或面条含奶酪和肉")
add("Macaroni or noodles with cheese and meat, prepared from Hamburger Helper mix",
    "通心粉或面条含奶酪和肉，用 Hamburger Helper 混合料制备", note="Hamburger Helper")
add("Macaroni or noodles with cheese and tomato", "通心粉或面条含奶酪和番茄")
add("Macaroni or noodles with cheese and frankfurters or hot dogs", "通心粉或面条含奶酪和法兰克福香肠或热狗")
add("Macaroni or noodles with cheese and egg", "通心粉或面条含奶酪和蛋")
add("Macaroni or noodles with cheese and chicken or turkey", "通心粉或面条含奶酪和鸡肉或火鸡肉")
add("Macaroni or noodles with cheese, whole grain", "通心粉或面条含奶酪，全谷物")

# --- pasta exception rows ---
add("Pasta with vegetables, no sauce or dressing", "意面，含蔬菜，不含酱汁或调味酱")
add("Pasta with sauce, NFS", "意面，含酱汁，未进一步说明")
add("Pasta with sauce, meatless, school lunch", "意面，含酱汁，无肉，学校午餐")
add("Pasta with sauce and meat, from school lunch", "意面，含酱汁和肉，来自学校午餐")

add("Macaroni or noodles, creamed, with cheese", "通心粉或面条，奶油拌制，含奶酪", note="creamed")
add("Macaroni or noodles, creamed, with cheese and tuna", "通心粉或面条，奶油拌制，含奶酪和金枪鱼", note="creamed")
add("Flavored pasta", "调味意面")
add("Yat Ga Mein with meat, fish, or poultry", "Yat Ga Mein，含肉、鱼或禽肉", q="Q2", note="Yat Ga Mein")

# --- pasta salads ---
add("Macaroni or pasta salad, made with mayonnaise", "通心粉或意面沙拉，用蛋黄酱制成")
add("Macaroni or pasta salad, made with light mayonnaise", "通心粉或意面沙拉，用低脂蛋黄酱制成")
add("Macaroni or pasta salad, made with mayonnaise-type salad dressing", "通心粉或意面沙拉，用蛋黄酱型沙拉酱制成")
add("Macaroni or pasta salad, made with light mayonnaise-type salad dressing", "通心粉或意面沙拉，用低脂蛋黄酱型沙拉酱制成")
add("Macaroni or pasta salad, made with Italian dressing", "通心粉或意面沙拉，用意式调味酱制成")
add("Macaroni or pasta salad, made with light Italian dressing", "通心粉或意面沙拉，用低脂意式调味酱制成")
add("Macaroni or pasta salad, made with creamy dressing", "通心粉或意面沙拉，用奶油味调味酱制成")
add("Macaroni or pasta salad, made with light creamy dressing", "通心粉或意面沙拉，用低脂奶油味调味酱制成")
add("Macaroni or pasta salad, made with any type of fat free dressing", "通心粉或意面沙拉，用任何类型的无脂调味酱制成")
add("Macaroni or pasta salad with egg", "通心粉或意面沙拉含蛋")
add("Macaroni or pasta salad with tuna", "通心粉或意面沙拉含金枪鱼")
add("Macaroni or pasta salad with crab meat", "通心粉或意面沙拉含蟹肉")
add("Macaroni or pasta salad with shrimp", "通心粉或意面沙拉含虾")
add("Macaroni or pasta salad with tuna and egg", "通心粉或意面沙拉含金枪鱼和蛋")
add("Macaroni or pasta salad with chicken", "通心粉或意面沙拉含鸡肉")
add("Macaroni or pasta salad with cheese", "通心粉或意面沙拉含奶酪")
add("Macaroni or pasta salad with meat", "通心粉或意面沙拉含肉")

# --- mixed rice dishes ---
add("Noodle pudding", "面条布丁")
add("Bibimbap, Korean", "韩式拌饭", note="bibimbap")
add("Rice, fried, meatless", "米饭，炒的，无肉")
add("Rice, fried, NFS", "米饭，炒的，未进一步说明")
add("Rice, fried, with chicken", "米饭，炒的，含鸡肉")
add("Rice, fried, with pork", "米饭，炒的，含猪肉")
add("Rice, fried, with beef", "米饭，炒的，含牛肉")
add("Rice, fried, with shrimp", "米饭，炒的，含虾")
add("Dukboki or Tteokbokki, Korean", "韩式辣炒年糕", note="dukboki, tteokbokki")
add("Sushi, NFS", "寿司，未进一步说明")
add("Sushi roll, avocado", "寿司卷，牛油果")
add("Sushi roll, California", "寿司卷，加州", q="Q2", note="California（加州卷）")
add("Sushi roll, eel", "寿司卷，鳗鱼")
add("Sushi roll, salmon", "寿司卷，三文鱼")
add("Sushi roll, shrimp", "寿司卷，虾")
add("Sushi roll tuna", "寿司卷，金枪鱼")
add("Sushi roll, vegetable", "寿司卷，蔬菜")
add("Sushi, topped with crab", "寿司，蟹肉浇头")
add("Sushi, topped with eel", "寿司，鳗鱼浇头")
add("Sushi, topped with salmon", "寿司，三文鱼浇头")
add("Sushi, topped with shrimp", "寿司，虾浇头")
add("Sushi, topped with tuna", "寿司，金枪鱼浇头")
add("Sushi, topped with egg", "寿司，蛋浇头")
add("Seafood paella, Puerto Rican style", "西班牙海鲜饭，波多黎各式", note="paella")
add("Soupy rice with chicken, Puerto Rican style", "汤泡饭含鸡肉，波多黎各式", q="Q2", note="soupy rice")
add("Soupy rice mixture with chicken and potatoes, Puerto Rican style",
    "汤泡饭混合物，含鸡肉和土豆，波多黎各式", q="Q2", note="soupy rice")
add("Stewed rice, Puerto Rican style", "煨饭，波多黎各式")
add("Rice with squid, Puerto Rican style", "米饭含鱿鱼，波多黎各式")
add("Rice with vienna sausage, Puerto Rican style", "米饭含维也纳香肠，波多黎各式")
add("Rice with Spanish sausage, Puerto Rican style", "米饭含西班牙香肠，波多黎各式")
add("Rice with stewed beans, Puerto Rican style", "米饭含煨豆，波多黎各式")
add("Congee, with meat, poultry, and/or seafood", "粥，含肉、禽肉和/或海鲜")
add("Congee, with meat, poultry, and/or seafood, and vegetables", "粥，含肉、禽肉和/或海鲜，含蔬菜")
add("Congee, with vegetables", "粥，含蔬菜")
add("Congee, with egg", "粥，含蛋")
add("Biryani with vegetables", "印度香饭配蔬菜", note="biryani")
add("Beans and rice, from fast food / restaurant", "豆类和米饭，来自快餐店/餐厅")
add("Kidney beans and rice, from fast food / restaurant", "腰豆和米饭，来自快餐店/餐厅")
add("Black beans and rice, from fast food / restaurant", "黑豆和米饭，来自快餐店/餐厅")
add("Pinto beans and rice, from fast food / restaurant", "斑豆和米饭，来自快餐店/餐厅")
add("Beans and white rice", "豆类和白米饭")
add("Beans and rice, with tomatoes", "豆类和米饭，含番茄")
add("Beans and rice, with meat", "豆类和米饭，含肉")
add("Kidney beans and white rice", "腰豆和白米饭")
add("Black beans and white rice", "黑豆和白米饭")
add("Pinto beans and white rice", "斑豆和白米饭")
add("Beans and brown rice", "豆类和糙米饭")
add("Kidney beans and brown rice", "腰豆和糙米饭")
add("Black beans and brown rice", "黑豆和糙米饭")
add("Pinto beans and brown rice", "斑豆和糙米饭")
add("Rice, cooked with coconut milk", "米饭，用椰奶煮熟")

# --- other rice dishes ---
add("Grape leaves stuffed with rice", "葡萄叶包米饭")
add("Rice croquette", "米饭可乐饼", note="croquette")
add("Stuffed pepper, with meat", "填馅青椒，含肉")
add("Stuffed pepper, with rice and meat", "填馅青椒，含米饭和肉")
add("Stuffed pepper, with rice, meatless", "填馅青椒，含米饭，无肉")
add("Stuffed tomato, with rice and meat", "填馅番茄，含米饭和肉")
add("Stuffed tomato, with rice, meatless", "填馅番茄，含米饭，无肉")
add("Rice pilaf", "米饭抓饭", note="pilaf")
add("Dirty rice", "脏米饭", q="Q2", note="dirty rice")
add("Flavored rice mixture", "调味米饭混合物")
add("Flavored rice mixture with cheese", "调味米饭混合物含奶酪")
add("Flavored rice, brown and wild", "调味米饭，糙米和野米")
add("Flavored rice and pasta mixture", "调味米饭和意面混合物")
add("Flavored rice and pasta mixture, reduced sodium", "调味米饭和意面混合物，减钠")
add("Spanish rice, from restaurant", "西班牙米饭，来自餐厅")
add("Spanish rice, fat added", "西班牙米饭，添加脂肪")
add("Spanish rice, no added fat", "西班牙米饭，未添加脂肪")
add("Spanish rice, NS as to fat", "西班牙米饭，脂肪未指定")
add("Spanish rice with ground beef", "西班牙米饭含绞碎牛肉")
add("Rice dressing", "米饭填料", note="dressing（填料）")
add("Rice with raisins", "米饭含葡萄干")
add("Rice dessert or salad with fruit", "米饭甜点或沙拉，含水果")

# --- Indian / Middle Eastern ---
add("Upma", "乌普玛", q="Q2", note="upma")
add("Dosa, with filling", "多萨饼，含馅料", q="Q2", note="dosa")
add("Vada", "瓦达", q="Q2", note="vada")
add("Tabbouleh", "塔布勒沙拉", q="Q2", note="tabbouleh")

# --- sandwiches ---
add("Vegetable sandwich on white", "蔬菜三明治，白面包")
add("Vegetable sandwich on white, with cheese", "蔬菜三明治，白面包，含奶酪")
add("Vegetable sandwich on wheat", "蔬菜三明治，小麦面包")
add("Vegetable sandwich on wheat, with cheese", "蔬菜三明治，小麦面包，含奶酪")
add("Vegetable sandwich wrap", "蔬菜卷式三明治")
add("Jelly sandwich, NFS", "果冻三明治，未进一步说明")
add("Jelly sandwich, on white bread", "果冻三明治，白面包")
add("Jelly sandwich, on wheat bread", "果冻三明治，小麦面包")

# --- frozen meals ---
add("Noodles with vegetables in tomato-based sauce, diet frozen meal", "面条，含蔬菜，番茄底酱汁，低热量冷冻餐")
add("Spaghetti and meatballs dinner, NFS, frozen meal", "意大利面配肉丸晚餐，未进一步说明，冷冻餐")
add("Spaghetti with meat sauce, diet frozen meal", "意大利面，含肉酱，低热量冷冻餐")
add("Pancakes and sausage, frozen meal", "薄煎饼和香肠，冷冻餐")

# --- soups ---
add("Soup, NFS", "汤，未进一步说明")
add("Soup, noodle, NFS", "汤，面条，未进一步说明")
add("Soup, rice", "汤，米饭")
add("Soup, barley", "汤，大麦")
add("Soup, chicken noodle, canned", "汤，鸡肉面条，罐装")
add("Soup, chicken noodle", "汤，鸡肉面条")
add("Soup, chicken, canned, reduced sodium", "汤，鸡肉，罐装，减钠")
add("Soup, Matzo ball", "汤，无酵饼球")
add("Soup, ramen noodles, water added", "汤，拉面，加水")
add("Ramen bowl, NFS", "拉面碗，未进一步说明")
add("Ramen bowl with beef", "拉面碗含牛肉")
add("Ramen bowl with chicken", "拉面碗含鸡肉")
add("Ramen bowl with fish", "拉面碗含鱼")
add("Ramen bowl, vegetarian", "拉面碗，素食")
add("Ramen bowl with meat and egg", "拉面碗含肉和蛋")
add("Ramen bowl, vegetarian with egg", "拉面碗，素食，含蛋")
add("Soup, wonton", "汤，馄饨")
add("Soup, sopa de fideo aguada", "汤，sopa de fideo aguada（墨西哥细面汤）", q="Q2", note="sopa de fideo aguada")
add("Soup, tortilla", "墨西哥玉米薄饼汤", note="tortilla")

add("Meat substitute, cereal- and vegetable protein-based, fried", "肉类替代品，谷物和蔬菜蛋白基，炸的")

# --- fruit ---
add("Clementine, raw", "克莱门氏小柑橘，生的")
add("Grapefruit, raw", "西柚，生的")
add("Grapefruit, canned", "西柚，罐装")
add("Kumquat, raw", "金橘，生的")
add("Lemon, raw", "柠檬，生的")
add("Lemon pie filling", "柠檬派馅")
add("Lime, raw", "青柠，生的")
add("Orange, raw", "橙子，生的")
add("Orange, canned, NFS", "橙子，罐装，未进一步说明")
add("Orange, canned, juice pack", "橙子，罐装，果汁装")
add("Orange, canned, in syrup", "橙子，罐装，糖水装")
add("Tangerine, raw", "橘子，生的")
add("Grapefruit juice, 100%, freshly squeezed", "西柚汁，100%，鲜榨")
add("Grapefruit juice, 100%, NS as to form", "西柚汁，100%，形态未指定")
add("Grapefruit juice, 100%, canned, bottled or in a carton", "西柚汁，100%，罐装、瓶装或纸盒装")
add("Grapefruit juice, 100%, with calcium added", "西柚汁，100%，添加钙")
add("Lemon juice, 100%, NS as to form", "柠檬汁，100%，形态未指定")
add("Lemon juice, 100%, freshly squeezed", "柠檬汁，100%，鲜榨")
add("Lemon juice, 100%, canned or bottled", "柠檬汁，100%，罐装或瓶装")
add("Lime juice, 100%, NS as to form", "青柠汁，100%，形态未指定")
add("Lime juice, 100%, freshly squeezed", "青柠汁，100%，鲜榨")
add("Lime juice, 100%, canned or bottled", "青柠汁，100%，罐装或瓶装")
add("Orange juice, 100%, NFS", "橙汁，100%，未进一步说明")
add("Orange juice, 100%,  freshly squeezed", "橙汁，100%，鲜榨")
add("Orange juice, 100%, canned, bottled or in a carton", "橙汁，100%，罐装、瓶装或纸盒装")
add("Orange juice, 100%, with calcium added, canned, bottled or in a carton", "橙汁，100%，添加钙，罐装、瓶装或纸盒装")
add("Orange juice, 100%, frozen, reconstituted", "橙汁，100%，冷冻，复原的")
add("Orange juice, 100%, frozen, not reconstituted", "橙汁，100%，冷冻，未复原")
add("Orange juice, 100%, with calcium added, frozen, reconstituted", "橙汁，100%，添加钙，冷冻，复原的")
add("Tangerine juice, 100%", "橘子汁，100%")
add("Fruit juice blend, citrus, 100% juice", "果汁混合物，柑橘，100%果汁")

# dried fruit
add("Dried, fruit, NFS", "干燥水果，未进一步说明")
add("Apple, dried", "苹果，干燥的")
add("Apricot, dried", "杏，干燥的")
add("Blueberries, dried", "蓝莓，干燥的")
add("Cherries, dried", "樱桃，干燥的")
add("Banana chips", "香蕉片")
add("Currants, dried", "醋栗，干燥的", q="Q2", note="currants")
add("Cranberries, dried", "蔓越莓，干燥的")
add("Date", "椰枣")
add("Fig, dried", "无花果，干燥的")
add("Mango, dried", "芒果，干燥的")
add("Papaya, dried", "木瓜，干燥的")
add("Peach, dried", "桃子，干燥的")
add("Pear, dried", "梨，干燥的")
add("Persimmon, dried", "柿子，干燥的")
add("Pineapple, dried", "菠萝，干燥的")
add("Prune, dried", "西梅，干燥的")
add("Raisins", "葡萄干")
add("Fruit, NFS", "水果，未进一步说明")
add("Fruit, pickled", "水果，腌渍的")

# fresh / canned fruit
add("Apple, raw", "苹果，生的")
add("Applesauce, regular", "苹果酱，常规")
add("Applesauce, unsweetened", "苹果酱，未加糖")
add("Applesauce, flavored", "苹果酱，调味")
add("Apple pie filling", "苹果派馅")
add("Apple, baked", "苹果，烘焙的")
add("Apricot, raw", "杏，生的")
add("Apricot, canned", "杏，罐装")
add("Avocado, raw", "牛油果，生的")
add("Banana, raw", "香蕉，生的")
add("Banana, baked", "香蕉，烘焙的")
add("Cantaloupe, raw", "哈密瓜，生的")
add("Melon, frozen", "甜瓜，冷冻")
add("Starfruit, raw", "杨桃，生的")
add("Cherries, maraschino", "樱桃，马拉斯奇诺", q="Q2", note="maraschino")
add("Cherry pie filling", "樱桃派馅")
add("Cherries, raw", "樱桃，生的")
add("Cherries, canned", "樱桃，罐装")
add("Cherries, frozen", "樱桃，冷冻")
add("Dragon fruit", "火龙果")

out_rows = []
missing = []
for fid, name in rows:
    if name in S:
        zh, q, note = S[name]
    else:
        zh = tr_pasta(name)
        if zh is None:
            zh = tr_rice(name)
        if zh is None:
            missing.append(name)
            continue
        q, note = "Q1", ""
    out_rows.append((fid, zh, q, note))

if missing:
    print("MISSING %d:" % len(missing), file=sys.stderr)
    for m in missing:
        print("  " + m, file=sys.stderr)
    raise SystemExit(1)

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(header.split("\t"))
    for r in out_rows:
        w.writerow(r)

print("written:", len(out_rows), file=sys.stderr)
