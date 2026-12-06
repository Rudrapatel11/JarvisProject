#Importing the tkinter library
from tkinter import *
import tkinter as tk
# from Jarvis import program
from PIL import Image, ImageTk
import threading

splash_win1= Tk()

height = int(splash_win1.winfo_screenheight())
width = int(splash_win1.winfo_screenwidth())
print (height, width)

splash_win1.title("Splash Screen Example")
splash_win1.geometry(f"{int(height/2)}x{int(width/2)}+310+150")
splash_win1.overrideredirect(True)

gif_frames = []
frame_delay = 0
def ready_gif():
    global frame_delay

    gif_file = Image.open('assets/program_load.gif')
    
    for r in range(0, gif_file.n_frames):
        gif_file.seek(r)
        gif_frames.append(gif_file.copy())
    frame_delay = gif_file.info['duration']
    play_gif()

frame_count = -1

def play_gif():
    global frame_count,current_frame

    if frame_count >= len(gif_frames) - 1:
        frame_count = -1

    else:

        frame_count += 1
        current_frame = ImageTk.PhotoImage(gif_frames[frame_count])
        gif_lb.config(image=current_frame)

        splash_win1.after(frame_delay, play_gif)

gif_lb = tk.Label(splash_win1)
gif_lb.pack(fill=tk.BOTH)

threading.Thread(target = ready_gif).start()

def splashWin2():
   global splash_win2
   splash_win1.destroy()
   splash_win2= Tk()
   splash_win2.title("Splash Screen Example")
   splash_win2.geometry("640x480+960+480")
   splash_win2.overrideredirect(True)
   gif_frames2 = []
   #frame_delay2 = 0
   def ready_gif2():
      global frame_delay2

      gif_file2 = Image.open('assets/loading_1.gif')
    
      for r in range(0, gif_file2.n_frames):
         gif_file2.seek(r)
         gif_frames2.append(gif_file2.copy())
      frame_delay2 = gif_file2.info['duration']
      print(frame_delay2)
      play_gif2()

   #global frame_count2
   # frame_count2 = -1

   def play_gif2():
      
      global current_frame2, frame_count

      if frame_count >= len(gif_frames2) - 1:
         frame_count = -1

      else:

         frame_count += 1
         current_frame2 = ImageTk.PhotoImage(gif_frames2[frame_count])
         gif_lb2.config(image=current_frame2)

         splash_win2.after(160, play_gif2)

   gif_lb2 = tk.Label(splash_win2)
   gif_lb2.pack(fill=tk.BOTH)

   # threading.Thread(target = ready_gif2).start()
   ready_gif2()
   splash_win2.after(2000, splashWin3)
   
def splashWin3():
   global splash_win3
   splash_win2.destroy()
   splash_win3= Tk()
   splash_win3.title("Splash Screen Example")
   splash_win3.geometry("400x225+1080+607")
   splash_win3.overrideredirect(True)
   gif_frames3 = []
   #frame_delay2 = 0
   def ready_gif3():
      global frame_delay3

      gif_file3 = Image.open('assets/initial.gif')
    
      for r in range(0, gif_file3.n_frames):
         gif_file3.seek(r)
         gif_frames3.append(gif_file3.copy())
      frame_delay3 = gif_file3.info['duration']
      print(frame_delay3)
      play_gif3()

   #global frame_count2 
   # frame_count2 = -1

   def play_gif3():
      
      global current_frame3, frame_count

      if frame_count >= len(gif_frames3) - 1:
         frame_count = -1

      else:

         frame_count += 1
         current_frame3 = ImageTk.PhotoImage(gif_frames3[frame_count])
         gif_lb3.config(image=current_frame3)

         splash_win3.after(70, play_gif3)

   gif_lb3 = tk.Label(splash_win3)
   gif_lb3.pack(fill=tk.BOTH)

   # threading.Thread(target = ready_gif2).start()
   ready_gif3()
   splash_win3.after(8000, splashWin4)

def splashWin4():
   global splash_win4
   splash_win3.destroy()
   splash_win4= Tk()
   splash_win4.title("Splash Screen Example")
   splash_win4.geometry("220x165+1170+637")
   splash_win4.overrideredirect(True)
   gif_frames4 = []
   #frame_delay2 = 0
   def ready_gif4():
      global frame_delay4

      gif_file4 = Image.open('assets/Code_Template.gif')
    
      for r in range(0, gif_file4.n_frames):
         gif_file4.seek(r)
         gif_frames4.append(gif_file4.copy())
      frame_delay4 = gif_file4.info['duration']
      print(frame_delay4)
      play_gif4()

   #global frame_count2
   # frame_count2 = -1

   def play_gif4():
      
      global current_frame4, frame_count

      if frame_count >= len(gif_frames4) - 1:
         frame_count = -1

      else:

         frame_count += 1
         current_frame4 = ImageTk.PhotoImage(gif_frames4[frame_count])
         gif_lb4.config(image=current_frame4)

         splash_win4.after(250, play_gif4)

   gif_lb4 = tk.Label(splash_win4)
   gif_lb4.pack(fill=tk.BOTH)

   # threading.Thread(target = ready_gif2).start()
   ready_gif4()
   splash_win4.after(6000, splashWin5)
   

def splashWin5():
   global splash_win5
   splash_win4.destroy() 
   splash_win5= Tk()
   splash_win5.title("Splash Screen Example")
   splash_win5.geometry("333x222+1113+609")
   splash_win5.overrideredirect(True)
   gif_frames5 = []
   #frame_delay2 = 0
   def ready_gif5():
      global frame_delay5

      gif_file5 = Image.open('assets/medium.gif')
    
      for r in range(0, gif_file5.n_frames):
         gif_file5.seek(r)
         gif_frames5.append(gif_file5.copy())
      frame_delay5 = gif_file5.info['duration']
      print(frame_delay5)
      play_gif5()

   #global frame_count2
   # frame_count2 = -1

   def play_gif5():
      
      global current_frame5, frame_count

      if frame_count >= len(gif_frames5) - 1:
         frame_count = -1

      else:

         frame_count += 1
         current_frame5 = ImageTk.PhotoImage(gif_frames5[frame_count])
         gif_lb5.config(image=current_frame5)

         splash_win5.after(140, play_gif5)

   gif_lb5 = tk.Label(splash_win5)
   gif_lb5.pack(fill=tk.BOTH)

   # threading.Thread(target = ready_gif2).start()
   ready_gif5()
   splash_win5.after(5000, mainWin)


def mainWin():
   splash_win5.destroy()
   main= Tk()
   main.title("J.A.R.V.I.S - Assistant")
   main.geometry("1280x720")
   main.state('zoomed')
   main_label= Label(main, text= "Main", fg= "red",
   font= ('Times New Roman', 40)).pack(pady=20)
   # program()


splash_win1.after(7000, splashWin2)

mainloop()