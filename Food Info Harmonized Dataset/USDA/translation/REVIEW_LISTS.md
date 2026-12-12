# USDA 中文食物名 —— 人工复核清单

> 处理方案：**A**（保留现有译文不改，另出清单供人工复核）。
> 数据源：`foods_zh.csv`，共 13,658 条；`food_id` 全局唯一，数据无冲突。
>
> **更新（2026-12-13）**：同名多译已全部统一（A 类以外的同名不同译归零，见 `check_same_en.py`）；本清单由脚本生成，修复记录见 `DELIVERY_REPORT.md` 第六、八、九节。

## 一、总览

| 类别 | 组数 | 条目数 | 是否翻译问题 |
| --- | --- | --- | --- |
| A 术语碰撞（英文语义不同，中文相同） | 17 | 34 | **是，需人工判断** |
| B 单复数差异（Nectarine / Nectarines） | 29 | 60 | 否 |
| C 源数据同名（不同来源库同名条目） | 214 | 474 | 否 |
| 合计 | 260 | 568 | — |
| 另有 Q3 待精修条目 | — | 0 | 建议定向精修 |

## 二、A 类：术语碰撞（共 17 组，其中建议区分 0 组）

同一中文名对应英文不同。经逐组比对，多数只是同义表述差异（中文相同即正确），**建议区分的有 0 组**（下表排在前面）。如需区分，仅需改 `food_name_zh`，不影响 `food_id` 与数值。

| 建议 | 组大小 | 中文名 | 对应英文名（food_id） | 理由 |
| --- | --- | --- | --- | --- |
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

## 四、C 类：源数据同名（非翻译问题，共 214 组）

不同来源库收录了同名条目，`food_id` 不同。属于源数据特征，无需处理。

| 组大小 | 中文名 | 英文名 | food_id |
| --- | --- | --- | --- |
| 6 | 草莓，生的 | Strawberries, raw | 167762、327699、747448、2263887、2346409、2709283 |
| 4 | 奶酪，瑞士 | Cheese, swiss | 171251、326135、746767、2705735 |
| 4 | 树莓，生的 | Raspberries, raw | 167755、2263888、2346410、2709281 |
| 4 | 蓝莓，生的 | Blueberries, raw | 171711、2263889、2346411、2709275 |
| 4 | 西兰花，生的 | Broccoli, raw | 170379、321900、747447、2709643 |
| 3 | 卷心菜，红色，生的 | Cabbage, red, raw | 169977、2346408、2709775 |
| 3 | 大蒜，生的 | Garlic, raw | 169230、1104647、2709786 |
| 3 | 奶酪，干白，queso seco | Cheese, dry white, queso seco | 172222、329830、746765 |
| 3 | 奶酪，里科塔，全脂牛奶 | Cheese, ricotta, whole milk | 170851、323444、746766 |
| 3 | 抱子甘蓝，生的 | Brussels sprouts, raw | 170383、2685575、2709772 |
| 3 | 无花果，干的，未烹调的 | Figs, dried, uncooked | 174665、326905、746768 |
| 3 | 火鸡肉，绞碎，93%瘦肉，7%脂肪，平底锅炙烤碎块 | Turkey, ground, 93% lean, 7% fat, pan-broil… | 172851、330869、746785 |
| 3 | 牛奶，低脂，液态，1%乳脂，添加维生素A和维生素D | Milk, lowfat, fluid, 1% milkfat, with added… | 170872、322228、746772 |
| 3 | 牛奶，全脂，3.25%乳脂，添加维生素D | Milk, whole, 3.25% milkfat, with added vita… | 171265、322892、746782 |
| 3 | 牛奶，减脂，液态，2%乳脂，添加维生素A和维生素D | Milk, reduced fat, fluid, 2% milkfat, with … | 171267、321359、746778 |
| 3 | 牛奶，脱脂，液态，添加维生素A和维生素D（无脂或脱脂） | Milk, nonfat, fluid, with added vitamin A a… | 171269、322559、746776 |
| 3 | 牛肉，短腰，T骨牛排，带骨，可分离纯瘦肉，修整至1/8英寸… | Beef, short loin, t-bone steak, bone-in, se… | 168620、335061、746763 |
| 3 | 牛肉，短腰，红屋牛排，可分离纯瘦肉，修整至1/8英寸脂肪，… | Beef, short loin, porterhouse steak, separa… | 168640、335109、746762 |
| 3 | 牛肉，腰部，上里脊牛排，去骨，带脂边，可分离纯瘦肉，修整至… | Beef, loin, top loin steak, boneless, lip-o… | 174010、334849、746759 |
| 3 | 牛肉，腰部，里脊肉烤肉，可分离纯瘦肉，去骨，修整至0英寸脂… | Beef, loin, tenderloin roast, separable lea… | 174006、334897、746758 |
| 3 | 牛肉，腿部，上圆肉烤肉，去骨，可分离纯瘦肉，修整至0英寸脂… | Beef, round, top round roast, boneless, sep… | 173997、334963、746761 |
| 3 | 牛肉，腿部，圆眼肉烤肉，去骨，可分离纯瘦肉，修整至0英寸脂… | Beef, round, eye of round roast, boneless, … | 171761、334898、746760 |
| 3 | 甜瓜，哈密瓜，生的 | Melons, cantaloupe, raw | 169092、327198、746770 |
| 3 | 甜菜叶，生的 | Beet greens, raw | 170375、2709570、2747653 |
| 3 | 甜菜，生的 | Beets, raw | 169145、2685576、2709770 |
| 3 | 生菜，科斯或罗马，生的 | Lettuce, cos or romaine, raw | 169247、327923、746769 |
| 3 | 糖，砂糖 | Sugars, granulated | 169655、334247、746784 |
| 3 | 红菊苣，生的 | Radicchio, raw | 168564、2709613、2747664 |
| 3 | 羽衣甘蓝，生的 | Kale, raw | 168421、323505、2709599 |
| 3 | 芥蓝，生的 | Collards, raw | 170406、2685574、2709576 |
| 3 | 花椰菜，生的 | Cauliflower, raw | 169986、2685573、2709777 |
| 3 | 芹菜，生的 | Celery, raw | 169988、2346405、2709778 |
| 3 | 茄子，生的 | Eggplant, raw | 169228、2685577、2709785 |
| 3 | 酱汁，莎莎酱，即食 | Sauce, salsa, ready-to-serve | 174524、324038、746777 |
| 3 | 餐厅，中式，糖醋猪肉 | Restaurant, Chinese, sweet and sour pork | 168082、334462、746774 |
| 3 | 香肠，意式，猪肉，微辣，熟的，煎的 | Sausage, Italian, pork, mild, cooked, pan-f… | 174586、325658、746780 |
| 3 | 香肠，早餐香肠，牛肉，预煮的，未制备 | Sausage, breakfast sausage, beef, pre-cooke… | 174616、324157、746779 |
| 3 | 香肠，火鸡肉，早餐肠串，微辣，生的 | Sausage, turkey, breakfast links, mild, raw | 174600、325992、746783 |
| 3 | 黑莓，生的 | Blackberries, raw | 173946、2709273、2727581 |
| 2 | 冰淇淋饼干三明治 | Ice cream cookie sandwich | 172227、2705644 |
| 2 | 冰淇淋，软质冰淇淋，巧克力 | Ice cream, soft serve, chocolate | 173465、2705635 |
| 2 | 南瓜，冬，奶油南瓜，生的 | Squash, winter, butternut, raw | 169295、2685570 |
| 2 | 南瓜，冬，橡子，生的 | Squash, winter, acorn, raw | 168472、2685571 |
| 2 | 卷心菜，绿色，生的 | Cabbage, green, raw | 2346407、2709773 |
| 2 | 口香糖 | Chewing gum | 168771、2710371 |
| 2 | 味噌 | Miso | 172442、2707439 |
| 2 | 四季豆，青，生的 | Beans, snap, green, raw | 169961、2346400 |
| 2 | 四季豆，青，罐装，常规装，沥干固体 | Beans, snap, green, canned, regular pack, d… | 169143、321611 |
| 2 | 坚果，开心果，生的 | Nuts, pistachio nuts, raw | 170184、2515379 |
| 2 | 坚果，杏仁，干烤，加盐 | Nuts, almonds, dry roasted, with salt added | 168596、323294 |
| 2 | 坚果，澳洲坚果，生的 | Nuts, macadamia nuts, raw | 170178、2515378 |
| 2 | 坚果，腰果，生的 | Nuts, cashew nuts, raw | 170162、2515374 |
| 2 | 奶油泡芙，闪电泡芙，蛋奶冻或奶油馅，加糖霜 | Cream puff, eclair, custard or cream filled… | 167534、2708031 |
| 2 | 奶油，半奶油半牛奶，无脂 | Cream, half and half, fat free | 172212、2705596 |
| 2 | 奶油，浓质 | Cream, heavy | 2346386、2705597 |
| 2 | 奶酪涂抹酱，美式或切达奶酪基，低脂 | Cheese spread, American or Cheddar cheese b… | 170896、2705768 |
| 2 | 奶酪，丰蒂娜 | Cheese, fontina | 170843、2705715 |
| 2 | 奶酪，切达 | Cheese, cheddar | 328637、2705709 |
| 2 | 奶酪，切达，脱脂或无脂 | Cheese, cheddar, nonfat or fat free | 171295、2705711 |
| 2 | 奶酪，卡芒贝尔 | Cheese, camembert | 172178、2705707 |
| 2 | 奶酪，墨西哥混合 | Cheese, Mexican blend | 171288、2705741 |
| 2 | 奶酪，布里 | Cheese, brie | 172177、2705708 |
| 2 | 奶酪，帕玛森，干磨碎，低脂 | Cheese, parmesan, dry grated, reduced fat | 173452、2705729 |
| 2 | 奶酪，帕玛森，硬质 | Cheese, parmesan, hard | 170848、2705730 |
| 2 | 奶酪，帕玛森，磨碎 | Cheese, parmesan, grated | 171247、325036 |
| 2 | 奶酪，普罗沃洛内 | Cheese, provolone | 170850、2705733 |
| 2 | 奶酪，普罗沃洛内，低脂 | Cheese, provolone, reduced fat | 172215、2705734 |
| 2 | 奶酪，林堡 | Cheese, limburger | 171243、2705719 |
| 2 | 奶酪，格吕耶尔 | Cheese, gruyere | 171242、2705718 |
| 2 | 奶酪，瑞士，脱脂或无脂 | Cheese, Swiss, nonfat or fat free | 170897、2705738 |
| 2 | 奶酪，砖形奶酪（Brick） | Cheese, brick | 172176、2705706 |
| 2 | 奶酪，科尔比 | Cheese, colby | 173416、2705712 |
| 2 | 奶酪，美式，脱脂或无脂 | Cheese, American, nonfat or fat free | 170863、2705766 |
| 2 | 奶酪，茅屋奶酪，低脂，2%乳脂 | Cheese, cottage, lowfat, 2% milkfat | 172182、328841 |
| 2 | 奶酪，茅屋奶酪，含蔬菜 | Cheese, cottage, with vegetables | 169078、2705752 |
| 2 | 奶酪，茅屋奶酪，奶油状，大或小凝块 | Cheese, cottage, creamed, large or small cu… | 172179、2705748 |
| 2 | 奶酪，菲达 | Cheese, feta | 173420、2705714 |
| 2 | 奶酪，蒙斯特 | Cheese, muenster | 171245、2705726 |
| 2 | 奶酪，蒙特雷 | Cheese, monterey | 170844、2705720 |
| 2 | 奶酪，马苏里拉，低水分，部分脱脂 | Cheese, mozzarella, low moisture, part-skim | 171244、329370 |
| 2 | 意大利芥蓝，熟的 | Broccoli raab, cooked | 170382、2709573 |
| 2 | 意大利芥蓝，生的 | Broccoli raab, raw | 170381、2709572 |
| 2 | 意式小饺，肉馅，含番茄酱或肉酱，罐装 | Ravioli, meat-filled, with tomato sauce or … | 173329、2708765 |
| 2 | 杏仁奶，未加糖的，原味，常温保存 | Almond milk, unsweetened, plain, shelf stab… | 1750338、1999631 |
| 2 | 果馅卷，苹果 | Strudel, apple | 175032、2708039 |
| 2 | 桃子，黄，生的 | Peaches, yellow, raw | 169928、325430 |
| 2 | 橙子，生的，脐橙（含美国农业部食品分发计划食品） | Oranges, raw, navels (Includes foods for US… | 169917、327501 |
| 2 | 欧防风，生的 | Parsnips, raw | 170417、2747659 |
| 2 | 油，椰子 | Oil, coconut | 171412、330458 |
| 2 | 油，菜籽 | Oil, canola | 172336、748278 |
| 2 | 法兰克福香肠，牛肉，未加热的 | Frankfurter, beef, unheated | 173862、323121 |
| 2 | 洋葱圈，裹面包屑，半炸，冷冻，制备的，烤箱加热 | Onion rings, breaded, par fried, frozen, pr… | 170415、324317 |
| 2 | 洋葱，生的 | Onions, raw | 170000、2709795 |
| 2 | 派，桃子 | Pie, peach | 175020、2708002 |
| 2 | 火腿沙拉涂抹酱 | Ham salad spread | 173866、2706222 |
| 2 | 火腿，切片，预包装，熟食肉（96%无脂，添加水） | Ham, sliced, pre-packaged, deli meat (96%fa… | 173863、332397 |
| 2 | 焦糖牛奶酱 | Dulce de Leche | 173461、2705699 |
| 2 | 牛肉，绞碎，80%瘦肉/20%脂肪，生的 | Beef, ground, 80% lean meat / 20% fat, raw | 174036、2514744 |
| 2 | 牛肉，绞碎，90%瘦肉/10%脂肪，生的 | Beef, ground, 90% lean meat / 10% fat, raw | 174030、2514743 |
| 2 | 猕猴桃，绿色，生的 | Kiwifruit, green, raw | 168153、327046 |
| 2 | 猪油 | Lard | 171401、2710166 |
| 2 | 甜椒，红，生的 | Peppers, sweet, red, raw | 170108、2709801 |
| 2 | 甜椒，绿色，生的 | Peppers, sweet, green, raw | 170427、2709800 |
| 2 | 甜瓜，蜜露瓜，生的 | Melons, honeydew, raw | 169911、2710816 |
| 2 | 番茄，碎，罐装 | Tomatoes, crushed, canned | 170501、2685581 |
| 2 | 番茄，罗马 | Tomato, roma | 1750354、1999634 |
| 2 | 盐，餐桌用，加碘 | Salt, table, iodized | 321505、746775 |
| 2 | 种子，葵花籽仁，干烤，加盐 | Seeds, sunflower seed kernels, dry roasted,… | 169418、325524 |
| 2 | 米粉，熟的 | Rice noodles, cooked | 168914、2708356 |
| 2 | 糖蜜 | Molasses | 168820、2710283 |
| 2 | 纳豆 | Natto | 172443、2707440 |
| 2 | 细香葱，生的 | Chives, raw | 169994、2709781 |
| 2 | 羊肉，绞碎，生的 | Lamb, ground, raw | 174370、2727570 |
| 2 | 羽衣甘蓝，冷冻，熟的，煮的，沥干的，无盐 | Kale, frozen, cooked, boiled, drained, with… | 169240、326196 |
| 2 | 胡萝卜，冷冻，未制备（含美国农业部食品分发计划食品） | Carrots, frozen, unprepared (Includes foods… | 169983、326458 |
| 2 | 胡萝卜，生的 | Carrots, raw | 170393、2709660 |
| 2 | 胡萝卜，迷你，生的 | Carrots, baby, raw | 168568、2258587 |
| 2 | 腌菜，黄瓜，莳萝或犹太莳萝 | Pickles, cucumber, dill or kosher dill | 168558、324653 |
| 2 | 芥末，制备的，黄 | Mustard, prepared, yellow | 172234、326698 |
| 2 | 芥菜叶，生的 | Mustard greens, raw | 169256、2709606 |
| 2 | 芦笋，生的 | Asparagus, raw | 168389、2709767 |
| 2 | 苤蓝，生的 | Kohlrabi, raw | 168424、2709788 |
| 2 | 苹果酱，未加糖的，含添加维生素C | Applesauce, unsweetened, with added vitamin… | 2263892、2346414 |
| 2 | 苹果，嘎啦，带皮，生的 | Apples, gala, with skin, raw | 1105781、1750341 |
| 2 | 苹果，富士，带皮，生的 | Apples, fuji, with skin, raw | 1105897、1750340 |
| 2 | 苹果，澳洲青苹，带皮，生的 | Apples, granny smith, with skin, raw | 1105664、1750342 |
| 2 | 苹果，红美味，带皮，生的 | Apples, red delicious, with skin, raw | 1105430、1750339 |
| 2 | 苹果，蜜脆，带皮，生的 | Apples, honeycrisp, with skin, raw | 1105547、1750343 |
| 2 | 茄子，腌渍的 | Eggplant, pickled | 169892、2710081 |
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
| 2 | 蛋奶酒 | Eggnog | 171258、2705502 |
| 2 | 蛋，全蛋，干的 | Egg, whole, dried | 172188、329490 |
| 2 | 蛋，蛋清，干的 | Egg, white, dried | 172204、323793 |
| 2 | 蛋，蛋清，生的，冷冻，巴氏杀菌 | Egg, white, raw, frozen, pasteurized | 172203、323697 |
| 2 | 蛋，蛋黄，干的 | Egg, yolk, dried | 173428、329716 |
| 2 | 蛋，蛋黄，生的，冷冻，巴氏杀菌 | Egg, yolk, raw, frozen, pasteurized | 173421、329596 |
| 2 | 蜂蜜 | Honey | 169640、2710281 |
| 2 | 血肠 | Blood sausage | 171618、2706173 |
| 2 | 西兰花，中式，熟的 | Broccoli, chinese, cooked | 169392、2709658 |
| 2 | 西兰花，中式，生的 | Broccoli, chinese, raw | 169404、2709657 |
| 2 | 西柚汁，白色，罐装或瓶装的，未加糖的 | Grapefruit juice, white, canned or bottled,… | 174678、325287 |
| 2 | 西洋菜，生的 | Watercress, raw | 170068、2709639 |
| 2 | 西瓜，生的 | Watermelon, raw | 167765、2709270 |
| 2 | 豆浆，未加糖的，原味，常温保存 | Soy milk, unsweetened, plain, shelf stable | 1750337、1999630 |
| 2 | 豆类，干，中红豆（0%水分） | Beans, Dry, Medium Red (0% moisture) | 335777、747430 |
| 2 | 豆类，干，卡里奥卡豆（0%水分） | Beans, Dry, Carioca (0% moisture) | 335433、747436 |
| 2 | 豆类，干，大北方豆（0%水分） | Beans, Dry, Great Northern (0% moisture) | 336067、747446 |
| 2 | 豆类，干，小白豆（0%水分） | Beans, Dry, Small White (0% moisture) | 335927、747442 |
| 2 | 豆类，干，小红豆（0%水分） | Beans, Dry, Small Red (0% moisture) | 335774、747443 |
| 2 | 豆类，干，弗洛尔·德·五月豆（0%水分） | Beans, Dry, Flor de Mayo (0% moisture) | 335428、747432 |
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
| 2 | 酱汁，意面，意大利面/番茄罗勒酱，即食 | Sauce, pasta, spaghetti/marinara, ready-to-… | 171192、332282 |
| 2 | 酵母提取物涂抹酱 | Yeast extract spread | 167717、2710006 |
| 2 | 酸奶油，无脂 | Sour cream, fat free | 173444、2705616 |
| 2 | 酸奶油，清淡 | Sour cream, light | 173443、2705615 |
| 2 | 酸奶，原味，全脂牛奶 | Yogurt, plain, whole milk | 171284、2259793 |
| 2 | 酸奶，希腊，原味，全脂牛奶 | Yogurt, Greek, plain, whole milk | 171304、2259794 |
| 2 | 酸奶，希腊，草莓，无脂 | Yogurt, Greek, strawberry, nonfat | 170901、330415 |
| 2 | 面包，全麦，商业制备 | Bread, whole-wheat, commercially prepared | 172688、335240 |
| 2 | 面包，土豆 | Bread, potato | 167943、2707642 |
| 2 | 面包，奶酪 | Bread, cheese | 167944、2707618 |
| 2 | 面包，法式或维也纳，全麦 | Bread, french or vienna, whole wheat | 174091、2707728 |
| 2 | 面包，燕麦 | Bread, oatmeal | 172678、2707768 |
| 2 | 面包，燕麦麸 | Bread, oat bran | 172676、2707770 |
| 2 | 面包，燕麦麸，烘烤的 | Bread, oat bran, toasted | 172677、2707771 |
| 2 | 面包，燕麦，烘烤的 | Bread, oatmeal, toasted | 172679、2707769 |
| 2 | 面包，肉桂 | Bread, cinnamon | 171849、2707620 |
| 2 | 面包，黑麦 | Bread, rye | 172684、2707755 |
| 2 | 面包，黑麦粗面包 | Bread, pumpernickel | 174918、2707760 |
| 2 | 面包，黑麦，烘烤的 | Bread, rye, toasted | 172685、2707756 |
| 2 | 餐厅，中式，炒饭，不含肉 | Restaurant, Chinese, fried rice, without me… | 167668、334536 |
| 2 | 餐厅，拉丁，玉米粽，猪肉 | Restaurant, Latino, tamale, pork | 168067、334628 |
| 2 | 餐厅，拉丁，豆馅玉米饼（pupusas con frijo… | Restaurant, Latino, pupusas con frijoles (p… | 167661、334720 |
| 2 | 饼干，含花生酱馅，巧克力涂层 | Cookie, with peanut butter filling, chocola… | 171836、2707956 |
| 2 | 饼干，多谷物 | Crackers, multigrain | 171838、2708170 |
| 2 | 饼干，奶酪，低脂 | Crackers, cheese, reduced fat | 167941、2708153 |
| 2 | 饼干，奶酪，全谷物 | Crackers, cheese, whole grain | 174084、2708155 |
| 2 | 饼干，小麦，低脂 | Crackers, wheat, reduced fat | 167934、2708187 |
| 2 | 饼干，巧克力，含糖霜或涂层 | Cookie, chocolate, with icing or coating | 174080、2707918 |
| 2 | 饼干，牛奶 | Crackers, milk | 174980、2708159 |
| 2 | 饼干，香草配焦糖、椰子和巧克力涂层 | Cookie, vanilla with caramel, coconut, and … | 171835、2707983 |
| 2 | 饼干，黄油或糖，含巧克力糖霜或馅料 | Cookie, butter or sugar, with chocolate ici… | 174079、2707978 |
| 2 | 香肠，猪肉，乔利佐，肠串或肉馅，熟的，煎的 | Sausage, pork, chorizo, link or ground, coo… | 332864、746781 |
| 2 | 香蕉，成熟和稍成熟，生的 | Bananas, ripe and slightly ripe, raw | 790991、1105314 |
| 2 | 香蕉，过熟，生的 | Bananas, overripe, raw | 790774、1105073 |
| 2 | 鱼，黑线鳕，生的 | Fish, haddock, raw | 171964、333374 |
| 2 | 鸡肉，无肉，裹面包屑，炸的 | Chicken, meatless, breaded, fried | 167719、2707469 |
| 2 | 鸡肉，肉鸡或炸用仔鸡，胸肉，去皮，去骨，仅肉，熟的，焖的 | Chicken, broiler or fryers, breast, skinles… | 171140、331960 |
| 2 | 鹰嘴豆泥，商业的 | Hummus, commercial | 174289、321358 |
| 2 | 黄瓜，带皮，生的 | Cucumber, with peel, raw | 168409、2346406 |

## 五、Q3 待精修条目（共 0 条）

Q3 = 生僻或区域性食物名，译文保留英文原词。精修后直接替换 `food_name_zh` 并将质量级改为 Q1/Q2。

| food_id | 中文名 | 英文原名 | 备注 |
| --- | --- | --- | --- |
