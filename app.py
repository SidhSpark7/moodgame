import streamlit as st

# 1. ඇප් එකේ මාතෘකාව
st.title("🎮 Mood Matcher: අද ඔයාට ගැලපෙන ගේම් එක")
st.write("ඔබේ මූඩ් එකට හරියනම ගේම් එක හොයාගන්න පහල ප්‍රශ්න වලට උත්තර දෙන්න.")

# --- ඉන්පුට් කොටස (ප්‍රශ්න ටික) ---
col1, col2 = st.columns(2)

with col1:
    energy = st.radio(
        "1. දැන් ඇඟට දැනෙන්නේ කොහොමද?",
        ["මාර ෆිට් එකේ ඉන්නේ (High Energy)", "ටිකක් මහන්සියි / කම්මැලියි (Low Energy)"]
    )

with col2:
    social = st.radio(
        "2. දැන් කැමති කොහොම ඉන්නද?",
        ["තනියම ලෝකයක් හදාගන්න (Solo)", "යාළුවොත් එක්ක එකතු වෙන්න (With Friends)"]
    )

brain = st.selectbox(
    "3. මොළේට කොච්චර වැඩ දෙන්න කැමතිද?",
    ["හොඳට හිතලා ප්ලෑන් ගහන්න ඕනේ (Strategy/Puzzle)", 
     "ලොකුවට හිතන්න බෑ, ෆන් එකක් ඕනේ (Action/Relaxing)"]
)

# --- ලොජික් කොටස (තීරණ ගැනීම) ---
recommended_game = ""
reason = ""
image_url = "" # ගේම් එකේ පින්තූරයක් දාන්න පුළුවන් නම් මරු

if st.button("මට ගැලපෙන ගේම් එක කියන්න! 🎲"):
    
    # Logic 1: මහන්සියි + තනියම + හිතන්න බෑ (Relaxing)
    if "Low Energy" in energy and "Solo" in social and "ෆන් එකක්" in brain:
        recommended_game = "Stardew Valley / Minecraft (Creative)"
        reason = "ඔයාට දැන් ඕනේ ඔළුවට වදයක් නැති, හිත නිවෙන ලස්සන ගේම් එකක්. වගාවක් දාගෙන, ගෙයක් හදාගෙන පාඩුවේ ඉන්න."
    
    # Logic 2: ෆිට් එකේ ඉන්නවා + තනියම + ෆන් එකක් (Action)
    elif "High Energy" in energy and "Solo" in social and "ෆන් එකක්" in brain:
        recommended_game = "Doom Eternal / GTA V"
        reason = "ඔයාගේ ඇඟේ තියෙන වැඩිපුර ශක්තිය පිට කරන්න හොඳම ක්‍රමය තමයි මේක. ගිහින් කුඩු පට්ටම් කරන්න!"

    # Logic 3: ෆිට් එකේ ඉන්නවා + යාළුවො එක්ක + ෆන් (Competitive)
    elif "High Energy" in energy and "With Friends" in social:
        recommended_game = "Valorant / PUBG / FIFA"
        reason = "යාළුවෝ එක්ක පොඩි තරඟයක් දීලා දිනන්න නියම වෙලාව."

    # Logic 4: මහන්සියි + හිතන්න ඕනේ (Puzzle/Story)
    elif "Low Energy" in energy and "හිතන්න ඕනේ" in brain:
        recommended_game = "Portal 2 / Civilization VI"
        reason = "ඇඟට මහන්සියි වුණාට මොළේ ෆ්රෙෂ්. හිමින් සැරේ කල්පනා කරලා විසඳන ගේම් එකක් ඔයාට ගැලපෙනවා."
    
    # Default (වෙනත් ඕනෑම අවස්ථාවකට)
    else:
        recommended_game = "Among Us / Fall Guys"
        reason = "මේ වෙලාවට සැහැල්ලු, හිනා වෙවී ගහන්න පුළුවන් පොඩි ගේම් එකක් තමයි හොඳම."

    # --- අවුට්පුට් කොටස ---
    st.success(f"🎯 අපි රෙකමදාරු කරන්නේ: **{recommended_game}**")
    st.info(f"💡 හේතුව: {reason}")