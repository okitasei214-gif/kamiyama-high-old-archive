# Week 5: English Localisation and Logic Refinement

## Localisation and UI Tweaks
After confirming the general framework, I translated the code, UI elements, and system prompts into English.   
During testing, I noticed that the default chat interface aligned all messages to the left. It was hard to tell the difference between the user and the NPC. To solve this, I injected some custom CSS to move the player's avatar and messages to the right side, making it look like a real messaging app.  
![屏幕截图 2026-06-16 204612](https://git.arts.ac.uk/user-attachments/assets/c6a5185a-885d-483e-a64c-a035880e6589)
<sub>Screenshot of the new UI.</sub>

## Refining the Deduction Logic
I also made a crucial adjustment to the clue-unlocking logic. Initially, players only had five surface-level clues in the Known Clues sidebar. It was very difficult for them to know what to ask next.

To improve the game flow, I added a **First Breakthrough reward**. Now, as long as the player correctly guesses **just one** derived clue based on the initial information, the system will not only show that image of the specific evidence but also reward them with a new image: a handwritten note containing five deeper clues. This helps players who might feel lost and gives them a clear direction to continue their reasoning.  

## Match information to each clue
![d5b8ffe339f4bbcb2b201211bbf6b6f](https://git.arts.ac.uk/user-attachments/assets/f17467a7-78ef-480b-9c11-cdf12ee4e4f5)
<sub>The Clue Chart -- Each anime screenshot corresponds to a specific clue.</sub>

---
**AI Usage for this stage:**
I used Google Gemini to help me generate the Clue Chart.
Here is the Link: https://gemini.google.com/share/7e6f8f2cf524
