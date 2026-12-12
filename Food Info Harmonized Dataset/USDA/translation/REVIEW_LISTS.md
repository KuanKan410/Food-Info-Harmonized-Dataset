# USDA 中文食物名 —— 人工复核清单

> 处理方案：**A**（保留现有译文不改，另出清单供人工复核）。
> 数据源：`foods_zh.csv`，共 13,658 条；`food_id` 全局唯一，数据无冲突。
>
> **更新（2026-12-12）**：20 组术语碰撞已消歧、1 行跨块不一致已修复、
> 26 条 Q3 已精修为 Q2。修复详情见 `DELIVERY_REPORT.md` 第六节。

## 一、总览

| 类别 | 组数 | 条目数 | 是否翻译问题 |
| --- | --- | --- | --- |
| A 术语碰撞（英文语义不同，中文相同） | 37 | 79 | **是，需人工判断** |
| B 单复数差异（Nectarine / Nectarines） | 29 | 60 | 否 |
| C 源数据同名（不同来源库同名条目） | 153 | 335 | 否 |
| 合计 | 219 | 474 | — |
| 另有 Q3 待精修条目 | — | 26 | 建议定向精修 |

## 二、A 类：术语碰撞（共 37 组，其中建议区分 20 组）

同一中文名对应英文不同。经逐组比对，多数只是同义表述差异（中文相同即正确），**建议区分的有 20 组**（下表排在前面）。如需区分，仅需改 `food_name_zh`，不影响 `food_id` 与数值。

| 建议 | 组大小 | 中文名 | 对应英文名（food_id） | 理由 |
| --- | --- | --- | --- | --- |
| 区分 | 5 | 羽衣甘蓝，生的 | Kale, raw（168421）；Collards, raw（170406）；Kale, raw（323505）；Collards, raw（2709576）；Kale, raw（2709599） | Collards / Kale 是两种不同蔬菜 |
| 区分 | 3 | 奶酪，帕玛森，磨碎 | Cheese, parmesan, grated（171247）；Cheese, parmesan, shredded（173431）；Cheese, parmesan, grated（325036） | 磨碎 / 切丝，形态不同 |
| 区分 | 3 | 水田芥，生的 | Watercress, raw（170068）；Cress, raw（2709586）；Watercress, raw（2709639） | Cress 泛指水田芥类，Watercress 为豆瓣菜 |
| 区分 | 2 | ON THE BORDER，奶酪玉米卷饼 | ON THE BORDER, cheese quesadilla（169034）；ON THE BORDER, cheese enchilada（169854） | 墨西哥薄饼 / 辣酱玉米卷，不同菜品 |
| 区分 | 2 | 婴幼儿饼干 | Baby Toddler cookie（2708130）；Baby Toddler crackers（2708190） | Cookie 甜饼干 / Crackers 咸味饼干 |
| 区分 | 2 | 水田芥，熟的 | Cress, cooked（2709587）；Watercress, cooked（2709640） | Cress 泛指水田芥类，Watercress 为豆瓣菜 |
| 区分 | 2 | 火腿，绞碎 | Ham, minced（173865）；Ham, ground（2705881） | 细绞 / 粗绞，粒度为不同加工 |
| 区分 | 2 | 玉米片，减钠 | Corn chips, reduced sodium（2708205）；Tortilla chips, reduced sodium（2708212） | 玉米片 / 墨西哥玉米片，不同产品 |
| 区分 | 2 | 玉米片，原味 | Corn chips, plain（2708196）；Tortilla chips, plain（2708202） | 玉米片 / 墨西哥玉米片，不同产品 |
| 区分 | 2 | 玉米片，调味 | Corn chips, flavored（2708197）；Tortilla chips, flavored（2708204） | 玉米片 / 墨西哥玉米片，不同产品 |
| 区分 | 2 | 米饼 | Rice crackers（173161）；Rice cake（2708162） | 米饼 / 米制膨化饼，不同产品 |
| 区分 | 2 | 羽衣甘蓝，冷冻，熟的，未添加脂肪 | Collards, frozen, cooked, no added fat（2709578）；Kale, frozen, cooked, no added fat（2709601） | Collards / Kale 是两种不同蔬菜 |
| 区分 | 2 | 羽衣甘蓝，形态未指定，熟的 | Collards, NS as to form, cooked（2709579）；Kale, NS as to form, cooked（2709602） | Collards / Kale 是两种不同蔬菜 |
| 区分 | 2 | 羽衣甘蓝，新鲜，熟的，未添加脂肪 | Collards, fresh, cooked, no added fat（2709577）；Kale, fresh, cooked, no added fat（2709600） | Collards / Kale 是两种不同蔬菜 |
| 区分 | 2 | 羽衣甘蓝，熟的，煮的，沥干的，加盐 | Collards, cooked, boiled, drained, with…（168523）；Kale, cooked, boiled, drained, with salt（169355） | Collards / Kale 是两种不同蔬菜 |
| 区分 | 2 | 羽衣甘蓝，熟的，煮的，沥干的，无盐 | Kale, cooked, boiled, drained, without …（169238）；Collards, cooked, boiled, drained, with…（170407） | Collards / Kale 是两种不同蔬菜 |
| 区分 | 2 | 餐厅，墨西哥，奶酪玉米卷饼 | Restaurant, Mexican, cheese quesadilla（169035）；Restaurant, Mexican, cheese enchilada（169855） | 墨西哥薄饼 / 辣酱玉米卷，不同菜品 |
| 区分 | 2 | 饼干，未进一步说明 | Cookie, NFS（2707899）；Crackers, NFS（2708132） | Cookie 甜饼干 / Crackers 咸味饼干 |
| 区分 | 2 | 饼干，燕麦 | Cookie, oatmeal（2707945）；Crackers, oatmeal（2708136） | Cookie 甜饼干 / Crackers 咸味饼干 |
| 区分 | 2 | 香料，茴香籽 | Spices, anise seed（171316）；Spices, fennel seed（171323） | 茴芹籽 / 小茴香籽，不同香料 |
| 可保留 | 2 | 乳清，甜，干 | Whey, sweet, dried（171283）；Whey, sweet, dry（2705586） | 干制，仅词形差异 |
| 可保留 | 2 | 口香糖，无糖 | Chewing gum, sugarless（169882）；Chewing gum, sugar free（2710372） | 无糖，同义 |
| 可保留 | 2 | 奶酪，巴氏杀菌再制，美式，维生素D强化 | Cheese, pasteurized process, American, …（170853）；Cheese, pasteurized process, American, …（325198） | 强化方式表述差异 |
| 可保留 | 2 | 奶酪，瑞士，低脂 | Cheese, swiss, low fat（168141）；Cheese, Swiss, reduced fat（2705737） | 低脂同一含义的两种英文写法 |
| 可保留 | 2 | 奶酪，蒙特雷，低脂 | Cheese, monterey, low fat（168098）；Cheese, Monterey, reduced fat（2705721） | 低脂同一含义的两种英文写法 |
| 可保留 | 2 | 牛奶谷物棒 | Milk and cereal bar（174650）；Milk 'n Cereal bar（2708086） | 同一产品名写法差异 |
| 可保留 | 2 | 牛奶，酪乳，液态，发酵，低脂 | Milk, buttermilk, fluid, cultured, redu…（167697）；Milk, buttermilk, fluid, cultured, lowf…（170874） | 低脂同一含义的两种英文写法 |
| 可保留 | 2 | 番茄酱 | Catsup（168556）；Ketchup（2709733） | 番茄沙司的两种拼写 |
| 可保留 | 2 | 薄煎饼，全麦，干粉混合物，不完全 | Pancakes, whole wheat, dry mix, incompl…（171853）；Pancakes, whole-wheat, dry mix, incompl…（172776） | 全麦，仅连字符差异 |
| 可保留 | 2 | 面包，皮塔饼，全麦 | Bread, pita, whole-wheat（174916）；Bread, pita, whole wheat（2707730） | 全麦，仅连字符差异 |
| 可保留 | 2 | 饼干，巧克力威化 | Cookies, chocolate wafers（172714）；Cookie, chocolate wafer（2707924） | 同义表述，中文相同属正常 |
| 可保留 | 2 | 饼干，椰子马卡龙 | Cookies, coconut macaroon（171847）；Cookie, macaroon（2707936） | 同义表述，中文相同属正常 |
| 可保留 | 2 | 饼干，燕麦，含葡萄干 | Cookies, oatmeal, with raisins（174963）；Cookie, oatmeal, with raisins（2707946） | 同义表述，中文相同属正常 |
| 可保留 | 2 | 饼干，糖威化，巧克力涂层 | Cookies, sugar wafer, chocolate-covered（174088）；Cookie, sugar wafer, chocolate-covered（2707919） | 同义表述，中文相同属正常 |
| 可保留 | 2 | 饼干，糖蜜 | Cookies, molasses（172724）；Cookie, molasses（2707942） | 同义表述，中文相同属正常 |
| 可保留 | 2 | 饼干，黄油酥饼，低脂 | Cookies, shortbread, reduced fat（174087）；Cookie, shortbread, reduced fat（2707965） | 同义表述，中文相同属正常 |
| 可保留 | 2 | 鱼，三文鱼，大西洋，养殖，生的 | Fish, salmon, Atlantic, farmed, raw（175167）；Fish, salmon, Atlantic, farm raised, raw（2684441） | 养殖，仅措辞差异 |

## 三、B 类：单复数差异（非翻译问题，共 29 组）

英文仅差单复数或大小写，中文相同属正常。列出以便核对，无需处理。

| 组大小 | 中文名 | 英文名（food_id） |
| --- | --- | --- |
| 3 | 油桃，生的 | Nectarines, raw（169914）；Nectarines, raw（327357）；Nectarine, raw（2709245） |
| 3 | 芜菁，生的 | Turnips, raw（170465）；Turnip, raw（2709809）；Turnips, raw（2747674） |
| 2 | 克莱门氏小柑橘，生的 | Clementines, raw（168195）；Clementine, raw（2709164） |
| 2 | 冰淇淋，香草味 | Ice creams, vanilla（167575）；Ice cream, vanilla（2705630） |
| 2 | 土豆煎饼 | Potato pancakes（170092）；Potato pancake（2709552） |
| 2 | 小圆面包，黑麦粗面包 | Rolls, pumpernickel（168126）；Roll, pumpernickel（2707767） |
| 2 | 布丁，木薯，即食 | Puddings, tapioca, ready-to-eat（169614）；Pudding, tapioca, ready-to-eat（2705696） |
| 2 | 无花果，生的 | Figs, raw（173021）；Fig, raw（2709235） |
| 2 | 木瓜，生的 | Papayas, raw（169926）；Papaya, raw（2709246） |
| 2 | 李子，生的 | Plums, raw（169949）；Plum, raw（2709265） |
| 2 | 杏，生的 | Apricots, raw（171697）；Apricot, raw（2709221） |
| 2 | 松饼，燕麦麸 | Muffins, oat bran（172769）；Muffin, oat bran（2707840） |
| 2 | 果冻 | Jellies（169642）；Jelly（2710300） |
| 2 | 梨，生的 | Pears, raw（169118）；Pear, raw（2709254） |
| 2 | 牛角包，奶酪 | Croissants, cheese（174989）；Croissant, cheese（2707679） |
| 2 | 百吉饼，全谷物白 | Bagels, whole grain white（174092）；Bagel, whole grain white（2707708） |
| 2 | 百吉饼，多谷物 | Bagels, multigrain（171852）；Bagel, multigrain（2707785） |
| 2 | 百吉饼，小麦 | Bagels, wheat（167533）；Bagel, wheat（2707732） |
| 2 | 百吉饼，燕麦麸 | Bagels, oat bran（172666）；Bagel, oat bran（2707772） |
| 2 | 石榴，生的 | Pomegranates, raw（169134）；Pomegranate, raw（2709267） |
| 2 | 糖果，棉花糖 | Candies, marshmallows（167995）；Candy, marshmallow（2710353） |
| 2 | 糖，红糖 | Sugars, brown（168833）；Sugar, brown（2710260） |
| 2 | 肉丸，无肉 | Meatballs, meatless（169067）；Meatball, meatless（2707472） |
| 2 | 芒果，生的 | Mangos, raw（169910）；Mango, raw（2709242） |
| 2 | 芜菁甘蓝，生的 | Rutabagas, raw（168454）；Rutabaga, raw（2709804） |
| 2 | 蛋黄酱，低脂，含橄榄油 | Mayonnaise, reduced fat, with olive oil（171443）；Mayonnaise, reduced fat,  with olive oil（2710221） |
| 2 | 金橘，生的 | Kumquats, raw（168154）；Kumquat, raw（2709167） |
| 2 | 青柠，生的 | Limes, raw（168155）；Lime, raw（2709170） |
| 2 | 香蕉，生的 | Bananas, raw（173944）；Banana, raw（2709224） |

## 四、C 类：源数据同名（非翻译问题，共 153 组）

不同来源库收录了同名条目，`food_id` 不同。属于源数据特征，无需处理。

| 组大小 | 中文名 | 英文名 | food_id |
| --- | --- | --- | --- |
| 6 | 草莓，生的 | Strawberries, raw | 167762、327699、747448、2263887、2346409、2709283 |
| 4 | 奶酪，瑞士 | Cheese, swiss | 171251、326135、746767、2705735 |
| 4 | 蓝莓，生的 | Blueberries, raw | 171711、2263889、2346411、2709275 |
| 4 | 西兰花，生的 | Broccoli, raw | 170379、321900、747447、2709643 |
| 3 | 大蒜，生的 | Garlic, raw | 169230、1104647、2709786 |
| 3 | 奶酪，干白，queso seco | Cheese, dry white, queso seco | 172222、329830、746765 |
| 3 | 奶酪，里科塔，全脂牛奶 | Cheese, ricotta, whole milk | 170851、323444、746766 |
| 3 | 抱子甘蓝，生的 | Brussels sprouts, raw | 170383、2685575、2709772 |
| 3 | 无花果，干的，未烹调的 | Figs, dried, uncooked | 174665、326905、746768 |
| 3 | 树莓，生的 | Raspberries, raw | 167755、2263888、2346410 |
| 3 | 火鸡肉，绞碎，93%瘦肉，7%脂肪，平底锅炙烤碎块 | Turkey, ground, 93% lean, 7% fat, pan-broil… | 172851、330869、746785 |
| 3 | 甜瓜，哈密瓜，生的 | Melons, cantaloupe, raw | 169092、327198、746770 |
| 3 | 甜菜叶，生的 | Beet greens, raw | 170375、2709570、2747653 |
| 3 | 糖，砂糖 | Sugars, granulated | 169655、334247、746784 |
| 3 | 红菊苣，生的 | Radicchio, raw | 168564、2709613、2747664 |
| 3 | 花椰菜，生的 | Cauliflower, raw | 169986、2685573、2709777 |
| 3 | 芹菜，生的 | Celery, raw | 169988、2346405、2709778 |
| 3 | 茄子，生的 | Eggplant, raw | 169228、2685577、2709785 |
| 3 | 酱汁，莎莎酱，即食 | Sauce, salsa, ready-to-serve | 174524、324038、746777 |
| 3 | 香肠，意式，猪肉，温和，熟的，煎的 | Sausage, Italian, pork, mild, cooked, pan-f… | 174586、325658、746780 |
| 3 | 香肠，早餐香肠，牛肉，预煮的，未制备 | Sausage, breakfast sausage, beef, pre-cooke… | 174616、324157、746779 |
| 3 | 香肠，火鸡肉，早餐肠串，温和，生的 | Sausage, turkey, breakfast links, mild, raw | 174600、325992、746783 |
| 3 | 黑莓，生的 | Blackberries, raw | 173946、2709273、2727581 |
| 2 | 卷心菜，红色，生的 | Cabbage, red, raw | 2346408、2709775 |
| 2 | 卷心菜，绿色，生的 | Cabbage, green, raw | 2346407、2709773 |
| 2 | 口香糖 | Chewing gum | 168771、2710371 |
| 2 | 味噌 | Miso | 172442、2707439 |
| 2 | 四季豆，青，罐装，常规装，沥干固体 | Beans, snap, green, canned, regular pack, d… | 169143、321611 |
| 2 | 坚果，开心果，生的 | Nuts, pistachio nuts, raw | 170184、2515379 |
| 2 | 坚果，澳洲坚果，生的 | Nuts, macadamia nuts, raw | 170178、2515378 |
| 2 | 坚果，腰果，生的 | Nuts, cashew nuts, raw | 170162、2515374 |
| 2 | 奶油，半奶油半牛奶，无脂 | Cream, half and half, fat free | 172212、2705596 |
| 2 | 奶油，浓质 | Cream, heavy | 2346386、2705597 |
| 2 | 奶酪，切达 | Cheese, cheddar | 328637、2705709 |
| 2 | 奶酪，卡芒贝尔 | Cheese, camembert | 172178、2705707 |
| 2 | 奶酪，布里 | Cheese, brie | 172177、2705708 |
| 2 | 奶酪，帕玛森，干磨碎，低脂 | Cheese, parmesan, dry grated, reduced fat | 173452、2705729 |
| 2 | 奶酪，普罗沃洛内 | Cheese, provolone | 170850、2705733 |
| 2 | 奶酪，普罗沃洛内，低脂 | Cheese, provolone, reduced fat | 172215、2705734 |
| 2 | 奶酪，林堡 | Cheese, limburger | 171243、2705719 |
| 2 | 奶酪，科尔比 | Cheese, colby | 173416、2705712 |
| 2 | 奶酪，菲达 | Cheese, feta | 173420、2705714 |
| 2 | 奶酪，蒙特雷 | Cheese, monterey | 170844、2705720 |
| 2 | 奶酪，马苏里拉，低水分，部分脱脂 | Cheese, mozzarella, low moisture, part-skim | 171244、329370 |
| 2 | 意大利芥蓝，熟的 | Broccoli raab, cooked | 170382、2709573 |
| 2 | 意大利芥蓝，生的 | Broccoli raab, raw | 170381、2709572 |
| 2 | 杏仁奶，未加糖的，原味，常温保存 | Almond milk, unsweetened, plain, shelf stab… | 1750338、1999631 |
| 2 | 果馅卷，苹果 | Strudel, apple | 175032、2708039 |
| 2 | 桃子，黄，生的 | Peaches, yellow, raw | 169928、325430 |
| 2 | 橙子，生的，脐橙（含美国农业部食品分发计划食品） | Oranges, raw, navels (Includes foods for US… | 169917、327501 |
| 2 | 油，椰子 | Oil, coconut | 171412、330458 |
| 2 | 法兰克福香肠，牛肉，未加热的 | Frankfurter, beef, unheated | 173862、323121 |
| 2 | 洋葱，生的 | Onions, raw | 170000、2709795 |
| 2 | 火腿沙拉涂抹酱 | Ham salad spread | 173866、2706222 |
| 2 | 牛奶，低脂，液态，1%乳脂，含添加维生素A和维生素D | Milk, lowfat, fluid, 1% milkfat, with added… | 322228、746772 |
| 2 | 牛奶，全脂，3.25%乳脂，含添加维生素D | Milk, whole, 3.25% milkfat, with added vita… | 322892、746782 |
| 2 | 牛奶，减脂，液态，2%乳脂，含添加维生素A和维生素D | Milk, reduced fat, fluid, 2% milkfat, with … | 321359、746778 |
| 2 | 牛奶，脱脂，液态，含添加维生素A和维生素D（无脂或脱脂） | Milk, nonfat, fluid, with added vitamin A a… | 322559、746776 |
| 2 | 牛肉，前腰，T骨牛排，带骨，可分离纯瘦肉，修整至1/8英寸… | Beef, short loin, t-bone steak, bone-in, se… | 335061、746763 |
| 2 | 牛肉，前腰，红屋牛排，可分离纯瘦肉，修整至1/8英寸脂肪，… | Beef, short loin, porterhouse steak, separa… | 335109、746762 |
| 2 | 牛肉，后腿，上圆肉烤肉，去骨，可分离纯瘦肉，修整至0英寸脂… | Beef, round, top round roast, boneless, sep… | 334963、746761 |
| 2 | 牛肉，后腿，后腿眼肉烤肉，去骨，可分离纯瘦肉，修整至0英寸… | Beef, round, eye of round roast, boneless, … | 334898、746760 |
| 2 | 牛肉，绞碎，80%瘦肉/20%脂肪，生的 | Beef, ground, 80% lean meat / 20% fat, raw | 174036、2514744 |
| 2 | 牛肉，绞碎，90%瘦肉/10%脂肪，生的 | Beef, ground, 90% lean meat / 10% fat, raw | 174030、2514743 |
| 2 | 牛肉，腰部，上腰牛排，去骨，带唇边，可分离纯瘦肉，修整至1… | Beef, loin, top loin steak, boneless, lip-o… | 334849、746759 |
| 2 | 牛肉，腰部，里脊烤肉，可分离纯瘦肉，去骨，修整至0英寸脂肪… | Beef, loin, tenderloin roast, separable lea… | 334897、746758 |
| 2 | 猪油 | Lard | 171401、2710166 |
| 2 | 甜菜，生的 | Beets, raw | 169145、2709770 |
| 2 | 生菜，科斯或罗马，生的 | Lettuce, cos or romaine, raw | 327923、746769 |
| 2 | 番茄，罗马 | Tomato, roma | 1750354、1999634 |
| 2 | 盐，餐桌用，加碘 | Salt, table, iodized | 321505、746775 |
| 2 | 米粉，熟的 | Rice noodles, cooked | 168914、2708356 |
| 2 | 糖蜜 | Molasses | 168820、2710283 |
| 2 | 纳豆 | Natto | 172443、2707440 |
| 2 | 羊肉，绞碎，生的 | Lamb, ground, raw | 174370、2727570 |
| 2 | 羽衣甘蓝，冷冻，熟的，煮的，沥干的，无盐 | Kale, frozen, cooked, boiled, drained, with… | 169240、326196 |
| 2 | 胡萝卜，冷冻，未制备（含美国农业部食品分发计划食品） | Carrots, frozen, unprepared (Includes foods… | 169983、326458 |
| 2 | 胡萝卜，生的 | Carrots, raw | 170393、2709660 |
| 2 | 芦笋，生的 | Asparagus, raw | 168389、2709767 |
| 2 | 苤蓝，生的 | Kohlrabi, raw | 168424、2709788 |
| 2 | 苹果酱，未加糖的，含添加维生素C | Applesauce, unsweetened, with added vitamin… | 2263892、2346414 |
| 2 | 苹果，嘎啦，带皮，生的 | Apples, gala, with skin, raw | 1105781、1750341 |
| 2 | 苹果，富士，带皮，生的 | Apples, fuji, with skin, raw | 1105897、1750340 |
| 2 | 苹果，澳洲青苹，带皮，生的 | Apples, granny smith, with skin, raw | 1105664、1750342 |
| 2 | 苹果，红美味，带皮，生的 | Apples, red delicious, with skin, raw | 1105430、1750339 |
| 2 | 苹果，蜜脆，带皮，生的 | Apples, honeycrisp, with skin, raw | 1105547、1750343 |
| 2 | 茴香，球茎，生的 | Fennel, bulb, raw | 169385、2747655 |
| 2 | 菠菜舒芙蕾 | Spinach souffle | 170494、2709629 |
| 2 | 菠菜，嫩叶 | Spinach, baby | 1750352、1999632 |
| 2 | 菠菜，成熟 | Spinach, mature | 1750353、1999633 |
| 2 | 菠菜，生的 | Spinach, raw | 168462、2709614 |
| 2 | 菠萝，生的 | Pineapple, raw | 2346398、2709260 |
| 2 | 葡萄，红色，无籽，生的 | Grapes, red, seedless, raw | 2263890、2346412 |
| 2 | 葡萄，绿色，无籽，生的 | Grapes, green, seedless, raw | 2263891、2346413 |
| 2 | 蒲公英叶，生的 | Dandelion greens, raw | 169226、2709588 |
| 2 | 蔓越莓，生的 | Cranberries, raw | 171722、2709279 |
| 2 | 薄煎饼，原味，低脂 | Pancakes, plain, reduced fat | 174086、2708305 |
| 2 | 蘑菇，平菇 | Mushroom, oyster | 1750345、1999627 |
| 2 | 蘑菇，猴头菇 | Mushroom, lion's mane | 1750344、1999626 |
| 2 | 蘑菇，白蘑菇 | Mushrooms, white button | 1750347、1999629 |
| 2 | 蘑菇，香菇 | Mushrooms, shiitake | 1750346、1999628 |
| 2 | 蜂蜜 | Honey | 169640、2710281 |
| 2 | 血肠 | Blood sausage | 171618、2706173 |
| 2 | 西兰花，中式，熟的 | Broccoli, chinese, cooked | 169392、2709658 |
| 2 | 西兰花，中式，生的 | Broccoli, chinese, raw | 169404、2709657 |
| 2 | 西柚汁，白色，罐装或瓶装的，未加糖的 | Grapefruit juice, white, canned or bottled,… | 174678、325287 |
| 2 | 西瓜，生的 | Watermelon, raw | 167765、2709270 |
| 2 | 豆浆，未加糖的，原味，常温保存 | Soy milk, unsweetened, plain, shelf stable | 1750337、1999630 |
| 2 | 豆类，干，Carioca（0%水分） | Beans, Dry, Carioca (0% moisture) | 335433、747436 |
| 2 | 豆类，干，Flor de Mayo（0%水分） | Beans, Dry, Flor de Mayo (0% moisture) | 335428、747432 |
| 2 | 豆类，干，中红豆（0%水分） | Beans, Dry, Medium Red (0% moisture) | 335777、747430 |
| 2 | 豆类，干，大北方豆（0%水分） | Beans, Dry, Great Northern (0% moisture) | 336067、747446 |
| 2 | 豆类，干，小白豆（0%水分） | Beans, Dry, Small White (0% moisture) | 335927、747442 |
| 2 | 豆类，干，小红豆（0%水分） | Beans, Dry, Small Red (0% moisture) | 335774、747443 |
| 2 | 豆类，干，斑豆（0%水分） | Beans, Dry, Pinto (0% moisture) | 335695、747445 |
| 2 | 豆类，干，棕褐（0%水分） | Beans, Dry, Tan (0% moisture) | 335442、747434 |
| 2 | 豆类，干，浅棕褐（0%水分） | Beans, Dry, Light Tan (0% moisture) | 335785、747435 |
| 2 | 豆类，干，浅红腰豆（0%水分） | Beans, Dry, Light Red Kidney (0% moisture) | 335422、747438 |
| 2 | 豆类，干，海军豆（0%水分） | Beans, Dry, Navy (0% moisture) | 335419、747441 |
| 2 | 豆类，干，深红腰豆（0%水分） | Beans, Dry, Dark Red Kidney (0% moisture) | 335245、747440 |
| 2 | 豆类，干，粉红（0%水分） | Beans, Dry, Pink (0% moisture) | 335306、747439 |
| 2 | 豆类，干，红（0%水分） | Beans, Dry, Red (0% moisture) | 335930、747431 |
| 2 | 豆类，干，蔓越莓（0%水分） | Beans, Dry, Cranberry (0% moisture) | 335782、747437 |
| 2 | 豆类，干，褐色（0%水分） | Beans, Dry, Brown (0% moisture) | 335425、747433 |
| 2 | 豆类，干，黑（0%水分） | Beans, Dry, Black (0% moisture) | 335912、747444 |
| 2 | 酵母提取物涂抹酱 | Yeast extract spread | 167717、2710006 |
| 2 | 酸奶油，无脂 | Sour cream, fat free | 173444、2705616 |
| 2 | 酸奶油，清淡 | Sour cream, light | 173443、2705615 |
| 2 | 酸奶，原味，全脂牛奶 | Yogurt, plain, whole milk | 171284、2259793 |
| 2 | 面包，土豆 | Bread, potato | 167943、2707642 |
| 2 | 面包，奶酪 | Bread, cheese | 167944、2707618 |
| 2 | 面包，法式或维也纳，全麦 | Bread, french or vienna, whole wheat | 174091、2707728 |
| 2 | 面包，燕麦麸 | Bread, oat bran | 172676、2707770 |
| 2 | 面包，肉桂 | Bread, cinnamon | 171849、2707620 |
| 2 | 面包，黑麦 | Bread, rye | 172684、2707755 |
| 2 | 面包，黑麦粗面包 | Bread, pumpernickel | 174918、2707760 |
| 2 | 餐厅，中式，炒饭，不含肉 | Restaurant, Chinese, fried rice, without me… | 167668、334536 |
| 2 | 餐厅，中式，糖醋猪肉 | Restaurant, Chinese, sweet and sour pork | 334462、746774 |
| 2 | 餐厅，拉丁，玉米粽，猪肉 | Restaurant, Latino, tamale, pork | 168067、334628 |
| 2 | 饼干，多谷物 | Crackers, multigrain | 171838、2708170 |
| 2 | 饼干，奶酪，低脂 | Crackers, cheese, reduced fat | 167941、2708153 |
| 2 | 饼干，奶酪，全谷物 | Crackers, cheese, whole grain | 174084、2708155 |
| 2 | 饼干，小麦，低脂 | Crackers, wheat, reduced fat | 167934、2708187 |
| 2 | 饼干，巧克力，含糖霜或涂层 | Cookie, chocolate, with icing or coating | 174080、2707918 |
| 2 | 饼干，香草配焦糖、椰子和巧克力涂层 | Cookie, vanilla with caramel, coconut, and … | 171835、2707983 |
| 2 | 饼干，黄油或糖，含巧克力糖霜或馅料 | Cookie, butter or sugar, with chocolate ici… | 174079、2707978 |
| 2 | 香肠，猪肉，乔利佐，肠串或肉馅，熟的，煎的 | Sausage, pork, chorizo, link or ground, coo… | 332864、746781 |
| 2 | 香蕉，成熟和稍成熟，生的 | Bananas, ripe and slightly ripe, raw | 790991、1105314 |
| 2 | 香蕉，过熟，生的 | Bananas, overripe, raw | 790774、1105073 |
| 2 | 鱼，黑线鳕，生的 | Fish, haddock, raw | 171964、333374 |
| 2 | 鸡肉，无肉，裹面包屑，炸的 | Chicken, meatless, breaded, fried | 167719、2707469 |
| 2 | 鹰嘴豆泥，商业的 | Hummus, commercial | 174289、321358 |
| 2 | 黄瓜，带皮，生的 | Cucumber, with peel, raw | 168409、2346406 |

## 五、Q3 待精修条目（共 26 条）

Q3 = 生僻或区域性食物名，译文保留英文原词。精修后直接替换 `food_name_zh` 并将质量级改为 Q1/Q2。

| food_id | 中文名 | 英文原名 | 备注 |
| --- | --- | --- | --- |
| 167782 | Abiyuch，生的 | Abiyuch, raw | Abiyuch |
| 167783 | Rowal，生的 | Rowal, raw | Rowal |
| 167788 | Nance，罐装，糖浆，沥干的 | Nance, canned, syrup, drained | Nance |
| 167789 | Nance，冷冻，未加糖的 | Nance, frozen, unsweetened | Nance |
| 168106 | Papad | Papad | Papad |
| 168418 | Pepeao，干的 | Pepeao, dried | Pepeao |
| 170078 | Eppaw，生的 | Eppaw, raw | Eppaw |
| 170431 | 波伊 | Poi | poi |
| 170849 | 奶酪，port de salut | Cheese, port de salut | port de salut |
| 170852 | 奶酪，提尔西特 | Cheese, tilsit | tilsit |
| 171240 | 奶酪，gjetost | Cheese, gjetost | gjetost |
| 171246 | 奶酪，neufchatel | Cheese, neufchatel | neufchatel |
| 172176 | 奶酪，brick | Cheese, brick | brick |
| 173563 | 油，cupu assu | Oil, cupu assu | cupu assu |
| 173570 | 油，ucuhuba 脂 | Oil, ucuhuba butter | ucuhuba butter |
| 334720 | 餐厅，拉丁，pupusas con frijoles（豆馅 pupusas） | Restaurant, Latino, pupusas con frijoles (pupusas, bean) | pupusas con frijoles |
| 335428 | 豆类，干，Flor de Mayo（0%水分） | Beans, Dry, Flor de Mayo (0% moisture) | Flor de Mayo |
| 335433 | 豆类，干，Carioca（0%水分） | Beans, Dry, Carioca (0% moisture) | Carioca |
| 747432 | 豆类，干，Flor de Mayo（0%水分） | Beans, Dry, Flor de Mayo (0% moisture) | Flor de Mayo |
| 747436 | 豆类，干，Carioca（0%水分） | Beans, Dry, Carioca (0% moisture) | Carioca |
| 2705512 | 利夸多或巴蒂多 | Licuado or Batido | Licuado or Batido |
| 2705700 | 巴菲或布尔菲，印度甜点 | Barfi or Burfi, Indian dessert | Barfi or Burfi |
| 2708506 | 弗里托玉米片派 | Frito pie | Frito |
| 2708717 | 炸鳕鱼饼，波多黎各风味 | Bacalaitos fritos | Bacalaitos fritos |
| 2708718 | 阿亚卡斯玉米粽，波多黎各风味 | Hayacas, Puerto Rican style | Hayacas |
| 2710698 | 格鲁格（热啤酒饮） | Glug | glug |

> AI生成
