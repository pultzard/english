# app.py
import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="中华传统文化 | Chinese Traditional Culture",
    page_icon="🏮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 自定义CSS样式，提升视觉效果
st.markdown(
    """
    <style>
    .main-header {
        text-align: center;
        padding: 1rem 0 0.5rem 0;
        background: linear-gradient(120deg, #b22222, #ff8c00);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        font-size: 3rem;
        font-weight: bold;
    }
    .sub-header {
        text-align: center;
        color: #555;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .chinese-title {
        font-size: 1.8rem;
        font-weight: bold;
        color: #b22222;
        margin-top: 1rem;
    }
    .english-title {
        font-size: 1.4rem;
        font-weight: normal;
        color: #2c3e50;
        margin-bottom: 0.5rem;
        font-style: italic;
    }
    .card-content {
        background-color: #fef9e6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0 1rem 0;
        border-left: 5px solid #ff8c00;
    }
    .fact-box {
        background-color: #e8f0fe;
        padding: 0.8rem;
        border-radius: 8px;
        margin-top: 0.5rem;
        font-size: 0.9rem;
    }
    footer {
        text-align: center;
        margin-top: 3rem;
        color: #777;
        font-size: 0.8rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 侧边栏介绍
with st.sidebar:
    st.image(
        "https://cdn-icons-png.flaticon.com/512/1999/1999625.png",
        width=80,
        caption="文化之魂",
    )
    st.markdown("## 关于此网页")
    st.markdown(
        """
        本网页以中英双语展示中华传统文化的四个重要方面：
        - 🏯 **传统建筑**
        - 🎉 **传统节日**
        - 🍜 **传统美食**
        - 🏮 **传统活动**

        每个部分都包含丰富的历史、习俗和文化内涵。
        """
    )
    st.markdown("---")
    st.markdown("### 🌟 文化名言")
    st.info(
        "“文化是民族的血脉，是人民的精神家园。”\n\n\"Culture is the lifeblood of a nation and the spiritual home of its people.\"")
    st.markdown("---")
    st.markdown("📅 传承千年，历久弥新")

# 主页面头部
st.markdown('<div class="main-header">🏮 中华传统文化 🏮</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-header">Chinese Traditional Culture — 博大精深，源远流长</div>',
    unsafe_allow_html=True,
)
st.markdown(
    """
    中华传统文化历经五千余年沉淀，融合了哲学、艺术、伦理与民俗，至今仍在现代社会中焕发光彩。
    下面从建筑、节日、美食、活动四个维度，带您领略其独特魅力。
    """,
    unsafe_allow_html=False,
)
st.divider()

# 创建四个标签页
tab_building, tab_festival, tab_food, tab_activity = st.tabs(
    ["🏯 传统建筑 | Traditional Architecture", "🎉 传统节日 | Traditional Festivals", "🍜 传统美食 | Traditional Cuisine",
     "⚽ 传统活动 | Traditional Activities"]
)

# ==================== 建筑标签页 ====================
with tab_building:
    st.markdown('<div class="chinese-title">🏯 东方营造 · 木构华章</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="english-title">Chinese Architectural Wisdom: Timber Frames and Harmony</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        中国传统建筑以木结构为核心，讲究对称、天人合一、风水格局，飞檐翘角、斗拱榫卯无不体现古人的智慧与审美。
        """,
        unsafe_allow_html=False,
    )

    # 1. 故宫
    with st.expander("🏰 故宫 | The Forbidden City", expanded=True):
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("**中文介绍**")
            st.markdown(
                "故宫，又称紫禁城，位于北京中轴线的中心，是明清两代的皇家宫殿。始建于1406年，"
                "拥有大小宫殿七十多座，房屋九千余间，是世界上现存规模最大、保存最为完整的木质结构古建筑群之一。"
                "其金碧辉煌的屋顶、朱红宫墙和精美彩绘象征着皇权的至高无上。"
            )
            st.markdown("**English Introduction**")
            st.markdown(
                "The Forbidden City, also known as the Palace Museum, sits at the heart of Beijing's central axis. "
                "It served as the imperial palace during the Ming and Qing dynasties. Construction began in 1406, "
                "and it comprises over 70 palace complexes with more than 9,000 rooms. It is one of the largest and "
                "best-preserved ancient wooden structures in the world, with golden roofs, red walls, and intricate "
                "paintings symbolizing supreme imperial authority."
            )
        with col2:
            st.markdown("✨ **趣味事实**")
            st.markdown(
                "- 故宫的房屋数量为9999.5间（半间为文渊阁后的楼梯间）。\n"
                "- 太和殿的檐角有10个脊兽，为最高规格。"
            )
    # 2. 长城
    with st.expander("🧱 长城 | The Great Wall"):
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("**中文介绍**")
            st.markdown(
                "长城是中国古代第一军事防御工程，最早修筑于公元前7世纪，秦始皇连接和修缮了各国城墙。"
                "现存长城主要为明代修建，总长度超过2.1万千米，横跨山川荒漠，被誉为世界七大奇迹之一。"
            )
            st.markdown("**English Introduction**")
            st.markdown(
                "The Great Wall is a monumental military defense system first built in the 7th century BC. "
                "Emperor Qin Shi Huang connected and reinforced existing walls. The most well-preserved sections "
                "date from the Ming Dynasty, stretching over 21,000 kilometers across mountains and deserts, "
                "renowned as one of the Seven Wonders of the World."
            )
        with col2:
            st.info("💡 你知道长城并非一道连续墙体吗？它包含瞭望台、烽火台和堡垒，构成多层次防御体系。")
    # 3. 苏州园林
    with st.expander("🌿 苏州园林 | Classical Gardens of Suzhou"):
        st.markdown("**中文介绍**")
        st.markdown(
            "苏州园林是中国私家园林的代表，以“咫尺之内再造乾坤”著称。拙政园、留园等九座园林被列入世界遗产。"
            "其设计融合了山水、建筑、花木、书画，讲究移步换景，意境幽远。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Suzhou gardens exemplify classical Chinese private gardens, renowned for 'creating a universe within a small space'. "
            "Nine gardens, including the Humble Administrator's Garden and Lingering Garden, are UNESCO World Heritage sites. "
            "They integrate hills, ponds, pavilions, plants, and calligraphy to achieve harmonious scenery that changes with every step."
        )
    # 4. 福建土楼
    with st.expander("🟤 福建土楼 | Fujian Tulou"):
        st.markdown("**中文介绍**")
        st.markdown(
            "福建土楼是客家民居的独特形式，多为圆形或方形的大型夯土建筑，用于家族聚居和防御。"
            "土楼内部水井、粮仓等设施齐全，展现了宗族互助与集体智慧。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Fujian Tulou are unique earthen structures built by the Hakka people, usually circular or square, "
            "designed for communal living and defense. Inside, they have wells, granaries, and living quarters, "
            "reflecting clan cooperation and collective wisdom."
        )
    # 额外建筑知识
    st.markdown("---")
    st.markdown("### 📐 建筑特色术语 | Key Architectural Terms")
    st.markdown(
        """
        - **斗拱 (Dougong)**：木结构中的支撑部件，层层出挑，既承重又装饰。
        - **榫卯 (Sunmao)**：凹凸结合的连接方式，不用铁钉却极其牢固。
        - **飞檐 (Flying eaves)**：屋角向上翘起，扩大采光并利于排水。
        """
    )

# ==================== 节日标签页 ====================
with tab_festival:
    st.markdown('<div class="chinese-title">🎊 岁时节庆 · 情系家国</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="english-title">Seasonal Celebrations: Family, Ancestors and Nature</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        中国传统节日大多与农历、节气、历史传说相关，承载着团聚、祈福和纪念的文化内核。
        """,
        unsafe_allow_html=False,
    )

    # 春节
    with st.expander("🧧 春节 | Spring Festival (Chinese New Year)", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**📖 中文介绍**")
            st.markdown(
                "春节是农历正月初一，是中国最重要的传统节日。节前扫尘、贴春联、挂年画；除夕夜全家吃年夜饭、守岁；"
                "正月初一拜年、发红包、放鞭炮。春节象征辞旧迎新、团圆和睦。"
            )
        with col2:
            st.markdown("**📖 English Introduction**")
            st.markdown(
                "The Spring Festival marks the first day of the lunar calendar, China's most important holiday. "
                "Traditions include house cleaning, pasting couplets, New Year's Eve dinner (reunion dinner), staying up late, "
                "giving red envelopes (hongbao), and setting off fireworks. It symbolizes bidding farewell to the old and welcoming the new."
            )
        st.markdown("🌟 **特色食物**：饺子（北方）、年糕（南方）、汤圆。寓意财富与年年高升。")
    # 端午节
    with st.expander("🐉 端午节 | Dragon Boat Festival"):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**中文介绍**")
            st.markdown(
                "农历五月初五，纪念爱国诗人屈原。主要习俗：吃粽子（用竹叶包裹糯米）、赛龙舟、挂艾草、饮雄黄酒。"
                "端午节2009年被列入联合国非遗。"
            )
        with col2:
            st.markdown("**English Introduction**")
            st.markdown(
                "Falling on the 5th day of the 5th lunar month, this festival honors poet Qu Yuan. Customs include eating zongzi "
                "(sticky rice wrapped in bamboo leaves), dragon boat racing, hanging mugwort, and drinking realgar wine. "
                "It was inscribed on UNESCO's Intangible Cultural Heritage list in 2009."
            )
    # 中秋节
    with st.expander("🌕 中秋节 | Mid-Autumn Festival"):
        st.markdown("**中文介绍**")
        st.markdown(
            "农历八月十五，因正值秋季中间而得名。习俗：赏月、吃月饼、点灯笼、团圆饭。传说嫦娥奔月、玉兔捣药。"
            "月饼象征圆满与团聚。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Held on the 15th day of the 8th lunar month, it celebrates the harvest under the full moon. Traditions: "
            "moon gazing, eating mooncakes, lighting lanterns, and family reunions. Legends include Chang'e flying to the moon and the jade rabbit."
        )
    # 其他节日简述
    with st.expander("📅 更多节日 | More Festivals"):
        st.markdown(
            """
            - **元宵节 (Lantern Festival)**：正月十五，吃元宵、猜灯谜、舞龙灯。
            - **清明节 (Qingming Festival)**：扫墓祭祖，踏青插柳。
            - **七夕节 (Qixi Festival)**：中国情人节，源于牛郎织女传说。
            - **重阳节 (Double Ninth Festival)**：登高望远，敬老赏菊。
            """
        )
    st.markdown("---")
    st.markdown("📌 这些节日不仅是假期，更是中华文化价值观（孝道、团结、爱国）的集中体现。")

# ==================== 食物标签页 ====================
with tab_food:
    st.markdown('<div class="chinese-title">🍽️ 舌尖华夏 · 五味调和</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="english-title">Flavors of China: Harmony of Five Tastes</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        中国美食讲究色、香、味、形、意，各地菜系风格迥异，背后蕴含着丰富的文化故事与养生哲学。
        """,
        unsafe_allow_html=False,
    )

    # 北京烤鸭
    with st.expander("🦆 北京烤鸭 | Peking Duck", expanded=True):
        st.markdown("**中文介绍**")
        st.markdown(
            "北京烤鸭选用优质填鸭，以果木烤制，皮脆肉嫩。通常配以薄饼、甜面酱、黄瓜条和葱丝卷食。"
            "全聚德、便宜坊等老字号享誉全球。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Peking duck is roasted over fruitwood, resulting in crispy skin and tender meat. It is traditionally served "
            "with thin pancakes, sweet bean sauce, cucumber strips, and scallions. Famous restaurants like Quanjude have made it an iconic dish."
        )
    # 饺子
    with st.expander("🥟 饺子 | Dumplings (Jiaozi)"):
        st.markdown("**中文介绍**")
        st.markdown(
            "饺子源于东汉张仲景，最初药用。现为北方主食，馅料多样（猪肉、白菜、虾仁等）。除夕吃饺子象征更岁交子，"
            "形状似元宝寓意招财进宝。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Dumplings originated in the Eastern Han dynasty as a medical remedy. Today they are a staple in northern China, "
            "with various fillings. Eating dumplings on New Year's Eve symbolizes bidding farewell to the old and welcoming the new, "
            "and their gold-ingot shape represents wealth."
        )
    # 火锅
    with st.expander("🍲 火锅 | Hot Pot"):
        st.markdown("**中文介绍**")
        st.markdown(
            "火锅是一种社交性极强的餐饮形式，汤底分麻辣、清汤、菌汤等。食客自涮生肉片、蔬菜、豆制品，蘸调料食用。"
            "重庆火锅尤其以麻辣著称。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Hot pot is a highly social meal where diners cook raw ingredients in simmering pots of broth (spicy, mild, or mushroom). "
            "Dipped in sauces, it's beloved across China. Chongqing hot pot is famous for its numbing spiciness."
        )
    # 月饼
    with st.expander("🥮 月饼 | Mooncake"):
        st.markdown("**中文介绍**")
        st.markdown(
            "月饼是中秋节的标志性食品，通常皮薄馅丰，传统馅料有莲蓉、豆沙、五仁、蛋黄。现代还有冰皮、水果等新式月饼。"
            "月饼上的花纹寓意团圆美满。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Mooncakes are the signature food of the Mid-Autumn Festival. They have a thin crust and rich fillings like lotus seed paste, "
            "red bean, mixed nuts, and egg yolk. Modern versions include snow skin and fruit flavors. The patterns on mooncakes symbolize reunion."
        )
    # 小笼包
    with st.expander("🥟 小笼包 | Soup Dumplings (Xiaolongbao)"):
        st.markdown("**中文介绍**")
        st.markdown(
            "小笼包源自上海、江苏一带，皮薄馅大，内含鲜汤。吃法口诀：'轻轻提，慢慢移，先开窗，后喝汤'。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Originating from Shanghai and Jiangsu, xiaolongbao have thin wrappers, generous fillings, and savory soup inside. "
            "The eating technique is: 'Gently lift, slowly move, poke a hole, sip the soup, then enjoy.'"
        )
    st.markdown("---")
    st.markdown("#### 🧂 八大菜系概览 | Eight Great Cuisines")
    st.markdown(
        "鲁菜（咸鲜）、川菜（麻辣）、粤菜（清淡）、苏菜（刀工）、闽菜（鲜香）、浙菜（清爽）、湘菜（香辣）、徽菜（火功）。"
        "\n*Shandong (salty), Sichuan (spicy), Guangdong (light), Jiangsu (knife skills), Fujian (umami), Zhejiang (fresh), Hunan (aromatic spicy), Anhui (braising).*"
    )

# ==================== 活动标签页 ====================
with tab_activity:
    st.markdown('<div class="chinese-title">🏮 民俗雅趣 · 文武兼修</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="english-title">Living Traditions: Rituals, Sports and Folk Arts</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        从节庆表演到日常修身养性，传统活动体现了中国人对健康、和谐与精神追求的重视。
        """,
        unsafe_allow_html=False,
    )

    # 赛龙舟
    with st.expander("🚣 赛龙舟 | Dragon Boat Racing", expanded=True):
        st.markdown("**中文介绍**")
        st.markdown(
            "赛龙舟是端午节的核心活动，船头装饰成龙形，多人划桨竞渡。起源于纪念屈原，民众划船寻找其遗体并投食驱鱼。"
            "如今已发展为国际体育赛事。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Dragon boat racing is the centerpiece of the Dragon Boat Festival. Long boats decorated like dragons race to the beat of drums. "
            "It commemorates Qu Yuan, as people rowed out to search for his body. Today it's a global sport."
        )
    # 舞狮舞龙
    with st.expander("🦁 舞狮 & 舞龙 | Lion Dance & Dragon Dance"):
        st.markdown("**中文介绍**")
        st.markdown(
            "舞狮、舞龙常见于春节、开业或庆典。狮子象征吉祥，龙代表权威和雨水。表演者配合鼓点模仿动物神态，"
            "尤其南方醒狮有采青等高难度动作。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Lion and dragon dances are performed during Chinese New Year, store openings, and festivals. The lion symbolizes good luck, "
            "and the dragon represents power and rain. Performers mimic animals' movements with drum beats; southern lion dance features "
            "'plucking the greens' stunts."
        )
    # 太极拳
    with st.expander("🧘 太极拳 | Tai Chi Chuan"):
        st.markdown("**中文介绍**")
        st.markdown(
            "太极拳是一种内外兼修的武术，动作缓慢柔和，强调以柔克刚、呼吸配合。对健康大有裨益，被广泛用于养生，"
            "也是联合国非遗项目。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Tai Chi is an internal martial art known for its slow, graceful movements, focusing on relaxation, balance, and breath control. "
            "It offers great health benefits and is a UNESCO Intangible Cultural Heritage item."
        )
    # 书法
    with st.expander("🖌️ 书法 | Chinese Calligraphy"):
        st.markdown("**中文介绍**")
        st.markdown(
            "书法是用毛笔书写汉字的艺术，分为篆隶楷行草五体。文房四宝（笔墨纸砚）必不可少。"
            "书法体现个人修养与意境，与中国绘画、诗歌紧密相连。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Calligraphy is the art of writing Chinese characters with a brush. There are five major styles: seal, clerical, regular, running, and cursive. "
            "The 'Four Treasures of the Study' (brush, ink, paper, inkstone) are essential. It reflects one's character and is closely linked to painting and poetry."
        )
    # 剪纸
    with st.expander("✂️ 剪纸 | Paper-cutting"):
        st.markdown("**中文介绍**")
        st.markdown(
            "剪纸是用剪刀或刻刀在纸上创作镂空图案，常用于窗花、灯笼装饰。吉祥图案如福、寿、喜、鱼（余）等，"
            "2009年入选世界非遗。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Paper-cutting involves creating intricate designs by cutting paper with scissors or knives. It is used for window decorations and lanterns. "
            "Common motifs include 'fu' (happiness), 'shou' (longevity), 'xi' (double happiness), and fish (abundance). UNESCO-listed since 2009."
        )
    # 围棋
    with st.expander("⚫⚪ 围棋 | Go (Weiqi)"):
        st.markdown("**中文介绍**")
        st.markdown(
            "围棋起源于中国，有4000多年历史。棋盘纵横19道，黑白棋子交替下，以围地多者为胜。"
            "围棋蕴含兵法、哲学，被誉为智力运动的瑰宝。"
        )
        st.markdown("**English Introduction**")
        st.markdown(
            "Go originated in China over 4,000 years ago. Played on a 19x19 grid with black and white stones, the goal is to control more territory. "
            "It embodies military strategy and philosophy, regarded as a gem of intellectual sports."
        )
    st.markdown("---")
    st.markdown("💃 其他活动：皮影戏、古琴演奏、茶艺、放风筝、抖空竹等，均承载着丰富的文化记忆。")

# 页脚
st.markdown("---")
st.markdown(
    """
    <footer>
        中华传统文化 · 薪火相传 | Chinese Traditional Culture — Passed Down for Generations<br>
        数据来源综合自公开文化资料 | 本网页用于展示与学习
    </footer>
    """,
    unsafe_allow_html=True,
)