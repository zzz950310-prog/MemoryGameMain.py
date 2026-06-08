# Author: S1141400, James Chen
import tkinter as tk
from tkinter import messagebox
import random
import time
# 這裡成功引入你剛剛寫好的 card.py 裡面的 Card 類別
from card import Card

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("記憶力遊戲")
        
        self.values = list(range(1, 9)) * 2
        random.shuffle(self.values)
        
        self.cards = []
        self.flipped_cards = []
        self.start_time = time.time()
        
        self.create_widgets()

    def create_widgets(self):
        for i in range(4):
            for j in range(4):
                val = self.values[i * 4 + j]
                card = Card(self.root, value=val, game=self)
                card.grid(row=i, column=j, padx=5, pady=5)
                self.cards.append(card)

    def flip_card(self, card):
        if card.is_flipped or card.is_matched or len(self.flipped_cards) >= 2:
            return

        card.config(text=str(card.value), bg="white")
        card.is_flipped = True
        self.flipped_cards.append(card)

        if len(self.flipped_cards) == 2:
            self.root.after(500, self.check_match)

    def check_match(self):
        card1, card2 = self.flipped_cards
        if card1.value == card2.value:
            card1.is_matched = True
            card2.is_matched = True
            card1.config(bg="lightgreen")
            card2.config(bg="lightgreen")
        else:
            card1.config(text="?", bg="lightgray")
            card2.config(text="?", bg="lightgray")
            card1.is_flipped = False
            card2.is_flipped = False
            
        self.flipped_cards = []
        self.check_game_over()

    def check_game_over(self):
        if all(card.is_matched for card in self.cards):
            elapsed_time = round(time.time() - self.start_time, 1)
            messagebox.showinfo("恭喜通關！", f"你成功配對了所有卡片！\n總共耗時：{elapsed_time} 秒")

if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()