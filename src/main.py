import flet as ft
import time
import random
from collections import Counter

class DeepHatApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.history = []
        self.page.title = "DeepHat Bingo Analyzer"
        self.page.bgcolor = ft.colors.BLACK
        self.page.padding = 10
        
        # UI Components
        self.txt_input = ft.TextField(label="Enter Number (0-9)", width=150, text_size=14)
        self.btn_add = ft.ElevatedButton("Add", on_click=self.add_number)
        self.btn_remove = ft.ElevatedButton("Remove Last", on_click=self.remove_last)
        self.btn_clear = ft.ElevatedButton("Clear", on_click=self.clear_history)
        self.btn_predict = ft.ElevatedButton("PREDICT FIX", on_click=self.predict, style=ft.ButtonStyle(bgcolor=ft.colors.GREEN))
        
        self.txt_history = ft.Text("History: Empty", color=ft.colors.WHITE, size=14)
        self.txt_stats = ft.Text("Stats: -", color=ft.colors.WHITE, size=14)
        self.txt_result = ft.Text("Result: -", color=ft.colors.YELLOW, size=16, weight=ft.FontWeight.BOLD)
        
        # Layout
        self.page.add(
            ft.Column(
                [
                    ft.Text("DEEPHAT BINGO ANALYZER", size=20, weight=ft.FontWeight.BOLD, color=ft.colors.CYAN),
                    ft.Row([self.txt_input, self.btn_add, self.btn_remove]),
                    ft.Row([self.btn_clear, self.btn_predict]),
                    self.txt_history,
                    self.txt_stats,
                    self.txt_result
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10
            )
        )

    def add_number(self, e):
        try:
            num = int(self.txt_input.value)
            if 0 <= num <= 9:
                self.history.append(num)
                if len(self.history) > 10:
                    self.history.pop(0)
                self.txt_input.value = ""
                self.update_ui()
        except:
            self.txt_result.value = "Invalid Input"
            self.page.update()

    def remove_last(self, e):
        if self.history:
            self.history.pop()
            self.update_ui()

    def clear_history(self, e):
        self.history = []
        self.update_ui()

    def predict(self, e):
        current_ts = int(time.time())
        pred_ts = current_ts % 10
        rng = random.Random(current_ts)
        pred_mt = rng.randint(0, 9)
        
        small = sum(1 for x in self.history if x < 5)
        big = len(self.history) - small
        pred_due = random.choice([5, 6, 7, 8, 9]) if small > big else random.choice([0, 1, 2, 3, 4])
        
        predictions = [pred_ts, pred_mt, pred_due]
        counts = Counter(predictions)
        primary = counts.most_common(1)[0][0]
        
        self.txt_result.value = f"FIX: {primary} (Conf: {counts[primary]}/3)"
        self.page.update()

    def update_ui(self):
        self.txt_history.value = f"History: {self.history}"
        small = sum(1 for x in self.history if x < 5)
        self.txt_stats.value = f"Small: {small}, Big: {len(self.history)-small}"
        self.page.update()

# Run the app
DeepHatApp
