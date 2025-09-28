import pyautogui
import pyperclip
import time
from openai import OpenAI
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def is_last_message_from_sender(chat_log, sender_name="Rohan Das"):
    # Split the chat log into individual messages
    messages = chat_log.strip().split("/2024] ")[-1]
    if sender_name in messages:
        return True 
    return False

# 1. Click on the brave icon
pyautogui.click(1878, 880)
time.sleep(1)  # wait a bit

while True:
  # Small delay to give you time to switch to the right window
  time.sleep(3)



  # 2. Drag to select text
  pyautogui.moveTo(1974, 165)
  pyautogui.dragTo(2901, 776, duration=1, button='left')
  time.sleep(1)

  # 3. Copy selected text (Ctrl + C)
  pyautogui.hotkey('ctrl', 'c')
  time.sleep(0.5)
  pyautogui.click(2409, 222)

  # 4. Get text from clipboard
  text = pyperclip.paste()

  print("Copied text:", text)
  # Print the copie text to veri 

  if is_last_message_from_sender(text):
     

    completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
      {"role": "system", "content": "You are a person named noxx who speaks hindi as well as english. he is form India an is a coe . you analyze chat history an respon like noxx."},
      {"role": "user", "content": text}
    ]
    )

    response = (completion.choices[0].message.content)
    pyperclip.copy(response)



    # 5. Click at target position
    pyautogui.click(2892, 822)
    time.sleep(0.5)

    # 6. Paste text
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)

    # 7. Press Enter
    pyautogui.press('enter')
