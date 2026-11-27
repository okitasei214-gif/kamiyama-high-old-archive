import streamlit as st
import streamlit.components.v1 as components
import torch
import torch.nn as nn
import random
import time
import os
import base64

# ---------------------------------------------------------
# 1. Core Neural Network Model Definition
# ---------------------------------------------------------
class ChitaBrain(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(2, 8)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(8, 2)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        return x

def text_to_vector(text):
    val = sum([ord(c) for c in text])
    return [val % 100 / 100.0, len(text) / 20.0]

@st.cache_resource
def load_model():
    model = ChitaBrain()
    model.load_state_dict(torch.load("model_hyouka.pt"))
    model.eval()
    return model

model = load_model()

# ---------------------------------------------------------
# 2. Configuration & Frontend Injection (The Magic)
# ---------------------------------------------------------
st.set_page_config(page_title="Kamiyama High: Old Archive", layout="wide")

def get_base64(filepath):
    if os.path.exists(filepath):
        with open(filepath, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return ""

# CSS Hacks for Layout
st.markdown("""
<style>
/* Right-align user chat messages */
div[data-testid="stChatMessage"]:has(img[alt="user avatar"]),
div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) {
    flex-direction: row-reverse;
    text-align: right;
}
div[data-testid="stChatMessage"]:has(img[alt="user avatar"]) div[data-testid="stMarkdownContainer"],
div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) div[data-testid="stMarkdownContainer"] {
    text-align: right;
}
/* Polaroid Gallery Style */
.polaroid {
    background: #fff;
    padding: 15px 15px 40px 15px;
    box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2), 0 6px 20px 0 rgba(0,0,0,0.19);
    text-align: center;
    margin: auto;
    width: 80%;
    max-width: 600px;
    border-radius: 2px;
}
.polaroid img {
    width: 100%;
    height: auto;
    border: 1px solid #ddd;
}
.polaroid-caption {
    color: #333;
    font-family: "Courier New", Courier, monospace;
    font-size: 18px;
    margin-top: 15px;
    font-weight: bold;
}
/* Hide the default button text for the image buttons to keep it clean */
button:has(img) p {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# Javascript Injection for BGM, Click SFX, and Image Buttons
b64_bgm1 = get_base64("bgm_investigation.mp3")
b64_bgm2 = get_base64("bgm_truth.mp3")
b64_click = get_base64("sfx_click.mp3")
b64_arr_l = get_base64("arrow_left.jpg")
b64_arr_r = get_base64("arrow_right.jpg")

js_magic = f"""
<script>
const doc = window.parent.document;

// 1. Global Click SFX
if (!doc.getElementById('sfx-click-listener') && '{b64_click}' !== '') {{
    const script = doc.createElement('script');
    script.id = 'sfx-click-listener';
    script.innerHTML = `
        document.addEventListener('click', function(e) {{
            if(e.target.closest('button')) {{
                let clickAudio = new Audio('data:audio/mpeg;base64,{b64_click}');
                clickAudio.volume = 0.5;
                clickAudio.play().catch(e=>console.log(e));
            }}
        }});
    `;
    doc.body.appendChild(script);
}}

// 2. Continuous BGM Player (Prevents restarting on every Streamlit action)
if (!doc.getElementById('bgm-player') && '{b64_bgm1}' !== '') {{
    const audio = doc.createElement('audio');
    audio.id = 'bgm-player';
    audio.loop = true;
    audio.volume = 0.4;
    audio.src = 'data:audio/mpeg;base64,{b64_bgm1}';
    doc.body.appendChild(audio);
    
    // Autoplay policy workaround: play on first click anywhere
    doc.addEventListener('click', () => {{
        if (audio.paused) audio.play().catch(e=>console.log(e));
    }}, {{once: true}});
}}

// Handle BGM switch on Ending Phase
const player = doc.getElementById('bgm-player');
const currentPhase = '{st.session_state.get("game_phase", "intro")}';
if (player && currentPhase === 'ending' && !player.dataset.endingPlayed && '{b64_bgm2}' !== '') {{
    player.src = 'data:audio/mpeg;base64,{b64_bgm2}';
    player.play();
    player.dataset.endingPlayed = "true";
}}

// 3. Custom Image Buttons Replacement
if (!doc.getElementById('btn-observer') && ('{b64_arr_l}' !== '' || '{b64_arr_r}' !== '')) {{
    const observerScript = doc.createElement('script');
    observerScript.id = 'btn-observer';
    observerScript.innerHTML = `
        const observer = new MutationObserver(() => {{
            const btns = document.querySelectorAll('button');
            btns.forEach(b => {{
                if(b.innerText.includes('PREVIOUS_PIC') && !b.innerHTML.includes('<img')) {{
                    b.innerHTML = '<img src="data:image/jpeg;base64,{b64_arr_l}" style="width:50px;height:auto;">';
                }}
                if(b.innerText.includes('NEXT_PIC') && !b.innerHTML.includes('<img')) {{
                    b.innerHTML = '<img src="data:image/jpeg;base64,{b64_arr_r}" style="width:50px;height:auto;">';
                }}
            }});
        }});
        observer.observe(document.body, {{childList: true, subtree: true}});
    `;
    doc.body.appendChild(observerScript);
}}
</script>
"""
components.html(js_magic, height=0, width=0)

def get_avatar(role):
    if role == "user":
        return "oreki.png" if os.path.exists("oreki.png") else "user"
    else:
        return "chitanda.png" if os.path.exists("chitanda.png") else "assistant"

def play_message_sfx():
    b64_msg = get_base64("sfx_message.mp3")
    if b64_msg:
        audio_html = f"""
        <audio autoplay style="display:none;">
            <source src="data:audio/mpeg;base64,{b64_msg}" type="audio/mpeg">
        </audio>
        """
        st.markdown(audio_html, unsafe_allow_html=True)

# ---------------------------------------------------------
# 3. Game Data Dictionary
# ---------------------------------------------------------
CLUE_DATA = {
    "iscream": {
        "img": "crying.png", 
        "cap": "The Despair: Crying over 'I scream'",
        "text": "Wait... Ice cream... I scream... I get it now! My uncle used this word to leave behind his despair. I don't know if I was scared or sad, but I cried my eyes out back then..."
    },
    "scapegoat": {
        "img": "solidarity.png", 
        "cap": "The Scapegoat: Radical article",
        "text": "That's a really important point! The student movement got totally out of control. As the president, my uncle was forced to be the scapegoat! Look at what it says in this article 'Solidarity and the Congratulatory Cannon'..."
    },
    "festival": {
        "img": "festival.png", 
        "cap": "The Riot: Cultural festival protest",
        "text": "Yes, it was about the riot during the cultural festival. I found a photo of the schoolyard gathering in the records. It's packed with protesting students..."
    },
    "reason": {
        "img": "reason.png", 
        "cap": "The Motive: Autonomy violated",
        "text": "If you're wondering why they rioted... it's because the adults decided to cut the cultural festival short. The students felt their 'autonomy was violated', so they fought back!"
    },
    "strike": {
        "img": "strike.png", 
        "cap": "The Resistance: Empty classrooms",
        "text": "As for how they protested... they chose to strike! Those empty classrooms were their silent resistance."
    },
    "negotiate": {
        "img": "negotiation.png", 
        "cap": "The Burden: Forced to negotiate",
        "text": "Because my uncle was the Classics Club president, he was forced to negotiate with the teachers as the student rep... He never really wanted to be a hero at all."
    },
    "record": {
        "img": "record.png", 
        "cap": "The Timeline: Club magazine record",
        "text": "About the exact timeline! I found a super important issue of the club magazine. It clearly records the dates of the festival and the day my uncle was expelled..."
    }
}

# ---------------------------------------------------------
# 4. State Machine Initialization
# ---------------------------------------------------------
if "game_phase" not in st.session_state:
    st.session_state.game_phase = "intro"
if "clues_found" not in st.session_state:
    st.session_state.clues_found = set()
if "clues_shown" not in st.session_state:
    st.session_state.clues_shown = False
if "fail_count" not in st.session_state:
    st.session_state.fail_count = 0
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Oreki, is that you? I've been stuck here for ages... What exactly happened to my uncle back then? Can you help me out?", "images": []}
    ]

# ---------------------------------------------------------
# 5. Phase 1: Intro Interface
# ---------------------------------------------------------
if st.session_state.game_phase == "intro":
    st.title("Unknown Storage Device Connected...")
    st.markdown("---")
    st.markdown("""
    ### SYSTEM LOG - April 15, 2045
    You are a freshman at Kamiyama High School. Out of a love for literature, you joined the **Classics Club**.
    
    This afternoon, while browsing dusty materials on the old bookshelf in the club room, an old USB drive fell out of a yellowed anthology.
    On the casing of the drive, a faded piece of tape reads in handwritten letters:
    > **"Eru Chitanda - Digital Consciousness"**
    
    Driven by intense curiosity, you plug it into your computer. The screen flickers, and a retro terminal interface pops up...
    """)
    st.markdown("---")
    if st.button("Initialize Terminal Connection"):
        st.session_state.game_phase = "chat"
        st.rerun()

# ---------------------------------------------------------
# 6. Phase 2 & 3: Chat Interface & Interactive Gallery
# ---------------------------------------------------------
if st.session_state.game_phase in ["chat", "ending"]:
    
    with st.sidebar:
        st.header("Kamiyama High: Old Archive")
        st.markdown("---")
        st.markdown("**Time of Incident:** 45 years ago\n\n**Key Figure:** Jun Sekitani (Former President of the Classics Club)")
        st.markdown("**Known Clues:**\n1. Her uncle was the president of the Classics Club.\n2. A student movement occurred at the school.\n3. Her uncle was forced to drop out (expelled).\n4. He named the club anthology *Hyouka*.\n5. Chitanda cried in despair after hearing the meaning of the name.")
        st.markdown("---")
        st.info("System Hint: Enter English keywords to investigate (e.g., movement, expelled, ice cream, strike, reason).")

    st.title("Kamiyama High: Old Relic Terminal")
    
    # Render chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar=get_avatar(msg["role"])):
            st.markdown(msg["content"])
            for img_path in msg.get("images", []):
                if os.path.exists(img_path):
                    st.image(img_path)

    # Render Ending Polaroid Gallery
    if st.session_state.game_phase == "ending":
        st.markdown("---")
        st.error("SYSTEM LOCKDOWN LIFTED: THE TRUTH REVEALED")
        
        # Build gallery list on first render
        if "gallery" not in st.session_state:
            st.session_state.gallery = []
            for key, data in CLUE_DATA.items():
                if key not in st.session_state.clues_found:
                    st.session_state.gallery.append(data)
            st.session_state.gallery.extend([
                {"img": "hyouka.png", "cap": "The True Form: 'Hyouka' Issue No. 2"},
                {"img": "stage_farewell.png", "cap": "The Deal: A 5-Day Festival for One Sacrifice"},
                {"img": "expelled_alone.png", "cap": "The Aftermath: Expelled a Week Later"}
            ])
            st.session_state.gallery_idx = 0

        # Display current polaroid
        current_item = st.session_state.gallery[st.session_state.gallery_idx]
        img_file = current_item["img"]
        
        if os.path.exists(img_file):
            b64_img = get_base64(img_file)
            polaroid_html = f"""
            <div class="polaroid">
                <img src="data:image/png;base64,{b64_img}">
                <div class="polaroid-caption">{current_item["cap"]}</div>
            </div>
            <br>
            """
            st.markdown(polaroid_html, unsafe_allow_html=True)
        else:
            st.error(f"[SYSTEM LOG: Missing Polaroid Image -> '{img_file}']")

        # Carousel Controls (Using the customized invisible text that JS turns into images)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("PREVIOUS_PIC"):
                st.session_state.gallery_idx = (st.session_state.gallery_idx - 1) % len(st.session_state.gallery)
                st.rerun()
        with col3:
            if st.button("NEXT_PIC"):
                st.session_state.gallery_idx = (st.session_state.gallery_idx + 1) % len(st.session_state.gallery)
                st.rerun()
                
        st.markdown("---")
        if st.button("Terminate Connection & Reset Memory"):
            st.session_state.clear()
            st.rerun()

    # Chat interaction logic
    if st.session_state.game_phase == "chat":
        if prompt := st.chat_input("Enter your deduction..."):
            
            st.session_state.messages.append({"role": "user", "content": prompt, "images": []})
            with st.chat_message("user", avatar=get_avatar("user")):
                st.markdown(prompt)

            prompt_lower = prompt.lower()
            reply = ""
            reveal_images = []
            found_this_turn = False
            already_known = False

            # Keyword parsing
            if any(kw in prompt_lower for kw in ["ice cream", "pun", "scream"]):
                if "iscream" not in st.session_state.clues_found:
                    reply = CLUE_DATA["iscream"]["text"]
                    reveal_images.append(CLUE_DATA["iscream"]["img"])
                    st.session_state.clues_found.add("iscream")
                    found_this_turn = True
                else: already_known = True

            elif any(kw in prompt_lower for kw in ["expel", "scapegoat", "sacrifice", "forced", "blame"]):
                if "scapegoat" not in st.session_state.clues_found:
                    reply = CLUE_DATA["scapegoat"]["text"]
                    reveal_images.append(CLUE_DATA["scapegoat"]["img"])
                    st.session_state.clues_found.add("scapegoat")
                    found_this_turn = True
                else: already_known = True

            elif any(kw in prompt_lower for kw in ["festival", "riot", "movement"]):
                if "festival" not in st.session_state.clues_found:
                    reply = CLUE_DATA["festival"]["text"]
                    reveal_images.append(CLUE_DATA["festival"]["img"])
                    st.session_state.clues_found.add("festival")
                    found_this_turn = True
                else: already_known = True

            elif any(kw in prompt_lower for kw in ["why", "reason", "autonomy", "compress"]):
                if "reason" not in st.session_state.clues_found:
                    reply = CLUE_DATA["reason"]["text"]
                    reveal_images.append(CLUE_DATA["reason"]["img"])
                    st.session_state.clues_found.add("reason")
                    found_this_turn = True
                else: already_known = True

            elif any(kw in prompt_lower for kw in ["strike", "boycott", "class", "empty"]):
                if "strike" not in st.session_state.clues_found:
                    reply = CLUE_DATA["strike"]["text"]
                    reveal_images.append(CLUE_DATA["strike"]["img"])
                    st.session_state.clues_found.add("strike")
                    found_this_turn = True
                else: already_known = True

            elif any(kw in prompt_lower for kw in ["president", "negotiate", "leader"]):
                if "negotiate" not in st.session_state.clues_found:
                    reply = CLUE_DATA["negotiate"]["text"]
                    reveal_images.append(CLUE_DATA["negotiate"]["img"])
                    st.session_state.clues_found.add("negotiate")
                    found_this_turn = True
                else: already_known = True

            elif any(kw in prompt_lower for kw in ["timeline", "date", "record"]):
                if "record" not in st.session_state.clues_found:
                    reply = CLUE_DATA["record"]["text"]
                    reveal_images.append(CLUE_DATA["record"]["img"])
                    st.session_state.clues_found.add("record")
                    found_this_turn = True
                else: already_known = True

            # Logic branches
            if already_known and not found_this_turn:
                reply = "[SYSTEM HINT: Data fragment already decrypted. Please pivot your investigation to new keywords.]"
                
            elif not found_this_turn:
                st.session_state.fail_count += 1
                if st.session_state.fail_count >= 15:
                    missing = [k for k in CLUE_DATA.keys() if k not in st.session_state.clues_found]
                    if missing:
                        forced = missing[0]
                        st.session_state.clues_found.add(forced)
                        st.session_state.fail_count = 0
                        reply = "Oreki, we've been stuck for a while. But a new memory just forced its way into my mind... " + CLUE_DATA[forced]["text"]
                        reveal_images.append(CLUE_DATA[forced]["img"])
                        found_this_turn = True
                else:
                    vec = torch.tensor([text_to_vector(prompt)], dtype=torch.float32)
                    with torch.no_grad():
                        ml_result = torch.argmax(model(vec)).item() 
                    if ml_result == 1:
                        reply = "Oreki, your reasoning is on the right track, but I still can't piece the fragments together in my head..."
                    else:
                        reply = "[SYSTEM LOG: Logic mismatch. The current deduction deviates from historical records.]"

            if found_this_turn and 0 < st.session_state.fail_count < 15:
                st.session_state.fail_count = 0

            if len(st.session_state.clues_found) == 1 and not st.session_state.clues_shown:
                reply += "\n\nWait... Oreki, your deduction just triggered a deeper memory. I remember writing down these five specific points back then. This must be the key to everything!"
                reveal_images.append("clues.png")
                st.session_state.clues_shown = True

            if len(st.session_state.clues_found) >= 6:
                reply += "\n\n**[SYSTEM DECRYPTED: TRUTH UNLOCKED]**\n"
                reply += "Oreki, with all these pieces of evidence coming up, I remember everything now...\n\n"
                reply += "My uncle went to negotiate as the president, winning a five-day festival for the whole school. But the price was him becoming the sole scapegoat. The glory on the stage was an illusion; his expulsion a week later was his true ending. That 'I scream' was his most desperate cry left in history. Thank you for staying with me to the end."
                st.session_state.game_phase = "ending"

            # Render output with typing effect & play message SFX
            with st.chat_message("assistant", avatar=get_avatar("assistant")):
                play_message_sfx()
                message_placeholder = st.empty()
                full_response = ""
                for chunk in reply:
                    full_response += chunk
                    message_placeholder.markdown(full_response + "▌")
                    time.sleep(0.04)
                message_placeholder.markdown(full_response)
                
                for img_path in reveal_images:
                    if os.path.exists(img_path):
                        st.image(img_path)

            st.session_state.messages.append({"role": "assistant", "content": full_response, "images": reveal_images})
            
            if st.session_state.game_phase == "ending":
                time.sleep(1)
                st.rerun()