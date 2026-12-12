# -*- coding: utf-8 -*-
"""Build chunks/foods_004.zh.tsv (AUSNUT 2011-13 names, EN -> zh-Hans).
Style locked by chunks 001-003: head noun first, '，' between qualifiers,
'、' inside coordinate lists, '（）' for parentheticals.
"""
import csv
import re
import sys

SRC = "chunks/foods_004.tsv"
OUT = "chunks/foods_004.zh.tsv"

# ---------------------------------------------------------------- segment map
# Segments are split on ', ' at parenthesis depth 0.
SEG = {
    # -------- heads / foods
    "Asian greens": "亚洲青菜",
    "Asian style": "亚洲风味",
    "B3": "维生素B3",
    "Bubble tea (boba tea)": "珍珠奶茶（波霸奶茶）",
    "Crepe or pancake": "薄饼或煎饼",
    "E & folate & Ca": "维生素E、叶酸和钙",
    "English style": "英式",
    "Fruit peel": "果皮",
    "Indian restaurant (Pakora)": "印度餐厅（Pakora 炸蔬菜饼）",
    "Milk": "牛奶",
    "Millet": "小米",
    "Mineral water": "矿泉水",
    "Mint": "薄荷",
    "Mirin": "味醂",
    "Miso": "味噌",
    "Mixed berry": "混合浆果",
    "Mixed drink": "混合饮品",
    "Mixed fruit": "混合水果",
    "Mixed nuts": "混合坚果",
    "Mixed nuts & dried fruit": "混合坚果与果干",
    "Mixed nuts & seeds": "混合坚果与籽粒",
    "Mixed seafood": "混合海鲜",
    "Mixed seafood (except finfish)": "混合海鲜（不含鱼类）",
    "Mixed vegetables": "混合蔬菜",
    "Moreton bay bug": "莫顿湾螯虾",
    "Mortadella": "摩泰台拉香肠",
    "Mousse": "慕斯",
    "Muesli": "什锦麦片",
    "Muffin": "玛芬",
    "Mulberry": "桑葚",
    "Mullet": "鲻鱼",
    "Mushroom": "蘑菇",
    "Mussel": "贻贝",
    "Mustard": "芥末",
    "Mustard powder": "芥末粉",
    "Mutton": "成羊肉",
    "Mutton-bird": "短尾鹱（mutton bird）",
    "Nectarine": "油桃",
    "Noodle": "面条",
    "Noodle snack": "面条零食",
    "Noodles & pasta": "面条与意面",
    "Nougat": "牛轧糖",
    "Nut": "坚果",
    "Nutmeg": "肉豆蔻",
    "Oat beverage": "燕麦饮品",
    "Oat bran": "燕麦麸",
    "Oats": "燕麦",
    "Octopus": "章鱼",
    "Oil": "食用油",
    "Okra": "秋葵",
    "Olive": "橄榄",
    "Omelette": "煎蛋卷",
    "Onion": "洋葱",
    "Onion ring": "洋葱圈",
    "Oral supplement drink": "口服营养补充饮品",
    "Oral supplement powder": "口服营养补充粉",
    "Orange": "橙",
    "Orange roughy": "橙鲷",
    "Oregano": "牛至",
    "Ostrich": "鸵鸟肉",
    "Oyster": "牡蛎",
    "Paella": "西班牙海鲜饭",
    "Pandanus kernel": "露兜树果仁",
    "Panettone": "潘妮托尼（panettone）",
    "Panna cotta": "意式奶冻（panna cotta）",
    "Pappadam": "印度薄脆饼",
    "Paprika": "红椒粉",
    "Parsley": "欧芹",
    "Parsnip": "欧防风",
    "Passionfruit": "百香果",
    "Pasta": "意面",
    "Pasta dish": "意面菜肴",
    "Pasta in cream based sauce": "奶油基酱汁意面",
    "Pasta in tomato based sauce": "番茄基酱汁意面",
    "Paste": "酱料",
    "Pastry": "酥皮点心",
    "Pasty": "康沃尔馅饼",
    "Pate": "肉酱（pâté）",
    "Pavlova": "帕夫洛娃蛋糕",
    "Pawpaw (papaya)": "番木瓜",
    "Pea": "豌豆",
    "Peach": "桃",
    "Peanut butter": "花生酱",
    "Pear": "梨",
    "Pectin": "果胶",
    "Pepper": "胡椒",
    "Pickles": "酸黄瓜（pickles）",
    "Persimmon": "柿子",
    "Pie": "派",
    "Pigeon (squab)": "鸽子（乳鸽）",
    "Pikelet": "澳式小圆饼",
    "Pineapple": "菠萝",
    "Pipi": "蛤蜊（pipi）",
    "Pizza": "披萨",
    "Plantain": "大蕉",
    "Plum": "李子",
    "Pomegranate": "石榴",
    "Popcorn": "爆米花",
    "Pork": "猪肉",
    "Pork rind/crackling": "猪皮脆片（crackling）",
    "Porridge": "麦片粥",
    "Possum": "负鼠肉",
    "Potato": "马铃薯",
    "Potato bake": "焗马铃薯",
    "Potato crisps or chips": "薯片",
    "Vegetables": "蔬菜",
    # -------- qualifiers
    "added Ca": "添加钙",
    "added chicken": "添加鸡肉",
    "added dried fruit": "添加果干",
    "added fat": "添加油脂",
    "added fish/seafood": "添加鱼类或海鲜",
    "added meat": "添加肉",
    "added phytosterols": "添加植物甾醇",
    "added processed meat": "添加加工肉类",
    "added sugar": "添加糖",
    "added sugar & salt": "添加糖和盐",
    "added vegetables": "添加蔬菜",
    "added vitamins & minerals (Ensure)": "添加维生素和矿物质（Ensure）",
    "added vitamins & minerals (Sustagen Everyday)": "添加维生素和矿物质（Sustagen Everyday）",
    "added vitamins & minerals (Sustagen Hospital)": "添加维生素和矿物质（Sustagen Hospital）",
    "added vitamins & minerals (Sustagen Kid Essentials)": "添加维生素和矿物质（Sustagen Kid Essentials）",
    "added vitamins A & D": "添加维生素A和D",
    "added vitamins B2": "添加维生素B2",
    "added vitamins B2, B3, E & folate & Ca": "添加维生素B2、B3、E、叶酸和钙",
    "air-popped": "热风膨化",
    "all cuts": "所有部位",
    "all flavours": "所有口味",
    "almond": "杏仁",
    "almond meal": "杏仁粉",
    "apple": "苹果",
    "apple & berry": "苹果与浆果",
    "aquacultured": "养殖",
    "bacon": "培根",
    "baked": "烤制",
    "baked or roasted": "烤制或烘烤",
    "banana": "香蕉",
    "beef sausage patty": "牛肉香肠饼",
    "belly": "腹肉（五花）",
    "berry": "浆果",
    "black or white": "黑或白",
    "blend of monounsaturated vegetable oils": "单不饱和植物油混合物",
    "blend of polyunsaturated vegetable oils": "多不饱和植物油混合物",
    "blended oil": "混合油",
    "boiled": "水煮",
    "boiled, microwaved or steamed": "水煮、微波或蒸制",
    "bolognese sauce": "博洛尼亚肉酱",
    "bran": "麸皮",
    "brazil": "巴西坚果",
    "breadcrumb coating": "面包糠裹层",
    "brown rice": "糙米",
    "brown skin": "褐皮",
    "brown skinned": "褐皮",
    "buckwheat or soba": "荞麦或荞麦面（soba）",
    "butter": "黄油",
    "butter flavoured": "黄油味",
    "cake-style": "蛋糕型",
    "canned": "罐装",
    "canned in brine": "盐水罐装",
    "canned in oil": "油浸罐装",
    "canned in pear juice": "梨汁罐装",
    "canned in pineapple juice": "菠萝汁罐装",
    "canned in syrup": "糖水罐装",
    "canola": "芥花籽油",
    "carrot": "胡萝卜",
    "carrot, corn & peas/beans": "胡萝卜、玉米与豌豆或豆类",
    "carrot, pumpkin or sweet potato": "胡萝卜、南瓜或红薯",
    "cashew": "腰果",
    "cashew & macadamia": "腰果与夏威夷果",
    "cashew & walnut": "腰果与核桃",
    "casseroled": "砂锅炖制",
    "cheese": "奶酪",
    "cheese &/or cream": "奶酪和/或奶油",
    "cheese &/or sour cream": "奶酪和/或酸奶油",
    "chestnut": "栗子",
    "chicken": "鸡肉",
    "chicken & vegetable": "鸡肉与蔬菜",
    "chicken egg": "鸡蛋",
    "children's": "儿童型",
    "chips": "薯条",
    "chocolate": "巧克力",
    "chocolate flavour": "巧克力味",
    "chocolate or choc-chip": "巧克力或巧克力碎",
    "chop": "带骨排",
    "choux": "泡芙面团",
    "coated": "裹层",
    "coated in honey": "蜂蜜裹层",
    "coconut": "椰子油",
    "commercial": "市售",
    "common": "普通",
    "contains fish & shellfish": "含鱼类与贝类",
    "cooked": "熟的",
    "cooked without added sauce": "未添加酱汁烹制",
    "corn & peas/beans": "玉米与豌豆或豆类",
    "cottonseed": "棉籽油",
    "cow": "",
    "crackling": "脆皮（crackling）",
    "cream style": "奶油型",
    "curry style": "咖喱型",
    "dairy": "乳制品",
    "dairy based sauce": "乳基酱汁",
    "davidson": "戴维森李（davidson）",
    "deep fried": "深油炸",
    "deep fried or fried": "深油炸或油炸",
    "deep-fried": "深油炸",
    "diced/stir-fry strips": "切丁或炒制肉条",
    "drained": "沥干",
    "dried": "干制",
    "dried fruit": "果干",
    "dried fruit & nuts": "果干与坚果",
    "dried fruit & seeds (trail mix)": "果干与籽粒（trail mix 什锦果仁）",
    "dried powder": "干粉",
    "dry": "干",
    "dry mix": "干粉混合物",
    "dry powder": "干粉",
    "dumpling wrapper": "饺子皮",
    "egg": "鸡蛋",
    "fan fillet": "扇形里脊",
    "fast food chain": "快餐连锁店",
    "fat not further defined": "油脂未进一步说明",
    "filled with bacon": "填馅，配培根",
    "filled with cheese &/or sour cream": "填馅，配奶酪和/或酸奶油",
    "filled with legumes &/or vegetables": "填馅，配豆类和/或蔬菜",
    "filled with meat": "填馅，配肉类",
    "filled with spinach & cheese": "填馅，配菠菜与奶酪",
    "filled with vegetables": "填馅，配蔬菜",
    "filled with vegetables & meat": "填馅，配蔬菜与肉类",
    "filo (fillo)": "酥皮薄片（filo）",
    "fish or seafood": "鱼类或海鲜",
    "flavoured": "调味",
    "flesh": "净肉",
    "fluid": "液态",
    "for pasta recipes": "用于意面食谱",
    "for use in all other curry recipes": "用于其他咖喱食谱",
    "for use in baked product recipes & deep fried takeaway foods": "用于烘焙产品食谱与深油炸外卖食品",
    "for use in casserole & curry recipes": "用于砂锅菜与咖喱食谱",
    "for use in mixed dishes": "用于混合菜肴",
    "for use in quiche recipes": "用于乳蛋饼食谱",
    "for use in stir fry recipes": "用于炒菜食谱",
    "forequarter (chop, roast, neck)": "前躯（带骨排、烘烤部位、颈肉）",
    "forequarter shoulder": "前躯肩肉",
    "fresh": "新鲜",
    "fried": "油炸",
    "fried or deep-fried": "油炸或深油炸",
    "fruit mince": "百果馅（fruit mince）",
    "gluten free": "无麸质",
    "goat": "山羊奶",
    "grapeseed": "葡萄籽油",
    "green": "绿",
    "green or black": "绿或黑",
    "green skin": "绿皮",
    "grilled or BBQ'd": "烧烤",
    "ground": "研磨",
    "ham/bacon": "火腿或培根",
    "hash brown": "薯饼",
    "hazelnut": "榛子",
    "head": "头肉",
    "homemade": "家庭自制",
    "honey & nuts": "蜂蜜与坚果",
    "increased protein": "蛋白质强化",
    "instant": "速溶",
    "intense sweetened or diet": "添加高强度甜味剂或低热量型",
    "juice only": "仅果汁",
    "kebab": "烤肉串",
    "lean": "瘦",
    "leg": "腿肉",
    "leg steak (rump)": "腿排（臀肉）",
    "lemon meringue": "柠檬蛋白霜",
    "linseed & sunflower seed (LSA)": "亚麻籽与葵花籽（LSA）",
    "linseed or flaxseed": "亚麻籽油",
    "liverwurst": "肝肠（liverwurst）",
    "loin chop": "里脊排（腰背排）",
    "loin roast": "里脊烤肉（腰背）",
    "low fat": "低脂",
    "macadamia": "夏威夷果",
    "made from dried powder & cow's milk or water": "用干粉与牛奶或水冲调",
    "made from dry mix": "用干粉混合物制作",
    "made from skim dry powder & water": "用脱脂奶粉与水冲调",
    "made with bacon": "配培根",
    "made with cheese &/or cream": "配奶酪和/或奶油",
    "made with cow's milk": "用牛奶制作",
    "made with cow's milk & tapioca pearls": "用牛奶与木薯珍珠制作",
    "made with cow's milk & water": "用牛奶与水制作",
    "made with mixed vegetables & cream &/or cheese": "配混合蔬菜、奶油和/或奶酪",
    "made with water": "用水冲调",
    "marinated": "腌制",
    "mashed": "捣泥",
    "mature": "成熟",
    "meat": "肉类",
    "meat & kidney": "肉类与肾脏",
    "meat & kidney (steak)": "牛排与肾脏",
    "meat & vegetable (e.g. supreme)": "肉类与蔬菜（如至尊 supreme）",
    "meat & vegetable filling": "肉类与蔬菜馅",
    "meat (e.g. meat lovers, pepperoni)": "肉类（如肉食爱好者 meat lovers、意式辣香肠 pepperoni）",
    "meat filling": "肉馅",
    "medallion or loin": "肉片或里脊",
    "medallion or loin steak": "肉排或里脊排",
    "microwaved": "微波加热",
    "microwaved or steamed": "微波或蒸制",
    "mince": "绞肉",
    "mini": "小",
    "mixed grain": "混合谷物",
    "monounsaturated oil": "单不饱和油",
    "moon steak": "月亮肉排（moon steak）",
    "mustard": "芥末",
    "mustard seed": "芥菜籽油",
    "nashi": "沙梨（nashi）",
    "native": "原生种",
    "natural": "天然",
    "navel": "脐橙",
    "no added fat": "未添加油脂",
    "no added fat or salt": "未添加油脂或盐",
    "no added oil or salt": "未添加油或盐",
    "no added salt": "未添加盐",
    "no added sugar or salt": "未添加糖或盐",
    "no fat removed": "未去除脂肪",
    "not further defined": "未进一步说明",
    "nugget or royal": "薯球或大薯块",
    "gem": "薯块",
    "nuts": "坚果",
    "nuts & seeds": "坚果与籽粒",
    "oil based sauce": "油基酱汁",
    "olive": "橄榄油",
    "organic": "有机",
    "oriental": "香菇",
    "other flavours": "其他口味",
    "pacific": "太平洋",
    "palm": "棕榈油",
    "par-fried in canola oil": "芥花籽油预炸",
    "peanut": "花生",
    "pecan": "碧根果",
    "peeled": "去皮",
    "pickled": "腌渍",
    "pimento stuffed": "填馅（pimento 甜椒）",
    "pine": "松子",
    "pistachio": "开心果",
    "plain": "原味",
    "poached": "水波煮",
    "powder": "粉末",
    "prawn/seafood": "虾或海鲜",
    "pre-mixed": "预调",
    "prepared with cow's milk": "用牛奶调配",
    "prepared with water": "用水调配",
    "processed meat": "加工肉类",
    "puff": "起酥",
    "pulp": "果肉",
    "pumpkin": "南瓜",
    "pumpkin or sweet potato": "南瓜或红薯",
    "purchased frozen": "冷冻购买品",
    "quince": "榅桲",
    "raspberry & white chocolate": "覆盆子与白巧克力",
    "raw": "生的",
    "raw/natural": "生的或天然",
    "ready to drink": "即饮",
    "reduced fat": "减脂",
    "reduced fat (~1%)": "减脂（约1%）",
    "reformed (pringles)": "重组成型（Pringles）",
    "regular fat": "常规脂肪",
    "regular fat (~3.5%)": "常规脂肪（约3.5%）",
    "rice (congee)": "米粥",
    "rice bran": "米糠油",
    "rice stick": "米粉条",
    "roast": "烘烤",
    "roasted": "烘烤",
    "rolled": "压片",
    "rolled oats": "燕麦片",
    "round": "后腿肉",
    "round mini roast": "后腿小烤肉",
    "rump": "臀肉",
    "safflower": "红花籽油",
    "salt & vinegar flavoured": "盐醋味",
    "salted": "加盐",
    "savoury": "咸味",
    "scallop": "扇贝形片（potato scallop）",
    "scotch roast": "肩胛烤肉（scotch）",
    "separable fat": "可分离脂肪",
    "sesame": "芝麻油",
    "shortcrust": "酥皮",
    "shrimp": "虾",
    "skim": "脱脂",
    "skim (~0.1% fat)": "脱脂（脂肪约0.1%）",
    "smoked": "烟熏",
    "snack": "零食型",
    "soya (soy) bean paste": "大豆酱",
    "soybean": "大豆油",
    "spare ribs": "排骨",
    "spinach": "菠菜",
    "spirit & energy drink": "烈酒与能量饮料",
    "spirit & tonic": "烈酒与汤力水",
    "split": "裂瓣",
    "spring": "小葱",
    "spring roll": "春卷皮",
    "standard dilution": "标准比例冲调",
    "steak": "肉排",
    "steamed or stewed": "蒸制或炖煮",
    "stewed": "炖煮",
    "stir-fried": "炒制",
    "straws (french fries)": "细条（straws）",
    "stuffed": "填馅",
    "sugar sweetened": "加糖",
    "sunflower": "葵花籽油",
    "sweet": "甜味",
    "sydney rock": "悉尼岩蚝（sydney rock）",
    "syrup only": "仅糖水",
    "takeaway": "外卖",
    "takeaway outlet": "外卖店",
    "thin base": "薄底",
    "toasted": "烘烤",
    "tomato based sauce": "番茄基酱汁",
    "topped with potato": "表面覆马铃薯",
    "topped with whipped cream": "表面覆打发奶油",
    "topped with whipped cream & fresh fruit": "表面覆打发奶油与新鲜水果",
    "traditional": "传统",
    "uncooked": "未烹制",
    "undrained": "未沥干",
    "unfilled": "无夹馅",
    "unflavoured": "原味",
    "unfortified": "未强化",
    "unpeeled": "带皮",
    "unprocessed": "未加工",
    "unsalted": "未加盐",
    "unsweetened": "未加糖",
    "untoasted or natural": "未烘烤或天然",
    "untoasted or natural style": "未烘烤或天然型",
    "valencia": "巴伦西亚（valencia）",
    "vanilla": "香草味",
    "vanilla flavour": "香草味",
    "vegetable": "蔬菜",
    "vegetable oil": "植物油",
    "walnut": "核桃",
    "wasabi": "山葵",
    "wheat": "小麦",
    "wheat with egg": "小麦鸡蛋面",
    "white": "白",
    "white skinned": "白皮",
    "wholemeal": "全麦",
    "wild caught": "野生捕获",
    "wild-harvested": "野生采集",
    "with added dried fruit": "添加果干",
    "with cheese & egg": "配奶酪与蛋",
    "with peanuts": "配花生",
    "with seafood": "配海鲜",
    "without pastry": "无酥皮",
    "without peanut": "不含花生",
    "without peanuts": "不含花生",
    "without seafood": "不含海鲜",
    "yellow": "黄",
}

# ------------------------------------------------------- per-row overrides
# food_id -> (zh, note)   note may be ""
OV = {
    # ---- milk block: 'cow' folds into 牛奶, powder heads become 奶粉
    "40005605": ("牛奶，液态，用脱脂奶粉与水按标准比例冲调",
                 "cow 已含于「牛奶」；standard dilution 标准比例冲调"),
    "40005646": ("山羊奶，液态，常规脂肪", "Milk, goat 作山羊奶"),
    "40005647": ("母乳，成熟乳，液态",
                 "human/breast, mature 作母乳、成熟乳"),
    "40005648": ("奶粉，牛奶，常规脂肪", "powder 前置作奶粉；cow 作牛奶"),
    "40005649": ("奶粉，牛奶，常规脂肪，添加维生素A和D", "powder 前置作奶粉；cow 作牛奶"),
    "40005650": ("奶粉，牛奶，常规脂肪，未强化", "powder 前置作奶粉；cow 作牛奶"),
    "40005652": ("奶粉，牛奶，脱脂", "powder 前置作奶粉；cow 作牛奶"),
    "40005654": ("奶粉，山羊奶，常规脂肪", "powder 前置作奶粉"),
    # ---- misc structural rewrites
    "40005702": ("味噌（大豆酱）", "soya (soy) 为源拼写变体"),
    "40005954": ("香菇，熟的", "oriental 指香菇（shiitake）"),
    "40005956": ("香菇，生的", "oriental 指香菇（shiitake）"),
    "40006005": ("短尾鹱肉（mutton bird），熟的",
                 "mutton-bird 短尾鹱（澳洲食用海鸟）"),
    "40006117": ("油莎草块茎，去皮，生的", "nutgrass 油莎草，块茎可食"),
    "40006165": ("食用油，椰油起酥脂（copha）", "copha 椰油起酥脂（澳洲品牌）"),
    "40006154": ("食用油，杏仁油", ""),
    "40006169": ("食用油，夏威夷果油", ""),
    "40006170": ("食用油，玉米油", "maize (corn) 玉米"),
    "40006183": ("食用油，花生油", ""),
    "40006191": ("食用油，植物油", ""),
    "40006624": ("甜椒，填馅，腌制", "源 Pepper 指甜椒（capsicum）"),
    "40006474": ("榅桲酱", "quince paste 榅桲酱"),
    "40006476": ("虾酱", "shrimp paste 虾酱"),
    "40006478": ("山葵酱，市售", "wasabi paste 山葵酱"),
    "40006638": ("酸黄瓜（pickles），芥末味，甜味", "pickles 指腌黄瓜"),
    "40006489": ("饺子皮，生的", "dumpling wrapper 饺子皮"),
    "40006514": ("春卷皮，家庭自制，生的", "spring roll pastry 春卷皮"),
    "40006519": ("鸡肝酱（pâté de foie）", "pâté de foie 鸡肝酱"),
    "40006520": ("肝肠肉酱（liverwurst）", "liverwurst 肝肠"),
    "40006675": ("派，牛排与肾脏，罐装", "steak & kidney 牛排与肾脏（英式传统馅料）"),
    "40006697": ("野猪肉，野生捕获，熟的", "源 Pig (pork) 指野猪"),
    "40007142": ("米粥，用水冲调", "rice (congee) 指米粥"),
    "40007203": ("马铃薯，扇贝形片（potato scallop），深油炸，加盐",
                 "potato scallop 裹面糊炸马铃薯片"),
    "40007284": ("马铃薯，薯块、薯球或大薯块，冷冻购买品，烤制",
                 "gem, nugget or royal 为薯块、薯球、大薯块三种形态"),
    "40007285": ("马铃薯，薯块、薯球或大薯块，冷冻购买品，深油炸或油炸",
                 "gem, nugget or royal 为薯块、薯球、大薯块三种形态"),
    "40007286": ("马铃薯，薯块、薯球或大薯块，冷冻购买品，芥花籽油预炸，生的",
                 "gem, nugget or royal 为薯块、薯球、大薯块三种形态"),
    "40005814": ("蔬菜，填馅", ""),
    "40006249": ("小葱，熟的", "Onion, spring 指小葱"),
    "40006250": ("小葱，生的", "Onion, spring 指小葱"),
    "40005740": ("混合坚果与籽粒，杏仁、亚麻籽与葵花籽（LSA），未加盐",
                 "LSA = linseed, sunflower seed & almond（亚麻籽、葵花籽与杏仁）"),
    "40005747": ("混合坚果，杏仁、腰果与核桃，未加盐", ""),
    "40007077": ("猪肉，小烤肉，瘦，生的", ""),
    "40005806": ("混合蔬菜，胡萝卜、南瓜或红薯，熟的，添加油脂", ""),
    "40005807": ("混合蔬菜，胡萝卜、南瓜或红薯，熟的，未添加油脂", ""),
    "40005813": ("混合蔬菜，胡萝卜、玉米与豌豆或豆类，熟的", ""),
    "40006946": ("猪头肉，熟的", "Pork, head 作猪头肉"),
}

# notes keyed by food_id (Q1 rows may still carry notes)
NOTE = {
    "40005613": "",
    "40005662": "boba tea 波霸奶茶",
    "40005740": "LSA = linseed, sunflower seed & almond（亚麻籽、葵花籽与杏仁）",
    "40005749": "trail mix 什锦果仁混合",
    "40005750": "trail mix 什锦果仁混合",
    "40006199": "pimento 甜椒（填馅橄榄）",
    "40006304": "pandanus kernel 露兜树果仁",
    "40006312": "panna cotta 意式奶冻",
    "40006686": "fruit mince 百果馅（果干与果仁馅）",
    "40006295": "pakora 印度炸蔬菜饼（裹面糊油炸）",
    "40006321": "",
    "40006397": "",
    "40006496": "filo (fillo) 酥皮薄片",
    "40006497": "filo (fillo) 酥皮薄片",
    "40006500": "",
    "40006659": "meat & kidney 肉类与肾脏（传统馅料）",
    "40006674": "",
    "40006718": "pipi 澳洲双壳贝（蛤蜊类）",
    "40006774": "meat lovers 肉食爱好者；pepperoni 意式辣香肠",
    "40006775": "meat lovers 肉食爱好者；pepperoni 意式辣香肠",
    "40006776": "meat lovers 肉食爱好者；pepperoni 意式辣香肠",
    "40006778": "meat lovers 肉食爱好者；pepperoni 意式辣香肠",
    "40006797": "supreme 至尊（多种配料）",
    "40006800": "supreme 至尊（多种配料）",
    "40006801": "supreme 至尊（多种配料）",
    "40006803": "supreme 至尊（多种配料）",
    "40006843": "",
    "40007296": "",
}

ONION_MATURE = "mature 此处指成熟洋葱（采收成熟期），非陈化"

ROMAN = re.compile(r"[A-Za-z]")
VITAMIN = re.compile(r"[A-Z]\d*")
VITAMIN_ONLY = re.compile(r"[A-Z]\d*")
LATIN = re.compile(r"[A-Za-z\u00c0-\u017f]+(?: [A-Za-z\u00c0-\u017f]+)*")
FORCE_Q2 = {"40005740"}


METH = {
    "baked, roasted, fried, stir-fried, grilled or BBQ'd": "烤制、烘烤、油炸、炒制、烧烤",
    "baked, roasted, fried, grilled or BBQ'd": "烤制、烘烤、油炸、烧烤",
    "boiled, casseroled, microwaved, poached, steamed or stewed":
        "水煮、砂锅炖制、微波加热、水波煮、蒸制或炖煮",
    "boiled, microwaved or steamed": "水煮、微波或蒸制",
}
VIT = "added vitamins B2, B3, E & folate & Ca"
VIT_TOKEN = "\x01VIT\x01"


def split_segs(name):
    name = name.replace(VIT, VIT_TOKEN)
    for k in sorted(METH, key=len, reverse=True):
        name = name.replace(k, "\x01M" + str(list(METH).index(k)) + "\x01")
    out, cur, depth = [], "", 0
    i = 0
    while i < len(name):
        ch = name[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if name[i:i + 2] == ", " and depth == 0:
            out.append(cur)
            cur = ""
            i += 2
            continue
        cur += ch
        i += 1
    out.append(cur)
    return [s.strip() for s in out]


def translate(fid, name):
    if fid in OV:
        zh, note = OV[fid]
        return zh, note
    segs = split_segs(name)
    parts, missing = [], []
    for s in segs:
        if s.startswith("\x01M") and s.endswith("\x01"):
            parts.append(list(METH.values())[int(s[2:-1])])
            continue
        if s == VIT_TOKEN:
            parts.append("添加维生素B2、B3、E、叶酸和钙")
            continue
        if s in SEG:
            z = SEG[s]
            if z:
                parts.append(z)
        else:
            missing.append(s)
            parts.append(s)
    if missing:
        raise SystemExit("MISSING SEG %s %r" % (fid, missing))
    zh = "，".join(parts)
    note = NOTE.get(fid, "")
    if "mature" in segs and any(s.startswith("Onion") or s == "Onion" for s in segs):
        note = ONION_MATURE
    if "cow" in segs:
        note = "cow 已含于「牛奶」"
    return zh, note


def main():
    rows = []
    with open(SRC, encoding="utf-8", newline="") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            fid, name = line.split("\t")
            rows.append((fid, name))

    out = []
    for fid, name in rows:
        zh, note = translate(fid, name)
        if fid in FORCE_Q2 or ROMAN.search(VITAMIN.sub("", zh)):
            grade = "Q2"
        else:
            grade = "Q1"
        if not note and grade == "Q2":
            toks = []
            for t in LATIN.findall(zh):
                t = t.strip()
                if not t or VITAMIN_ONLY.fullmatch(t):
                    continue
                if t not in toks:
                    toks.append(t)
            note = "、".join(toks) + " 按源保留"
        out.append([fid, zh, grade, note])

    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL,
                       lineterminator="\n")
        w.writerow(["food_id", "food_name_zh", "quality_grade", "note"])
        w.writerows(out)

    print("rows:", len(out))
    for r in out:
        print("\t".join(r))


if __name__ == "__main__":
    main()
