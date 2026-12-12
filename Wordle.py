import tkinter as tk
import random

guessnum = 0
def keyclick(letter_key):
  EntryBox.insert(tk.END, letter_key)
def getWord():
  guessedWord = EntryBox.get()
  global guessnum
  cnt = 0
  if guessedWord in wordlist:
    
    for kk in range(5):
      label = tk.Label(gm_frame , text=guessedWord[kk].upper(),
                       pady=5,
                      font=12,
                       borderwidth=1,
                       relief='solid')
      label.grid(row=guessnum, column=kk, sticky=tk.NSEW)
 
      if guessedWord[kk] in chosenWord:
        if guessedWord[kk] == chosenWord[kk]:
          label.config(bg='green')
          label.config(fg='white')
        else:
          label.config(bg='gold')
          label.config(fg='white')
          print('kk = ', kk, ' yellow found ', 'cnt =', cnt)
          if cnt < guessedWord.count(guessedWord[kk]) - chosenWord.count(
              guessedWord[kk]):
            label.config(bg='grey')
            label.config(fg='white')
            cnt = cnt + 1

      else:
        label.config(bg='grey')
        label.config(fg='white')

  else:
    print('Invalid word, please enter again.')

  guessnum = guessnum + 1

print()


with open('Five_letterwords_new.txt') as file:
  words = file.read()

wordlist = words.split('\n')

chosenWord = random.choice(wordlist)


window = tk.Tk()
window.title("Wordle")
window.geometry("300x300")

gm_frame = tk.Frame(window , borderwidth = 1 ,relief = "raised")
gm_frame.grid(row = 0, column  = 1, columnspan = 1, pady = 5 , sticky = tk.NSEW)



EntryBox = tk.Entry(gm_frame)
EntryBox.grid(row=99, column=0, columnspan=5)
GuessButton = tk.Button(gm_frame , text="Guess", command=getWord)
GuessButton.grid(row=100, column=0, columnspan=5)

kb_frame = tk.Frame(window , borderwidth = 1 ,relief = "raised")
kb_frame.grid(row = 3, column  = 1, columnspan = 1, pady = 5 , sticky = tk.NSEW)

letters = "abcdefghijklmnopqrstuvwxyz"
letter_labels = []
letters_done = [False]*26

for kk in range (26):
  r,c = divmod(kk,13)
  kb_btn = tk.Button(kb_frame, text = letters[kk].upper(),pady = 5 , padx = 5, borderwidth = 2,command = lambda x = kk:keyclick(letters[x]))

  kb_btn.grid(row = r , column = c , sticky = tk.NSEW)



tk.mainloop()











