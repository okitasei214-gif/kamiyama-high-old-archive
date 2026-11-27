# Week 4: Visual Assets Integration and Logic Refinement

## Preparing Visual Evidence and Debugging
To make the interactive narrative more immersive, I spent time collecting and editing key frames from the anime to serve as visual clues. And I draw the character avatars by myself (Chitanda and Oreki). 
![58b95fc3926c4a8b96c833141d86ec2](../assets/83d5a492-fc67-4c2f-b53c-da3ace079e08.jpg)
<sub>Drawing Player and NPC Portraits in Procreate.</sub>  

  
![91ecfdc4fb95d7b594307eab2f687da](../assets/351c027e-f252-4eac-b603-cc4d524265a7.jpg)
![f33e69587f20e8adcf14ea7c908a546](../assets/be9ec3fc-4d5f-495a-b9b2-d1dc0a894035.jpg)
<sub>Screenshots from the anime as clues.</sub>  

However, when integrating these images into the Streamlit code, I encountered a frustrating bug: the code kept throwing an error saying it couldn't find the images. After some debugging, I realised it was a classic Windows issue where file extensions were hidden. A file appeared as `crying.png` but was actually `crying.png.png`. 

![屏幕截图 2026-06-16 175435](../assets/96ebf37f-91c9-4d17-9acb-473d523f333d.png)
<sub>Image Display Bug on the Website.</sub>  

Once I changed the filename of the image, the website returned to normal.
![屏幕截图 2026-06-16 201256](../assets/a5cead82-8aed-4330-9061-f20ea2cfc35a.png)
<sub>The website after the image bug was fixed.</sub>  
