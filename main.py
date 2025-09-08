import json
import tkinter as tk
from tkinter import messagebox, filedialog
import os
import random

# --- Globale Variablen und Startkonfiguration ---
STANDARD_DATEI = "vocabels_0.json"
FILE_TYPES = [
    ('JSON-Dateien', '*.json')
]

# Lädt die Standard-Vokabeln beim Start der App
try:
    if os.path.exists(STANDARD_DATEI):
        with open(STANDARD_DATEI, "r", encoding="utf-8") as f:
            VOCABELS = json.load(f)
    else:
        VOCABELS = {"de": [], "en": []}
except (json.JSONDecodeError, FileNotFoundError):
    messagebox.showerror("Fehler", "Standard-Vokabeldatei ist beschädigt oder nicht vorhanden.")
    VOCABELS = {"de": [], "en": []}

# --- Editor-Klasse zur Vokabelverwaltung ---
class VokabelEditor:
    def __init__(self, master, vocabels_data, file_path=None):
        self.master = master
        self.vocabels_data = vocabels_data
        self.file_path = file_path
        
        self.master.title("Vokabelheft bearbeiten")
        self.master.geometry("500x400")
        
        # UI-Elemente
        self.listbox_frame = tk.Frame(self.master)
        self.listbox_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.vokabel_listbox = tk.Listbox(self.listbox_frame, width=40, height=15)
        self.vokabel_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.vokabel_listbox.bind('<<ListboxSelect>>', self.select_vokabel)

        scrollbar = tk.Scrollbar(self.listbox_frame, orient=tk.VERTICAL, command=self.vokabel_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.vokabel_listbox.config(yscrollcommand=scrollbar.set)

        self.entry_frame = tk.Frame(self.master)
        self.entry_frame.pack(pady=5)
        
        tk.Label(self.entry_frame, text="Deutsch:").pack(side=tk.LEFT, padx=5)
        self.entry_de = tk.Entry(self.entry_frame)
        self.entry_de.pack(side=tk.LEFT, padx=5)
        
        tk.Label(self.entry_frame, text="Englisch:").pack(side=tk.LEFT, padx=5)
        self.entry_en = tk.Entry(self.entry_frame)
        self.entry_en.pack(side=tk.LEFT, padx=5)
        
        self.button_frame = tk.Frame(self.master)
        self.button_frame.pack(pady=10)
        
        tk.Button(self.button_frame, text="Hinzufügen", command=self.add_vokabel).pack(side=tk.LEFT, padx=5)
        tk.Button(self.button_frame, text="Löschen", command=self.delete_vokabel).pack(side=tk.LEFT, padx=5)
        tk.Button(self.button_frame, text="Ändern", command=self.edit_vokabel).pack(side=tk.LEFT, padx=5)
        tk.Button(self.master, text="Speichern", command=self.save_vocabels).pack(pady=10)

        self.update_listbox()

    def update_listbox(self):
        self.vokabel_listbox.delete(0, tk.END)
        de_words = self.vocabels_data.get('de', [])
        en_words = self.vocabels_data.get('en', [])
        for i in range(len(de_words)):
            self.vokabel_listbox.insert(tk.END, f"{de_words[i]} - {en_words[i]}")

    def select_vokabel(self, event):
        selection = self.vokabel_listbox.curselection()
        if selection:
            index = selection[0]
            de_word = self.vocabels_data['de'][index]
            en_word = self.vocabels_data['en'][index]
            self.entry_de.delete(0, tk.END)
            self.entry_de.insert(0, de_word)
            self.entry_en.delete(0, tk.END)
            self.entry_en.insert(0, en_word)

    def add_vokabel(self):
        de_word = self.entry_de.get().strip()
        en_word = self.entry_en.get().strip()
        if de_word and en_word:
            self.vocabels_data['de'].append(de_word)
            self.vocabels_data['en'].append(en_word)
            self.update_listbox()
            self.entry_de.delete(0, tk.END)
            self.entry_en.delete(0, tk.END)
        else:
            messagebox.showwarning("Warnung", "Bitte füllen Sie beide Felder aus.")

    def delete_vokabel(self):
        selection = self.vokabel_listbox.curselection()
        if selection:
            index = selection[0]
            del self.vocabels_data['de'][index]
            del self.vocabels_data['en'][index]
            self.update_listbox()
            self.entry_de.delete(0, tk.END)
            self.entry_en.delete(0, tk.END)
        else:
            messagebox.showwarning("Warnung", "Wählen Sie eine Vokabel zum Löschen aus.")

    def edit_vokabel(self):
        selection = self.vokabel_listbox.curselection()
        if selection:
            index = selection[0]
            de_word = self.entry_de.get().strip()
            en_word = self.entry_en.get().strip()
            if de_word and en_word:
                self.vocabels_data['de'][index] = de_word
                self.vocabels_data['en'][index] = en_word
                self.update_listbox()
            else:
                messagebox.showwarning("Warnung", "Bitte füllen Sie beide Felder aus.")
        else:
            messagebox.showwarning("Warnung", "Wählen Sie eine Vokabel zum Bearbeiten aus.")

    def save_vocabels(self):
        if not self.file_path:
            self.file_path = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=FILE_TYPES,
                title="Speichern unter..."
            )
        
        if self.file_path:
            try:
                with open(self.file_path, "w", encoding="utf-8") as f:
                    json.dump(self.vocabels_data, f, indent=4)
                messagebox.showinfo("Gespeichert", f"Vokabelheft erfolgreich in {self.file_path} gespeichert.")
            except Exception as e:
                messagebox.showerror("Fehler", f"Fehler beim Speichern: {e}")

# --- Haupt-Anwendungs-Klasse zur Verwaltung der Fenster ---
class VokabelApp:
    def __init__(self, master, vocabels_data):
        self.master = master
        self.vocabels_data = vocabels_data
        self.master.title("Vockablyy")
        
        # Startfenster
        self.start_frame = tk.Frame(self.master)
        self.start_frame.pack(padx=20, pady=20)
        
        tk.Label(self.start_frame, text="Willkommen bei Vockablyy!").pack(pady=10)
        
        self.learn_var = tk.StringVar(value="0")
        
        tk.Radiobutton(self.start_frame, text="Standardübung nutzen", variable=self.learn_var, value="0").pack(anchor='w')
        tk.Radiobutton(self.start_frame, text="Übung importieren", variable=self.learn_var, value="1").pack(anchor='w')
        
        tk.Button(self.start_frame, text="Übung starten", command=self.handle_selection).pack(pady=10)
        tk.Button(self.start_frame, text="Vokabelheft bearbeiten", command=self.open_editor).pack(pady=5)
        tk.Button(self.start_frame, text="Neues Vokabelheft erstellen", command=self.new_vokabelheft).pack(pady=5)
    
    def handle_selection(self):
        selected_option = self.learn_var.get()
        if selected_option == "0":
            if self.vocabels_data.get('de') and self.vocabels_data.get('en'):
                self.start_training(self.vocabels_data)
            else:
                messagebox.showinfo("Keine Daten", "Die Standard-Vokabeldatei ist leer.")
        else:
            self.import_and_start()

    def import_and_start(self):
        file_path = filedialog.askopenfilename(title="JSON Vokabelheft auswählen", filetypes=FILE_TYPES)
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    imported_vocabels = json.load(f)
                messagebox.showinfo("Importiert", "Dein Vokabelheft wurde erfolgreich importiert.")
                self.start_training(imported_vocabels)
            except (json.JSONDecodeError, FileNotFoundError):
                messagebox.showerror("Fehler", "Die ausgewählte Datei ist keine gültige JSON-Datei.")

    def start_training(self, vocabels_data):
        self.master.withdraw()  # Versteckt das Hauptfenster, anstatt es zu zerstören
        training_window = tk.Toplevel(self.master)
        training_window.title("Üben")
        TrainingApp(training_window, vocabels_data, self.master)  # Passiere das Hauptfenster zur Wiederherstellung
        
    def on_training_end(self):
        self.master.deiconify() # Zeigt das Hauptfenster wieder an
    
    def open_editor(self):
        file_path = filedialog.askopenfilename(title="Vokabelheft zum Bearbeiten auswählen", filetypes=FILE_TYPES)
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    vocabels_to_edit = json.load(f)
                
                editor_window = tk.Toplevel(self.master)
                editor = VokabelEditor(editor_window, vocabels_to_edit, file_path=file_path)
                editor_window.grab_set()
                
            except (json.JSONDecodeError, FileNotFoundError):
                messagebox.showerror("Fehler", "Die ausgewählte Datei ist keine gültige JSON-Datei.")

    def new_vokabelheft(self):
        editor_window = tk.Toplevel(self.master)
        new_vocabels = {"de": [], "en": []}
        editor = VokabelEditor(editor_window, new_vocabels)
        editor_window.grab_set()
        messagebox.showinfo("Neues Vokabelheft", "Geben Sie Vokabeln ein und klicken Sie auf 'Speichern', um die Datei zu erstellen.")

# --- Übungs-App ---
class TrainingApp:
    def __init__(self, master, vocabels_data, main_window):
        self.master = master
        self.vocabels_data = vocabels_data
        self.main_window = main_window # Referenz auf das Hauptfenster
        self.deutsch_vokabeln = self.vocabels_data.get('de', [])
        self.englisch_vokabeln = self.vocabels_data.get('en', [])
        
        if not self.deutsch_vokabeln or not self.englisch_vokabeln or len(self.deutsch_vokabeln) != len(self.englisch_vokabeln):
            tk.Label(self.master, text="Fehler in den Vokabeldaten. Kann nicht üben.").pack(pady=20)
            return

        self.correct_count = 0
        self.total_count = 0
        
        self.indices = list(range(len(self.deutsch_vokabeln)))
        random.shuffle(self.indices)
        
        self.create_widgets()
        self.show_next_vokabel()
        
    def create_widgets(self):
        self.label_de = tk.Label(self.master, text="", font=("Arial", 14))
        self.label_de.pack(pady=20)
        
        self.entry_en = tk.Entry(self.master, font=("Arial", 14))
        self.entry_en.pack(pady=5)
        
        self.button_check = tk.Button(self.master, text="Prüfen", command=self.check_vokabel)
        self.button_check.pack(pady=10)
        
        self.label_result = tk.Label(self.master, text="")
        self.label_result.pack()
        
    def show_next_vokabel(self):
        if self.indices:
            self.current_index = self.indices.pop()
            self.label_de.config(text=self.deutsch_vokabeln[self.current_index])
            self.entry_en.delete(0, tk.END)
            self.label_result.config(text="")
        else:
            self.show_results()

    def check_vokabel(self):
        user_input = self.entry_en.get().strip().lower()
        correct_word = self.englisch_vokabeln[self.current_index].strip().lower()
        
        self.total_count += 1
        
        if user_input == correct_word:
            self.correct_count += 1
            self.label_result.config(text="Richtig!", fg="green")
        else:
            self.label_result.config(text=f"Falsch. Richtig wäre: {self.englisch_vokabeln[self.current_index]}", fg="red")
        
        self.master.after(1000, self.show_next_vokabel)

    def show_results(self):
        # Erstelle das Ergebnis-Fenster direkt vom Hauptfenster
        result_window = tk.Toplevel(self.main_window)
        result_window.title("Ergebnis")
        result_window.geometry("300x150")
        
        result_text = f"Gut gemacht!\n{self.correct_count}/{self.total_count} Antworten richtig"
        tk.Label(result_window, text=result_text, font=("Arial", 14)).pack(pady=20)
        
        result_window.grab_set()
        
        # Schließe das Übungsfenster
        self.master.destroy()
        
        # Stelle sicher, dass die Anwendung nicht beendet wird, wenn nur das Ergebnis-Fenster offen ist.
        result_window.protocol("WM_DELETE_WINDOW", lambda: self.on_results_closed(result_window))

    def on_results_closed(self, window):
        self.main_window.deiconify()
        window.destroy()

# --- Start der Anwendung ---
if __name__ == "__main__":
    root = tk.Tk()
    app = VokabelApp(root, VOCABELS)
    root.mainloop()