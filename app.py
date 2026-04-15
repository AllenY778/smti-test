import streamlit as st

# 1. 页面基础设置
st.set_page_config(page_title="SMTI 血统鉴定", page_icon="💔")

# 2. 初始化记忆中枢
if 'step' not in st.session_state:
    st.session_state.step = 0 # 0是欢迎页, 1-10是题目, 11是结果
    st.session_state.scores = {"葬爱": 0, "狂少": 0, "颓废": 0}

st.title("✨ SMTI 非主流人格确诊 ✨")
st.markdown("---")

# 3. 题库数据
questions = [
    "1. 当你在网吧听到《飞向别人的床》，你会？",
    "2. 现在的 QQ 签名最本能想写哪句？",
    "3. 看到空间好友给你留言“跑堂狗必死”，你觉得？",
    "4. 如果去剪头，你会要求理发师？",
    "5. 最喜欢的自拍姿势是？",
    "6. 你的空间背景音乐（BGM）必须是哪首神曲？",
    "7. 如果要去溜冰场（旱冰场），你的首选动作是？",
    "8. 遇到喜欢的人，你会怎么表达心意？",
    "9. 别人骂你“好非主流啊”，你的第一反应是？",
    "10. 你的手上必须佩戴什么装饰品？"
]

options = [
    ["默默流下一滴眼泪，点上一根尊爵", "猛地站起来，冲过去跟隔壁机子一起甩头", "觉得吵，默默戴上耳机切黑白滤镜自拍"],
    ["洳淉噯，請罙噯... 错过硪，沵袙孒嗎？", "芣婹蒾纞滒，滒呮湜個傳説。", "用45度角仰望天空，眼泪才不会掉下来。"],
    ["心如刀割，写一篇日志《原来我们都变了》", "立刻回踩，并在他留言板刷满屏的“你是猪”", "无所谓，反正心已经碎了，不在乎再多一道伤口"],
    ["剪一个能遮住左眼的斜刘海，发尾要打薄", "全部立起来，颜色一定要够炸，最好是亮粉色", "剪短点吧，反正这张脸也没人看"],
    ["低头收下巴，用刘海挡住半张脸", "对着镜子露出结实的肱二头肌，眼神犀利", "黑白滤镜，站在楼顶看夕阳的背影"],
    ["许嵩的《玫瑰花的葬礼》", "劲舞团神曲《水仙》", "全损音质的压抑纯音乐"],
    ["一个人默默滑到角落等扶", "倒滑、龙卷风转圈，引起全场尖叫", "坐在栏杆上抽烟，冷笑看着人群"],
    ["递上一封烧过边缘的情书", "在大门口喊：做我老婆，以后这片网吧我罩你！", "在黑暗中默默守护，不说话"],
    ["苦笑：你懂什么，这是我最后的倔强", "怒拍桌子：老子这是最前沿的潮流！", "眼神空洞：这世界本来就是错的"],
    ["带有十字架的钛钢项链", "满手骷髅头戒指", "一条割过腕的绷带"]
]

# 4. 流程控制逻辑

# --- A. 欢迎页 ---
if st.session_state.step == 0:
    st.image("cover.jpg", caption="曾经的辉煌，你还记得吗？")
    st.info("""
    **【前言】**
    欢迎来到千禧年灵魂唤醒中心。这里没有MBTI的复杂逻辑，只有DNA里最原始的躁动。
    
    你是网吧包夜的孤独患者？还是溜冰场最亮的仔？
    请闭上眼，深呼吸，回到那个充满火星文、斜刘海和5元QQ秀的时代。
    """)
    if st.button("🚀 开启血统觉醒 🚀", use_container_width=True):
        st.session_state.step = 1
        st.rerun()

# --- B. 答题页 ---
elif 1 <= st.session_state.step <= 10:
    idx = st.session_state.step - 1
    st.progress(st.session_state.step / 10, text=f"进度: {st.session_state.step}/10")
    st.subheader(questions[idx])
    
    # 【修改1】index=None 让默认不选中任何项
    choice = st.radio("请选择：", options[idx], index=None, key=f"q_{idx}")
    
    if st.button("下一题 ➡️", use_container_width=True):
        if choice is None:
            st.warning("⚠️ 别逃避，选一个最扎心的选项！")
        else:
            # 计分
            if choice == options[idx][0]: st.session_state.scores["葬爱"] += 1
            elif choice == options[idx][1]: st.session_state.scores["狂少"] += 1
            else: st.session_state.scores["颓废"] += 1
            
            st.session_state.step += 1
            st.rerun()

# --- C. 结果页 ---
else:
    final_result = max(st.session_state.scores, key=st.session_state.scores.get)
    st.balloons()
    st.header("📄 【你的确诊报告】")
    
    # 【修改2】更有意思的人格说明
    if final_result == "葬爱":
        st.error("💔 **确诊结果：葬爱家族·末代贵族**")
        st.write("""
        **【性格分析】**
        你是一个内心极度细腻且多愁善感的人。你的世界是由文字组成的，尤其是那种带波浪号和符号的火星文。
        你崇尚“极致的纯粹”，对感情有着近乎偏执的执着。
        
        **【社交建议】**
        多抬头看看天空，虽然眼泪会流下来，但老看地板刘海容易乱。
        """)
    elif final_result == "狂少":
        st.warning("👑 **确诊结果：极道狂少·网吧霸主**")
        st.write("""
        **【性格分析】**
        你是那种天生的焦点。只要你出现，背景音乐必须响起。
        你不屑于世俗的眼光，你的力量来自于对自由的渴望和对空格键的摧残。
        
        **【社交建议】**
        收起你的肱二头肌，网吧老板已经把你列入黑名单了，轻点砸键盘。
        """)
    else:
        st.info("🚬 **确诊结果：暗黑颓废·孤独守望者**")
        st.write("""
        **【性格分析】**
        你已经看透了这个世界的虚伪。你是那种会在热闹的聚会中，独自躲在角落数蚂蚁的人。
        黑白色是你的保护色，烟雾（或者假装有烟雾）是你的护城河。
        
        **【社交建议】**
        偶尔也试试彩色的滤镜吧，其实这个世界除了你，还有别人也挺傻的。
        """)
        
    if st.button("🔄 往事随风（重新测试）", use_container_width=True):
        st.session_state.step = 0
        st.session_state.scores = {"葬爱": 0, "狂少": 0, "颓废": 0}
        st.rerun()