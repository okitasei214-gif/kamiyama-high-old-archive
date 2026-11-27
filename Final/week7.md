# Week 7: Audio-Visual Polish and Immersive Atmosphere

## Adding Sound Effects
To further improve the immersion, I decided to add audio elements. I implemented a beeping sound effect that plays whenever Chitanda sends a message, similar to a Message notification. I also added a mechanical clicking sound that triggers whenever the player clicks any button on the webpage. 

## Adding Background Music
Music plays a huge role in setting the mood. I added two original tracks from the anime:
1. **Investigation Phase:** When the user enters the webpage, a suspenseful, puzzle-solving BGM plays in the background.
2. **Truth Unlocked Phase:** Once the player reaches the ending, the music seamlessly transitions to a melancholic and slightly sad BGM. This reflects the tragedy of the uncle being expelled after becoming the scapegoat.
![image](https://git.arts.ac.uk/user-attachments/assets/1d3a4147-86e2-4605-b50d-551cef8d039f)
<sub>The *Hyouko* Soundtrack.</sub>

Because Streamlit does not natively support continuous background audio, I had to inject JavaScript directly into the webpage to control the audio playback and ensure the music doesn't restart every time the player sends a message.

---
**AI Usage for this stage:**
I used Gemini to generate the JavaScript code that could take over the browser's audio controller, allowing for continuous BGM and sound effects.
![b092176271c4b0b8f2b1a810b82894a](https://git.arts.ac.uk/user-attachments/assets/e6101b9a-83e7-4bea-88ae-402693e70b1b)
![1853ffbf789f1a97a0d3d20bf417d0b](https://git.arts.ac.uk/user-attachments/assets/3e0bbec0-67f3-459b-946b-98363f6d1c73)
<sub>My Process for Using AI Tools</sub>

