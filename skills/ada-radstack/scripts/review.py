"""Review local phrases before sharing any workflow labels with the host."""

from tkinter import Tk, BooleanVar, StringVar, ttk
from tkinter.scrolledtext import ScrolledText

from patterns import approved_workflow, generic_label, is_work


TAB_NAMES = {"ro": ("Activități de lucru", "Alte idei"), "en": ("Work activities", "Other ideas")}


COPY = {
    "ro": (
        "Pentru ce activități vrei ajutor?",
        "Ada a găsit formulări asemănătoare în cel puțin două fișiere. Denumirile modificate apar ca propuneri proprii, fără frecvență din istoric. Bifează doar ce vrei să trimiți.",
        "Elimină numele, datele pacienților și constatările. În chat ajung frecvențele și doar denumirile bifate. Procesarea poate avea loc la distanță.",
        "fișiere",
        "Renunță",
        "Continuă fără denumiri",
        "Verifică selecția",
        "Folosește între 2 și 15 cuvinte, cel mult 90 de caractere, fără cifre sau simboluri speciale.",
        "Formulare găsită local",
        "În chat ajunge exact textul de mai jos. Verifică să nu conțină nume, inclusiv nume de familie, sau informații medicale.",
        "Înapoi",
        "Trimite în chat",
        "Propunerea ta",
    ),
    "en": (
        "Which activities would you like help with?",
        "Ada found similar wording in at least two files. Edited labels are shared as your proposals, without a historical count. Select only what you want to share.",
        "Remove names, patient information and clinical findings. The assistant receives counts and only the labels you select. Processing may be remote.",
        "files",
        "Cancel",
        "Continue without labels",
        "Check selection",
        "Use 2 to 15 words in at most 90 characters, without digits or special symbols.",
        "Wording found locally",
        "The chat receives exactly the text below. Check that it contains no names, including surnames, and no medical information.",
        "Back",
        "Share in chat",
        "Your proposal",
    ),
}


class ReviewWindow(Tk):
    def readprofile(self, *args):
        pass

    def report_callback_exception(self, *args):
        self.failed = True
        self.quit()


def review(candidates, language):
    title, hint, warning, unit, cancel, skip, check, invalid, found, exact, back, share, proposed = COPY[language]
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
        summary = ScrolledText(frame, wrap="word", height=10, width=70, exportselection=False)
        choices = []
        page_size = 6
        primary, other = [], []
        for candidate in candidates:
            label, _ = candidate
            group = primary if is_work(label) else other
            group.append(candidate)
        groups = zip(TAB_NAMES[language], (primary, other)) if primary and other else [("", candidates)]
        for caption, group in groups:
            for i, (label, support) in enumerate(group):
                row = 2 * (i % page_size)
                if row == 0:
                    page = ttk.Frame(pages, padding=6)
                    page.columnconfigure(1, weight=1)
                    span = f"{i + 1} – {min(i + page_size, len(group))}"
                    tab = caption if caption and len(group) <= page_size else f"{caption} {span}".strip()
                    pages.add(page, text=f" {tab} ")
                generic = generic_label(label, language)
                suggestion = " ".join((generic or label).split())
                selected = BooleanVar(window, False)
                name = StringVar(window, suggestion)
                ttk.Checkbutton(page, variable=selected).grid(row=row, column=0)
                field = ttk.Entry(page, textvariable=name, width=68, exportselection=False)
                field.grid(row=row, column=1, sticky="ew", padx=6, pady=3)
                badge = ttk.Label(page, text=f"{support} {unit}")
                badge.grid(row=row, column=2, sticky="w")

                def show_provenance(*args, name=name, badge=badge, suggestion=suggestion, support=support):
                    choice = approved_workflow(name.get(), suggestion, support)
                    badge.configure(text=f"{support} {unit}" if choice and "files" in choice else proposed)

                name.trace_add("write", show_provenance)
                if generic:
                    ttk.Label(page, text=f"{found} · {label}", foreground="#666666", wraplength=560).grid(
                        row=row + 1, column=1, sticky="w", padx=6)
                choices.append((selected, name, suggestion, support, field))

        error = ttk.Label(frame, foreground="#ac2828", wraplength=650)
        error.grid(row=4, column=0, columnspan=3, sticky="w", pady=6)

        def finish(approved):
            nonlocal result
            result = approved
            window.quit()

        def show_selection():
            approved = []
            for selected, name, suggestion, support, field in choices:
                if not selected.get():
                    continue
                choice = approved_workflow(name.get(), suggestion, support)
                if choice is None:
                    error.configure(text=invalid)
                    pages.select(field.master)
                    field.focus_set()
                    return
                approved.append(choice)
            if not approved:
                return
            error.configure(text="")
            lines = []
            for item in approved:
                status = f"{item['files']} {unit}" if "files" in item else proposed
                lines.append(f"•  {item['label']}  ({status})")
            summary.configure(state="normal")
            summary.delete("1.0", "end")
            summary.insert("1.0", exact + "\n\n" + "\n".join(lines))
            summary.yview_moveto(0)
            summary.configure(state="disabled")
            pages.grid_remove()
            summary.grid(row=3, column=0, columnspan=3, sticky="ew")
            edit.pack(side="left", padx=5, before=submit)
            submit.configure(text=share, command=lambda: finish(approved))

        def show_choices():
            summary.grid_remove()
            pages.grid()
            edit.pack_forget()
            enable_check()

        actions = ttk.Frame(frame)
        actions.grid(row=5, column=0, columnspan=3, sticky="e")
        ttk.Button(actions, text=cancel, command=window.quit).pack(side="left", padx=5)
        ttk.Button(actions, text=skip, command=lambda: finish([])).pack(side="left", padx=5)
        edit = ttk.Button(actions, text=back, command=show_choices)
        submit = ttk.Button(actions)
        submit.pack(side="left", padx=5)

        def enable_check(*args):
            count = sum(row[0].get() for row in choices)
            submit.configure(text=f"{check} ({count})", command=show_selection,
                             state="normal" if count else "disabled")

        for selected, *_ in choices:
            selected.trace_add("write", enable_check)
        enable_check()
        window.protocol("WM_DELETE_WINDOW", window.quit)
        window.bind("<Escape>", lambda event: window.quit())
        # Bring the window forward once so it is not lost behind the host application.
        window.lift()
        window.attributes("-topmost", True)
        window.after(1000, lambda: window.attributes("-topmost", False))
        window.mainloop()
        if window.failed:
            raise RuntimeError
        return result
    finally:
        window.destroy()
