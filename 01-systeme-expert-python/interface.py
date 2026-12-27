import os
import textwrap
import customtkinter as ctk
from PIL import Image

from moteur_diagnostic import get_categories, get_questions, diagnose_with_trace


# ===================== COULEURS =====================

ctk.set_appearance_mode("light")                   # dit à l'interface d'utiliser un mode clair
ctk.set_default_color_theme("blue")                # choisit une palette de base bleue.

NAVY = "#102747"
NAVY2 = "#173B63"
BLUE = "#2878E8"
BLUE_DARK = "#1756B3"
SKY = "#EAF4FF"
PALE_BLUE = "#D9EEFF"
BG = "#F3F7FC"
WHITE = "#FFFFFF"
TEXT = "#203B5C"
MUTED = "#7186A2"
BORDER = "#DCE8F4"
GREEN = "#159B70"


# ===================== APPLICATION =====================

class DiagnosticApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Diagnostic Informatique")
        self.geometry("1380x820")
        self.minsize(1120, 720)
        self.configure(fg_color=BG)

        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.category_selected = get_categories()[0]
        self.answer_vars = []
        self.hero_image = None
        self.robot_image = None

        self.sidebar = ctk.CTkFrame(
            self,
            width=225,
            fg_color=NAVY,
            corner_radius=0
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.main = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )
        self.main.pack(side="left", fill="both", expand=True)

        self.create_sidebar()
        self.show_home()

    # ===================== SIDEBAR =====================

    def create_sidebar(self):

        logo = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo.pack(fill="x", padx=22, pady=(28, 28))

        ctk.CTkLabel(
            logo,
            text="◉",
            font=("Arial", 38, "bold"),
            text_color="#69C9FF"
        ).pack(anchor="w")

        ctk.CTkLabel(
            logo,
            text="DIAGNOSTIC",
            font=("Arial", 21, "bold"),
            text_color=WHITE
        ).pack(anchor="w")

        ctk.CTkLabel(
            logo,
            text="INFORMATIQUE",
            font=("Arial", 11, "bold"),
            text_color="#8DC5FF"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.sidebar,
            text="MENU PRINCIPAL",
            font=("Arial", 10, "bold"),
            text_color="#7896B9"
        ).pack(anchor="w", padx=24, pady=(0, 10))

        self.side_button("⌂   Accueil", self.show_home, selected=True)
        self.side_button("⌕   Diagnostic", self.show_diagnostic)

        ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        ).pack(expand=True)

        robot_box = ctk.CTkFrame(
            self.sidebar,
            fg_color=NAVY2,
            corner_radius=18
        )
        robot_box.pack(fill="x", padx=14, pady=(8, 18))

        robot_path = os.path.join(self.base_dir, "images", "robot.png")

        if os.path.exists(robot_path):
            try:
                robot_photo = Image.open(robot_path)
                self.robot_image = ctk.CTkImage(
                    light_image=robot_photo,
                    dark_image=robot_photo,
                    size=(112, 105)
                )
                ctk.CTkLabel(
                    robot_box,
                    text="",
                    image=self.robot_image
                ).pack(pady=(12, 4))
            except Exception:
                ctk.CTkLabel(
                    robot_box,
                    text="🤖",
                    font=("Segoe UI Emoji", 54)
                ).pack(pady=(12, 4))
        else:
            ctk.CTkLabel(
                robot_box,
                text="🤖",
                font=("Segoe UI Emoji", 54)
            ).pack(pady=(12, 4))

        ctk.CTkLabel(
            robot_box,
            text="Votre assistant",
            font=("Arial", 14, "bold"),
            text_color=WHITE
        ).pack()

        ctk.CTkLabel(
            robot_box,
            text="Un problème ?\nJe vous aide à trouver la solution !",
            font=("Arial", 11),
            text_color="#C4DCF5",
            justify="center"
        ).pack(padx=10, pady=(6, 16))

        ctk.CTkLabel(
            self.sidebar,
            text="OUTILS • TECHNOLOGIE • DIAGNOSTIC",
            font=("Arial", 8),
            text_color="#7896B9"
        ).pack(pady=(0, 14))

    def side_button(self, text, command, selected=False):

        ctk.CTkButton(
            self.sidebar,
            text=text,
            command=command,
            height=43,
            anchor="w",
            corner_radius=11,
            font=("Arial", 14, "bold"),
            fg_color=BLUE if selected else "transparent",
            hover_color=NAVY2,
            text_color=WHITE
        ).pack(fill="x", padx=14, pady=4)

    # ===================== OUTILS =====================

    def clear_main(self):
        for widget in self.main.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle):

        ctk.CTkLabel(
            self.main,
            text=title,
            font=("Arial", 27, "bold"),
            text_color=NAVY,
            wraplength=1000,
            justify="left"
        ).pack(anchor="w", padx=32, pady=(25, 4))

        ctk.CTkLabel(
            self.main,
            text=subtitle,
            font=("Arial", 13),
            text_color=MUTED,
            wraplength=1000,
            justify="left"
        ).pack(anchor="w", padx=32, pady=(0, 16))

    def make_card(self, parent, color=WHITE):

        return ctk.CTkFrame(
            parent,
            fg_color=color,
            corner_radius=16,
            border_width=1,
            border_color=BORDER
        )

    def load_image(self, filename, size):

        path = os.path.join(self.base_dir, "images", filename)

        if not os.path.exists(path):
            return None

        try:
            photo = Image.open(path)
            return ctk.CTkImage(
                light_image=photo,
                dark_image=photo,
                size=size
            )
        except Exception as erreur:
            print(f"Erreur de chargement de {filename} :", erreur)
            return None

    # ===================== ACCUEIL =====================

    def show_home(self):

        self.clear_main()

        hero = ctk.CTkFrame(
            self.main,
            fg_color=PALE_BLUE,
            corner_radius=20,
            height=185
        )
        hero.pack(fill="x", padx=28, pady=(22, 12))
        hero.pack_propagate(False)

        hero_left = ctk.CTkFrame(hero, fg_color="transparent")
        hero_left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(24, 8),
            pady=16
        )

        ctk.CTkLabel(
            hero_left,
            text="ASSISTANCE ET DÉPANNAGE",
            font=("Arial", 10, "bold"),
            text_color=BLUE_DARK
        ).pack(anchor="w", pady=(6, 4))

        ctk.CTkLabel(
            hero_left,
            text="Diagnostic Informatique",
            font=("Arial", 27, "bold"),
            text_color=NAVY,
            wraplength=490,
            justify="left"
        ).pack(anchor="w", pady=(0, 6))

        ctk.CTkLabel(
            hero_left,
            text="Identifiez rapidement les problèmes de votre ordinateur\n"
                 "et découvrez les solutions adaptées.",
            font=("Arial", 12),
            text_color=TEXT,
            justify="left"
        ).pack(anchor="w")

        hero_visual = ctk.CTkFrame(
            hero,
            fg_color="#C5E5FF",
            corner_radius=17,
            width=300,
            height=154
        )
        hero_visual.pack(side="right", padx=17, pady=15)
        hero_visual.pack_propagate(False)

        self.hero_image = self.load_image("ordinateur_windows.png", (280, 138))

        if self.hero_image:
            ctk.CTkLabel(
                hero_visual,
                text="",
                image=self.hero_image
            ).pack(expand=True, padx=5, pady=5)
        else:
            ctk.CTkLabel(
                hero_visual,
                text="💻",
                font=("Segoe UI Emoji", 76),
                text_color=BLUE_DARK
            ).pack(expand=True)
            print(
                "Image introuvable :",
                os.path.join(self.base_dir, "images", "ordinateur_windows.png")
            )

        section = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )
        section.pack(fill="x", padx=32, pady=(14, 8))

        ctk.CTkLabel(
            section,
            text="Catégories de problèmes",
            font=("Arial", 22, "bold"),
            text_color=NAVY
        ).pack(anchor="w")

        categories_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )
        categories_frame.pack(
            fill="x",
            padx=24,
            pady=6
        )

        categories = get_categories()
        icons = ["⏻", "▣", "◴", "♨", "⌁"]

        for i, category in enumerate(categories):

            categories_frame.grid_columnconfigure(i, weight=1, uniform="cat")
            label_wrapped = "\n".join(textwrap.wrap(category, width=18))

            ctk.CTkButton(
                categories_frame,
                text=f"{icons[i % len(icons)]}\n\n{label_wrapped}",
                height=160,
                corner_radius=16,
                fg_color=WHITE,
                hover_color=SKY,
                border_width=1,
                border_color=BORDER,
                text_color=NAVY,
                font=("Arial", 13, "bold"),
                command=lambda c=category: self.select_category(c)
            ).grid(row=0, column=i, padx=6, pady=5, sticky="nsew")

        lower = ctk.CTkFrame(self.main, fg_color="transparent")
        lower.pack(fill="both", expand=True, padx=28, pady=(8, 16))
        lower.grid_columnconfigure(0, weight=1)
        lower.grid_columnconfigure(1, weight=1)
        lower.grid_rowconfigure(0, weight=1)

        info = self.make_card(lower, color="#EAF4FF")
        info.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        ctk.CTkLabel(
            info,
            text="▥  Informations",
            font=("Arial", 16, "bold"),
            text_color=NAVY
        ).pack(anchor="w", padx=20, pady=(16, 10))

        for line in [
            "✓ Diagnostic guidé",
            "✓ Solutions personnalisées",
            "✓ Interface conviviale"
        ]:
            ctk.CTkLabel(
                info,
                text=line,
                font=("Arial", 12, "bold"),
                text_color=GREEN
            ).pack(anchor="w", padx=20, pady=4)

        ctk.CTkLabel(
            info,
            text="« Un ordinateur bien entretenu, c'est une meilleure expérience. »",
            font=("Arial", 11, "italic"),
            text_color=TEXT,
            wraplength=420,
            justify="left"
        ).pack(anchor="w", padx=20, pady=(14, 14))

        tips = self.make_card(lower, color=WHITE)
        tips.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        ctk.CTkLabel(
            tips,
            text="✦  Bonnes pratiques",
            font=("Arial", 16, "bold"),
            text_color=NAVY
        ).pack(anchor="w", padx=20, pady=(16, 10))

        for tip in [
            "• Vérifiez les câbles, chargeurs et connexions avant tout test.",
            "• Fermez les applications lourdes en cas de lenteur ou chauffe.",
            "• Sauvegardez vos fichiers importants avant toute intervention."
        ]:
            ctk.CTkLabel(
                tips,
                text=tip,
                font=("Arial", 12),
                text_color=TEXT,
                wraplength=420,
                justify="left"
            ).pack(anchor="w", padx=20, pady=4)

    # ===================== DIAGNOSTIC =====================

    def select_category(self, category):
        self.category_selected = category
        self.show_diagnostic()

    def show_diagnostic(self):

        self.clear_main()
        self.answer_vars = []

        self.heading(
            "Assistant de diagnostic",
            "Répondez aux questions pour identifier les causes possibles."
        )

        card = self.make_card(self.main)
        card.pack(fill="both", expand=True, padx=30, pady=(5, 15))

        ctk.CTkLabel(
            card,
            text="ÉTAPE 1 — CHOISIR UNE CATÉGORIE",
            font=("Arial", 12, "bold"),
            text_color=BLUE
        ).pack(anchor="w", padx=25, pady=(16, 8))

        self.category_menu = ctk.CTkOptionMenu(
            card,
            values=get_categories(),
            width=370,
            height=38,
            fg_color=BLUE,
            button_color=BLUE_DARK,
            command=self.change_category
        )
        self.category_menu.set(self.category_selected)
        self.category_menu.pack(anchor="w", padx=25)

        ctk.CTkLabel(
            card,
            text="ÉTAPE 2 — DÉCRIRE LES SYMPTÔMES",
            font=("Arial", 12, "bold"),
            text_color=BLUE
        ).pack(anchor="w", padx=25, pady=(16, 6))

        ctk.CTkButton(
            card,
            text="Analyser mes réponses →",
            height=42,
            width=240,
            fg_color=BLUE,
            hover_color=BLUE_DARK,
            font=("Arial", 14, "bold"),
            command=self.show_result
        ).pack(side="bottom", anchor="w", padx=25, pady=(8, 16))

        self.questions_frame = ctk.CTkScrollableFrame(
            card,
            fg_color="transparent",
            height=240
        )
        self.questions_frame.pack(fill="both", expand=True, padx=20, pady=(0, 6))

        self.build_questions()

    def change_category(self, category):
        self.category_selected = category
        self.build_questions()

    def build_questions(self):

        for widget in self.questions_frame.winfo_children():
            widget.destroy()

        self.answer_vars = []

        for i, question in enumerate(get_questions(self.category_selected)):

            block = self.make_card(self.questions_frame, color="#F8FBFF")
            block.pack(fill="x", pady=7)

            ctk.CTkLabel(
                block,
                text=f"{i + 1}. {question}",
                font=("Arial", 13, "bold"),
                text_color=TEXT,
                wraplength=850,
                justify="left"
            ).pack(anchor="w", padx=18, pady=(12, 8))

            var = ctk.StringVar(value="Non")
            self.answer_vars.append(var)

            choices = ctk.CTkFrame(block, fg_color="transparent")
            choices.pack(anchor="w", padx=22, pady=(0, 12))

            ctk.CTkRadioButton(
                choices,
                text="Oui",
                variable=var,
                value="Oui",
                fg_color=BLUE
            ).pack(side="left", padx=(0, 20))

            ctk.CTkRadioButton(
                choices,
                text="Non",
                variable=var,
                value="Non",
                fg_color=BLUE
            ).pack(side="left")

    # ===================== RESULTAT =====================

    def show_result(self):

        answers = [variable.get() == "Oui" for variable in self.answer_vars]
        result, trace, _ = diagnose_with_trace(self.category_selected, answers)

        self.clear_main()
        self.heading(
            "Résultat du diagnostic",
            "Voici l'analyse de vos réponses."
        )

        result_card = self.make_card(self.main)
        result_card.pack(fill="both", expand=True, padx=30, pady=10)

        ctk.CTkLabel(
            result_card,
            text="🛠️ ANALYSE INFORMATIQUE",
            font=("Arial", 13, "bold"),
            text_color=BLUE
        ).pack(anchor="w", padx=30, pady=(25, 12))

        ctk.CTkLabel(
            result_card,
            text=result["titre"],
            font=("Arial", 23, "bold"),
            text_color=NAVY,
            wraplength=800
        ).pack(anchor="w", padx=30, pady=5)

        self.result_section(
            result_card,
            "CAUSES POSSIBLES",
            result["cause"],
            BLUE
        )
        self.result_section(
            result_card,
            "SOLUTION RECOMMANDÉE",
            result["solution"],
            GREEN
        )

        trace_text = ", ".join(trace) if trace else "Aucune règle déclenchée"
        self.result_section(
            result_card,
            "RÈGLES DÉCLENCHÉES (SYSTÈME EXPERT)",
            trace_text,
            NAVY2
        )

        ctk.CTkLabel(
            result_card,
            text="⚠ Ce diagnostic est indicatif. "
                 "Une vérification technique peut être nécessaire.",
            font=("Arial", 12),
            text_color=MUTED,
            wraplength=800
        ).pack(anchor="w", padx=30, pady=18)

        ctk.CTkButton(
            result_card,
            text="↻ Recommencer le diagnostic",
            height=45,
            width=260,
            fg_color=BLUE,
            command=self.show_diagnostic
        ).pack(anchor="w", padx=30, pady=25)

    def result_section(self, parent, title, content, color):

        ctk.CTkLabel(
            parent,
            text=title,
            font=("Arial", 13, "bold"),
            text_color=color
        ).pack(anchor="w", padx=30, pady=(22, 7))

        ctk.CTkLabel(
            parent,
            text=content,
            font=("Arial", 15),
            text_color=TEXT,
            wraplength=850,
            justify="left"
        ).pack(anchor="w", padx=30)


# ===================== LANCEMENT =====================

def run_app():
    app = DiagnosticApp()
    app.mainloop()
