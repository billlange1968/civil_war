import random
import tkinter as tk
from tkinter import ttk, messagebox


class CivilWarGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Civil War - Retro Strategy")
        self.root.geometry("980x720")
        self.root.minsize(920, 680)

        self.max_turns = 8
        self.turn = 1
        self.player_side = tk.StringVar(value="Union")

        self.style_ui()
        self.build_ui()
        self.new_game()

    def style_ui(self):
        self.root.configure(bg="#d9d2c3")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TLabel", background="#d9d2c3", foreground="#1f1f1f")
        style.configure("Header.TLabel", font=("Georgia", 18, "bold"))
        style.configure("Sub.TLabel", font=("Georgia", 11, "bold"))
        style.configure("TButton", font=("Arial", 10, "bold"))

    def build_ui(self):
        top = tk.Frame(self.root, bg="#d9d2c3")
        top.pack(fill="x", padx=12, pady=10)

        ttk.Label(top, text="Civil War", style="Header.TLabel").pack(side="left")
        ttk.Label(
            top,
            text="Allocate troops and supplies. Win key campaigns.",
            style="Sub.TLabel"
        ).pack(side="left", padx=16)

        main = tk.Frame(self.root, bg="#d9d2c3")
        main.pack(fill="both", expand=True, padx=12, pady=8)

        left = tk.Frame(main, bg="#d9d2c3")
        left.pack(side="left", fill="y", padx=(0, 12))

        right = tk.Frame(main, bg="#d9d2c3")
        right.pack(side="left", fill="both", expand=True)

        self.build_left_panel(left)
        self.build_right_panel(right)

    def build_left_panel(self, parent):
        game_box = tk.LabelFrame(
            parent, text="Game Setup", bg="#e9e2d3", padx=10, pady=10, font=("Arial", 10, "bold")
        )
        game_box.pack(fill="x", pady=(0, 12))

        tk.Label(game_box, text="Choose Side:", bg="#e9e2d3", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(game_box, text="Union", variable=self.player_side, value="Union").grid(row=1, column=0, sticky="w")
        ttk.Radiobutton(game_box, text="Confederacy", variable=self.player_side, value="Confederacy").grid(row=2, column=0, sticky="w")

        ttk.Button(game_box, text="New Game", command=self.new_game).grid(row=3, column=0, sticky="ew", pady=(10, 0))

        alloc_box = tk.LabelFrame(
            parent, text="Turn Allocation", bg="#e9e2d3", padx=10, pady=10, font=("Arial", 10, "bold")
        )
        alloc_box.pack(fill="x", pady=(0, 12))

        self.troops_var = tk.IntVar(value=40)
        self.food_var = tk.IntVar(value=30)
        self.ammo_var = tk.IntVar(value=20)
        self.money_var = tk.IntVar(value=10)

        self.add_slider(alloc_box, "Troops %", self.troops_var, 0)
        self.add_slider(alloc_box, "Food %", self.food_var, 1)
        self.add_slider(alloc_box, "Ammo %", self.ammo_var, 2)
        self.add_slider(alloc_box, "Money %", self.money_var, 3)

        self.total_label = tk.Label(
            alloc_box,
            text="Total Allocation: 100%",
            bg="#e9e2d3",
            fg="#333333",
            font=("Arial", 10, "bold")
        )
        self.total_label.grid(row=4, column=0, columnspan=2, sticky="w", pady=(10, 6))

        ttk.Button(alloc_box, text="Auto Balance", command=self.auto_balance).grid(row=5, column=0, sticky="ew", pady=(6, 0))
        ttk.Button(alloc_box, text="Commit Turn", command=self.commit_turn).grid(row=5, column=1, sticky="ew", padx=(8, 0), pady=(6, 0))

        stats_box = tk.LabelFrame(
            parent, text="Campaign Status", bg="#e9e2d3", padx=10, pady=10, font=("Arial", 10, "bold")
        )
        stats_box.pack(fill="x")

        self.status_text = tk.Text(
            stats_box,
            width=32,
            height=18,
            wrap="word",
            font=("Courier New", 10),
            bg="#f7f2e7",
            fg="#222222"
        )
        self.status_text.pack(fill="both", expand=True)

    def add_slider(self, parent, label, variable, row):
        tk.Label(parent, text=label, bg="#e9e2d3", font=("Arial", 10, "bold")).grid(row=row, column=0, sticky="w")
        scale = tk.Scale(
            parent,
            from_=0,
            to=100,
            orient="horizontal",
            variable=variable,
            resolution=1,
            command=lambda _=None: self.update_total_label(),
            bg="#e9e2d3",
            highlightthickness=0,
            length=220
        )
        scale.grid(row=row, column=1, sticky="ew", padx=(8, 0))

    def build_right_panel(self, parent):
        top_row = tk.Frame(parent, bg="#d9d2c3")
        top_row.pack(fill="x")

        summary_box = tk.LabelFrame(
            top_row, text="Summary", bg="#e9e2d3", padx=10, pady=10, font=("Arial", 10, "bold")
        )
        summary_box.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.summary_text = tk.Text(
            summary_box,
            height=10,
            wrap="word",
            font=("Courier New", 10),
            bg="#f7f2e7",
            fg="#222222"
        )
        self.summary_text.pack(fill="both", expand=True)

        map_box = tk.LabelFrame(
            top_row, text="Campaign Map", bg="#e9e2d3", padx=10, pady=10, font=("Arial", 10, "bold")
        )
        map_box.pack(side="left", fill="both", expand=True)

        self.map_canvas = tk.Canvas(
            map_box,
            width=360,
            height=240,
            bg="#efe8d8",
            highlightthickness=1,
            highlightbackground="#7f6f5a"
        )
        self.map_canvas.pack(fill="both", expand=True)

        bottom_box = tk.LabelFrame(
            parent, text="Battle Report", bg="#e9e2d3", padx=10, pady=10, font=("Arial", 10, "bold")
        )
        bottom_box.pack(fill="both", expand=True, pady=(12, 0))

        self.report_text = tk.Text(
            bottom_box,
            wrap="word",
            font=("Courier New", 11),
            bg="#f7f2e7",
            fg="#222222"
        )
        self.report_text.pack(fill="both", expand=True)

    def new_game(self):
        self.turn = 1
        self.player_name = self.player_side.get()
        self.enemy_name = "Confederacy" if self.player_name == "Union" else "Union"

        # Campaign resources
        self.player_resources = {
            "troops": 90000 if self.player_name == "Union" else 70000,
            "food": 100,
            "ammo": 100,
            "money": 100,
            "morale": 55,
            "victory_points": 0,
        }

        self.enemy_resources = {
            "troops": 78000 if self.player_name == "Union" else 92000,
            "food": 100,
            "ammo": 100,
            "money": 100,
            "morale": 55,
            "victory_points": 0,
        }

        self.battles = [
            "Bull Run",
            "Shiloh",
            "Antietam",
            "Fredericksburg",
            "Chancellorsville",
            "Gettysburg",
            "Chattanooga",
            "Appomattox Campaign",
        ]

        self.control = {
            "Washington": "Union",
            "Richmond": "Confederacy",
            "Tennessee": "Contested",
            "Mississippi": "Contested",
            "Pennsylvania": "Union",
            "Virginia": "Contested",
        }

        self.report_text.delete("1.0", "end")
        self.summary_text.delete("1.0", "end")
        self.status_text.delete("1.0", "end")

        self.troops_var.set(40)
        self.food_var.set(30)
        self.ammo_var.set(20)
        self.money_var.set(10)
        self.update_total_label()
        self.refresh_all()
        self.write_report("New campaign begun.\nChoose your strategy and commit the first turn.")

    def update_total_label(self):
        total = (
            self.troops_var.get()
            + self.food_var.get()
            + self.ammo_var.get()
            + self.money_var.get()
        )
        color = "#1e5d2b" if total == 100 else "#8b1e1e"
        self.total_label.config(text=f"Total Allocation: {total}%", fg=color)

    def auto_balance(self):
        self.troops_var.set(35)
        self.food_var.set(25)
        self.ammo_var.set(25)
        self.money_var.set(15)
        self.update_total_label()

    def commit_turn(self):
        if self.turn > self.max_turns:
            return

        total = (
            self.troops_var.get()
            + self.food_var.get()
            + self.ammo_var.get()
            + self.money_var.get()
        )
        if total != 100:
            messagebox.showerror("Allocation Error", "Your four allocations must total exactly 100%.")
            return

        battle_name = self.battles[self.turn - 1]

        player_plan = {
            "troops": self.troops_var.get(),
            "food": self.food_var.get(),
            "ammo": self.ammo_var.get(),
            "money": self.money_var.get(),
        }
        enemy_plan = self.generate_enemy_plan()

        result = self.resolve_battle(battle_name, player_plan, enemy_plan)
        self.apply_battle_result(result)

        self.write_report(result["report"])
        self.turn += 1
        self.refresh_all()

        if self.turn > self.max_turns:
            self.end_game()

    def generate_enemy_plan(self):
        # Slightly different priorities by side and turn.
        weights = [30, 25, 25, 20]
        shift = random.choice([
            (10, -5, 0, -5),
            (0, 10, -5, -5),
            (0, -5, 10, -5),
            (-5, 0, -5, 10),
            (5, 5, -5, -5),
        ])
        plan = [max(5, weights[i] + shift[i]) for i in range(4)]

        total = sum(plan)
        normalized = [round(v * 100 / total) for v in plan]

        diff = 100 - sum(normalized)
        normalized[0] += diff

        return {
            "troops": normalized[0],
            "food": normalized[1],
            "ammo": normalized[2],
            "money": normalized[3],
        }

    def resolve_battle(self, battle_name, player_plan, enemy_plan):
        player_strength = self.compute_strength(self.player_resources, player_plan, is_player=True)
        enemy_strength = self.compute_strength(self.enemy_resources, enemy_plan, is_player=False)

        terrain_mod = random.randint(-8, 8)
        weather_mod = random.randint(-6, 6)
        luck_mod = random.randint(-10, 10)

        player_total = player_strength + terrain_mod + weather_mod + luck_mod
        enemy_total = enemy_strength + random.randint(-8, 8)

        margin = player_total - enemy_total

        if margin >= 18:
            outcome = "Major Victory"
            vp_gain = 3
            morale_change = 8
            territory_shift = 2
        elif margin >= 5:
            outcome = "Minor Victory"
            vp_gain = 2
            morale_change = 4
            territory_shift = 1
        elif margin > -5:
            outcome = "Draw"
            vp_gain = 1
            morale_change = 0
            territory_shift = 0
        elif margin > -18:
            outcome = "Minor Defeat"
            vp_gain = 0
            morale_change = -4
            territory_shift = -1
        else:
            outcome = "Major Defeat"
            vp_gain = 0
            morale_change = -8
            territory_shift = -2

        player_losses = self.estimate_losses(player_plan, margin, is_player=True)
        enemy_losses = self.estimate_losses(enemy_plan, -margin, is_player=False)

        report = (
            f"TURN {self.turn}: {battle_name}\n"
            f"----------------------------------------\n"
            f"Your plan: Troops {player_plan['troops']}% | Food {player_plan['food']}% | "
            f"Ammo {player_plan['ammo']}% | Money {player_plan['money']}%\n"
            f"Enemy plan: Troops {enemy_plan['troops']}% | Food {enemy_plan['food']}% | "
            f"Ammo {enemy_plan['ammo']}% | Money {enemy_plan['money']}%\n\n"
            f"Terrain effect: {terrain_mod:+}\n"
            f"Weather effect: {weather_mod:+}\n"
            f"Campaign luck:  {luck_mod:+}\n\n"
            f"Your battle score:  {player_total:.1f}\n"
            f"Enemy battle score: {enemy_total:.1f}\n\n"
            f"Outcome: {outcome}\n"
            f"Your losses:  {player_losses:,} troops\n"
            f"Enemy losses: {enemy_losses:,} troops\n"
        )

        return {
            "battle_name": battle_name,
            "outcome": outcome,
            "vp_gain": vp_gain,
            "morale_change": morale_change,
            "territory_shift": territory_shift,
            "player_losses": player_losses,
            "enemy_losses": enemy_losses,
            "report": report,
        }

    def compute_strength(self, resources, plan, is_player):
        troop_factor = plan["troops"] * 1.2
        food_factor = plan["food"] * 0.9
        ammo_factor = plan["ammo"] * 1.1
        money_factor = plan["money"] * 0.8

        army_size_factor = resources["troops"] / 4000
        morale_factor = resources["morale"] * 0.6

        supply_penalty = 0
        if resources["food"] < 35:
            supply_penalty -= 8
        if resources["ammo"] < 35:
            supply_penalty -= 10
        if resources["money"] < 25:
            supply_penalty -= 5

        side_bias = 3 if (is_player and self.player_name == "Union") else 0
        side_bias += 3 if ((not is_player) and self.enemy_name == "Union") else 0

        return (
            troop_factor
            + food_factor
            + ammo_factor
            + money_factor
            + army_size_factor
            + morale_factor
            + supply_penalty
            + side_bias
        )

    def estimate_losses(self, plan, margin, is_player):
        base = 2500 + random.randint(0, 2500)
        intensity = 1.0 + (plan["troops"] / 100)
        hardship = 1.0 - min(plan["food"], 40) / 100 + 0.4
        ammo_exposure = 1.0 - min(plan["ammo"], 40) / 120 + 0.3
        defeat_factor = 1.3 if margin < 0 else 0.9

        losses = int(base * intensity * hardship * ammo_exposure * defeat_factor)

        if is_player:
            losses = min(losses, max(1500, self.player_resources["troops"] // 4))
        else:
            losses = min(losses, max(1500, self.enemy_resources["troops"] // 4))
        return losses

    def apply_battle_result(self, result):
        self.player_resources["victory_points"] += result["vp_gain"]
        self.player_resources["morale"] = max(20, min(95, self.player_resources["morale"] + result["morale_change"]))
        self.enemy_resources["morale"] = max(20, min(95, self.enemy_resources["morale"] - result["morale_change"]))

        self.player_resources["troops"] = max(5000, self.player_resources["troops"] - result["player_losses"])
        self.enemy_resources["troops"] = max(5000, self.enemy_resources["troops"] - result["enemy_losses"])

        # Resource consumption
        self.consume_resources(self.player_resources, self.troops_var.get(), self.food_var.get(), self.ammo_var.get(), self.money_var.get())
        enemy_plan = self.generate_enemy_plan()
        self.consume_resources(self.enemy_resources, enemy_plan["troops"], enemy_plan["food"], enemy_plan["ammo"], enemy_plan["money"])

        self.shift_control(result["territory_shift"])

    def consume_resources(self, res, troop_alloc, food_alloc, ammo_alloc, money_alloc):
        res["food"] = max(0, res["food"] - max(6, troop_alloc // 6) + max(1, money_alloc // 10))
        res["ammo"] = max(0, res["ammo"] - max(5, troop_alloc // 7) + max(1, money_alloc // 12))
        res["money"] = max(0, res["money"] - 8 + max(0, money_alloc // 8))

        # Small replenishment from money allocation
        if money_alloc >= 20:
            res["food"] = min(100, res["food"] + 4)
            res["ammo"] = min(100, res["ammo"] + 4)

    def shift_control(self, amount):
        contested = [k for k, v in self.control.items() if v == "Contested"]
        enemy_held = [k for k, v in self.control.items() if v == self.enemy_name]
        player_held = [k for k, v in self.control.items() if v == self.player_name]

        if amount > 0:
            for _ in range(amount):
                if contested:
                    region = contested.pop(0)
                    self.control[region] = self.player_name
                elif enemy_held:
                    region = enemy_held.pop(0)
                    self.control[region] = "Contested"
        elif amount < 0:
            for _ in range(abs(amount)):
                if contested:
                    region = contested.pop(0)
                    self.control[region] = self.enemy_name
                elif player_held:
                    region = player_held.pop(0)
                    self.control[region] = "Contested"

    def refresh_all(self):
        self.refresh_status()
        self.refresh_summary()
        self.draw_map()

    def refresh_status(self):
        self.status_text.delete("1.0", "end")
        p = self.player_resources
        e = self.enemy_resources

        text = (
            f"Turn: {min(self.turn, self.max_turns)} / {self.max_turns}\n"
            f"Side: {self.player_name}\n"
            f"Enemy: {self.enemy_name}\n\n"
            f"YOUR FORCES\n"
            f"Troops: {p['troops']:,}\n"
            f"Food: {p['food']}\n"
            f"Ammo: {p['ammo']}\n"
            f"Money: {p['money']}\n"
            f"Morale: {p['morale']}\n"
            f"Victory Pts: {p['victory_points']}\n\n"
            f"ENEMY FORCES\n"
            f"Troops: {e['troops']:,}\n"
            f"Food: {e['food']}\n"
            f"Ammo: {e['ammo']}\n"
            f"Money: {e['money']}\n"
            f"Morale: {e['morale']}\n"
            f"Victory Pts: {e['victory_points']}\n"
        )
        self.status_text.insert("1.0", text)
        self.status_text.config(state="disabled")
        self.status_text.config(state="normal")

    def refresh_summary(self):
        self.summary_text.delete("1.0", "end")
        upcoming = self.battles[self.turn - 1] if self.turn <= self.max_turns else "Campaign Finished"

        regions = "\n".join(f"- {k}: {v}" for k, v in self.control.items())
        text = (
            f"Upcoming Battle:\n{upcoming}\n\n"
            f"Strategic Advice:\n"
            f"- Higher troops allocation improves raw combat strength.\n"
            f"- Food helps readiness and reduces hardship.\n"
            f"- Ammo improves battle efficiency.\n"
            f"- Money helps sustain the campaign.\n\n"
            f"Regional Control:\n{regions}\n"
        )
        self.summary_text.insert("1.0", text)

    def draw_map(self):
        self.map_canvas.delete("all")

        regions = {
            "Washington": (80, 50),
            "Richmond": (250, 70),
            "Virginia": (180, 110),
            "Tennessee": (160, 170),
            "Mississippi": (80, 190),
            "Pennsylvania": (180, 30),
        }

        self.map_canvas.create_rectangle(20, 20, 340, 220, fill="#efe8d8", outline="#8b7d6b", width=2)
        self.map_canvas.create_text(180, 18, text="Theater of War", font=("Georgia", 12, "bold"))

        connections = [
            ("Washington", "Virginia"),
            ("Richmond", "Virginia"),
            ("Virginia", "Pennsylvania"),
            ("Virginia", "Tennessee"),
            ("Tennessee", "Mississippi"),
        ]

        for a, b in connections:
            x1, y1 = regions[a]
            x2, y2 = regions[b]
            self.map_canvas.create_line(x1, y1, x2, y2, fill="#7f6f5a", width=2)

        for name, (x, y) in regions.items():
            owner = self.control[name]
            color = "#4f81bd" if owner == "Union" else "#c0504d" if owner == "Confederacy" else "#d8b11e"
            self.map_canvas.create_oval(x - 22, y - 16, x + 22, y + 16, fill=color, outline="black")
            self.map_canvas.create_text(x, y, text=name[:8], font=("Arial", 8, "bold"))

        self.map_canvas.create_text(90, 230, text="Blue = Union", fill="#4f81bd", font=("Arial", 9, "bold"))
        self.map_canvas.create_text(190, 230, text="Red = Confederacy", fill="#c0504d", font=("Arial", 9, "bold"))
        self.map_canvas.create_text(315, 230, text="Gold = Contested", fill="#9e7d00", font=("Arial", 9, "bold"))

    def write_report(self, text):
        self.report_text.insert("end", text + "\n\n")
        self.report_text.see("end")

    def end_game(self):
        player_score = (
            self.player_resources["victory_points"] * 10
            + self.player_resources["morale"]
            + self.player_resources["troops"] // 3000
        )
        enemy_score = (
            self.enemy_resources["victory_points"] * 10
            + self.enemy_resources["morale"]
            + self.enemy_resources["troops"] // 3000
        )

        player_regions = sum(1 for v in self.control.values() if v == self.player_name)
        enemy_regions = sum(1 for v in self.control.values() if v == self.enemy_name)

        player_score += player_regions * 8
        enemy_score += enemy_regions * 8

        if player_score > enemy_score:
            result = f"{self.player_name} wins the campaign."
        elif player_score < enemy_score:
            result = f"{self.enemy_name} wins the campaign."
        else:
            result = "The campaign ends in stalemate."

        summary = (
            f"Final Result\n"
            f"-------------------------\n"
            f"{result}\n\n"
            f"Your final score: {player_score}\n"
            f"Enemy final score: {enemy_score}\n"
            f"Regions held by {self.player_name}: {player_regions}\n"
            f"Regions held by {self.enemy_name}: {enemy_regions}\n"
        )

        self.write_report(summary)
        messagebox.showinfo("Campaign Over", summary)


def main():
    root = tk.Tk()
    app = CivilWarGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()