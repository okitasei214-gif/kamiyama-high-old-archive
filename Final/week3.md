# Week 3: UI Reflections and Narrative Reconstruction

## Playtesting and Identifying Issues
After getting the Streamlit interface and the PyTorch model running, I conducted some early playtesting. I quickly realised two major problems:

1. **Lack of Design:** The default Streamlit UI -- a plain white background with standard chat bubbles -- was too simple. It felt like a data analysis tool rather than a ARG puzzle game.
2. **High Cognitive Barrier:** If a player has never watched *Hyouka*, they would feel completely confused facing an empty chat box. They wouldn't know what to ask or where to start. 

![屏幕截图 2026-06-16 133508](https://git.arts.ac.uk/user-attachments/assets/3f54c5ce-a439-4dcd-879f-a52254bb6835)
<sub>The initial UI lacked atmosphere and clear guidance for new players.</sub>

## Reconstructing the Story Background
To solve the immersion issue and provide a better onboarding experience, I decided to redesign the narrative framework. Without altering the original story, I added a new setting. 

The new background is set in the year 2045:
> *You are a freshman joining the Kamiyama High Classics Club. You find a dusty USB drive labeled "Eru Chitanda - Digital Consciousness". Plugging it into your computer, a retro terminal pops up, and a trapped consciousness asks for your help to uncover a 45-year-old secret...*

This framing gives the player a clear role-playing identity and a motivation to investigate the mystery.  

![image](https://git.arts.ac.uk/user-attachments/assets/31230fb1-d820-4f05-b85f-70cd47d62cd9)
<sub>The initial UI lacked atmosphere and clear guidance for new players.</sub>

## Designing the Evidence Board
To help players who are unfamiliar with the story, I created a fixed sidebar in the Streamlit layout to act as an Old Archive. 

This sidebar displays five surface-level clues right from the start (e.g., the uncle was the club president, the student movement, the expulsion). By visualizing these initial clues, players can immediately start asking targeted questions, such as "Why was he expelled?" or "What happened during the movement?". This significantly lowers the barrier to entry and improves the "Flow" of the game.  

However, I’m sorry to say that in the early stages, I wrote my code in Chinese, and the terminal interface was designed in Chinese to make it easier for me to write the code. The final output will definitely be in English. 

![屏幕截图 2026-06-16 140802](https://git.arts.ac.uk/user-attachments/assets/8bb5dd42-0852-45da-b435-13fd12845f3d)
<sub>The updated terminal interface with the background story and the Evidence Board sidebar.</sub>

---
**AI Usage for this stage:**
This week, I used Google Gemini to help me generate the initial conceptual sketch.
Here is the Link: https://gemini.google.com/share/ed4426f77abf
