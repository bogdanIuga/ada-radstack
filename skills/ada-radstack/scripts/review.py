"""Review local phrases before sharing any workflow labels with the host."""

import re
from tkinter import Tk, BooleanVar, StringVar, ttk


WORK_TERMS = re.compile(
    r"\b(?:research|cercetare|literatur\w*|evidence|dovezi|studii\w*|studies|articles?|articol\w*|"
    r"citations?|cita[țt]i\w*|presentations?|prezent[ăa]r\w*|slides?|diapozitiv\w*|"
    r"conferences?|conferin[țt]\w*|congress|congres\w*|reports?|raport\w*|"
    r"dictation|dictare\w*|excel|spreadsheets?|workbooks?|xlsx)\b",
    re.IGNORECASE,
)
TAB_NAMES = {"ro": ("Activități de lucru", "Alte idei"), "en": ("Work activities", "Other ideas")}


COPY = {
    "ro": (
        "Pentru ce activități vrei ajutor?",
        "Ada a găsit aceste activități în cel puțin două fișiere. Poți schimba denumirile. Bifează doar ce vrei să trimiți.",
        "Elimină numele, datele pacienților și constatările. În chat ajung frecvențele și doar denumirile bifate. Procesarea poate avea loc la distanță.",
        "fișiere",
        "Renunță",
        "Continuă fără denumiri",
        "Trimite selecția în chat",
        "Folosește între 2 și 15 cuvinte, cel mult 90 de caractere, fără cifre sau simboluri speciale.",
    ),
    "en": (
        "Which activities would you like help with?",
        "Local suggestions from at least two files. Edit the labels and select only your own workflows.",
        "Remove names, patient information and clinical findings. The assistant receives counts and only the labels you select. Processing may be remote.",
        "files",
        "Cancel",
        "Continue without labels",
        "Share selection in chat",
        "Use 2 to 15 words in at most 90 characters, without digits or special symbols.",
    ),
}


class ReviewWindow(Tk):
    def readprofile(self, *args):
        pass

    def report_callback_exception(self, *args):
        self.failed = True
        self.quit()


def review(candidates, language):
    title, hint, warning, unit, cancel, skip, share, invalid = COPY[language]
    window = ReviewWindow()
    window.failed = False
    result = None
    try:
        window.title("Ada Radstack")
        window.columnconfigure(0, weight=1)
        frame = ttk.Frame(window, padding=18)
        frame.grid(sticky="nsew")
        frame.columnconfigure(1, weight=1)
        for i, caption in enumerate((title, hint, warning)):
            style = {"font": "TkHeadingFont"} if i == 0 else {}
            ttk.Label(frame, text=caption, wraplength=670, **style).grid(
                row=i, column=0, columnspan=3, sticky="w", pady=(0, 8))
        pages = ttk.Notebook(frame)
        pages.grid(row=3, column=0, columnspan=3, sticky="ew")
        pages.enable_traversal()
        choices = []
        page_size = 6
        primary, other = [], []
        for candidate in candidates:
            label, _ = candidate
            group = primary if "→" in label or WORK_TERMS.search(label) else other
            group.append(candidate)
        groups = zip(TAB_NAMES[language], (primary, other)) if primary and other else [("", candidates)]
        for caption, group in groups:
            for i, (label, support) in enumerate(group):
                row = i % page_size
                if row == 0:
                    page = ttk.Frame(pages, padding=6)
                    page.columnconfigure(1, weight=1)
                    span = f"{i + 1} – {min(i + page_size, len(group))}"
                    tab = caption if caption and len(group) <= page_size else f"{caption} {span}".strip()
                    pages.add(page, text=f" {tab} ")
                selected = BooleanVar(window, False)
                name = StringVar(window, label)
                ttk.Checkbutton(page, variable=selected).grid(row=row, column=0)
                field = ttk.Entry(page, textvariable=name, width=68, exportselection=False)
                field.grid(row=row, column=1, sticky="ew", padx=6, pady=3)
                ttk.Label(page, text=f"{support} {unit}").grid(row=row, column=2, sticky="w")
                choices.append((selected, name, support, field))

        error = ttk.Label(frame, foreground="#ac2828", wraplength=650)
        error.grid(row=4, column=0, columnspan=3, sticky="w", pady=6)

        def finish(share_labels):
            nonlocal result
            approved = []
            if share_labels:
                for selected, name, support, field in choices:
                    if not selected.get():
                        continue
                    label = " ".join(name.get().split())
                    if not (2 <= len(label.split()) <= 15 and len(label) <= 90
                            and label[0].isalpha() and label[-1].isalpha()
                            and all(ch.isalpha() or ch in " '-→" for ch in label)):
                        error.configure(text=invalid)
                        pages.select(field.master)
                        field.focus_set()
                        return
                    approved.append({"label": label, "files": support})
                if not approved:
                    return
            result = approved
            window.quit()

        actions = ttk.Frame(frame)
        actions.grid(row=5, column=0, columnspan=3, sticky="e")
        ttk.Button(actions, text=cancel, command=window.quit).pack(side="left", padx=5)
        ttk.Button(actions, text=skip, command=lambda: finish(False)).pack(side="left", padx=5)
        submit = ttk.Button(actions, text=share, command=lambda: finish(True))
        submit.pack(side="left", padx=5)

        def enable_share(*args):
            count = sum(row[0].get() for row in choices)
            submit.configure(text=f"{share} ({count})", state="normal" if count else "disabled")

        for selected, *_ in choices:
            selected.trace_add("write", enable_share)
        enable_share()
        window.protocol("WM_DELETE_WINDOW", window.quit)
        window.bind("<Escape>", lambda event: window.quit())
        window.mainloop()
        if window.failed:
            raise RuntimeError
        return result
    finally:
        window.destroy()
