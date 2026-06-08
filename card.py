import tkinter as tk

# ######################################
# Card 類別
# 繼承 Button
# ######################################
class Card(tk.Button):
    def __init__(self, master, value, game, **kwargs):
        super().__init__(
            master,
            width=8,
            height=4,
            font=("Arial", 16),
            command=self.click_card,
            **kwargs
        )
        self.master = master
        self.value = value
        self.game = game
        self.is_flipped = False
        self.is_matched = False
        self.config(text="?", bg="lightgray")

    def click_card(self):
        # 呼叫主遊戲的翻牌邏輯
        if hasattr(self.game, 'flip_card'):
            self.game.flip_card(self)