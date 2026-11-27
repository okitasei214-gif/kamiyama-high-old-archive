# Week 2: Establishing the Narrative Core and Initial Prototyping

## Research and Challenges
To understand the mechanics better, I conducted some research and played several indie puzzle games on platforms like Steam and Red Note. However, I soon realised a major issue: many self-written puzzle stories have logical loopholes and cannot withstand rigorous deduction. 

![8d44d73e41884fcbcb1e3bf448d08ce](https://git.arts.ac.uk/user-attachments/assets/6c25ad6c-8b3b-497f-a220-8cc627df81cc)
<sub>The story of the turtle soup game I collected.</sub>  

For my project, if the core story lacks logical rigour, the machine learning model's judgement rules will be chaotic, and the overall player experience will easily collapse.


## The Solution: Finding a Solid Foundation
To ensure a rigorous narrative, I decided to adapt a story from one of my favourite school mystery anime, *Hyouka*. Specifically, I chose the "Jun Sekitani Incident" (a 45-year-old mystery of the Classics Club). 

This choice offers several benefits:
1. It provides a perfectly structured plot with strong logical foundations. The original story perfectly links scattered clues.
2. It carries a deep emotional weight, making it highly suitable for an interactive narrative. The story revolves around a student being forced to act as a "scapegoat" and his silent cry of despair.
3. It aligns perfectly with my personal interests.
![image](https://git.arts.ac.uk/user-attachments/assets/815dbd03-4fc9-43a6-9027-d7ccdc07ace6)
<sub>Image of the anime *Hyouka*.</sub>    

The preliminary interaction design is now set: the player acts as the investigator, asking questions to an NPC. The system will evaluate the inputs and guide the player to uncover the truth step by step.


## Initial Code and The PyTorch Model
To meet the technical requirements of this module, I constructed a lightweight neural network named ChitaBrain with PyTorch. The model is designed to receive text inputs from players and conduct fuzzy classification, judging how close their reasoning deductions are to the truth. I then integrated the model with Streamlit to build an interactive web interface.    

![屏幕截图 2026-06-16 132129](https://git.arts.ac.uk/user-attachments/assets/1da746cc-bf78-4cc0-9bc6-8b622a304435)
<sub>Image of the initial system.</sub>    

![屏幕截图 2026-06-16 123615](https://git.arts.ac.uk/user-attachments/assets/dd1e8587-04c9-49c5-8273-d9613b6ba505)
<sub>The original code contained Chinese characters (to make it easier to write).</sub>    

```python
# Initial draft of the neural network model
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


