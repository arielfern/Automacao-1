import pyautogui as pa
import time
import pyperclip
pa.PAUSE = 1


pa.press('win')
pa.write('Firefox')
pa.press('ENTER')
pa.write("youtube.com")
pa.press('ENTER')
time.sleep(4)
pa.click(x=384, y=112)
pyperclip.copy("Legião Urbana")
pa.hotkey('ctrl', 'v')
pa.press('ENTER')


