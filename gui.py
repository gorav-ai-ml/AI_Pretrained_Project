import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
import threading
import math
import time

from core.assistant import AURA
from config import APP_TITLE


class AURAGUI:
    BG = "#030914"
    PANEL = "#07182A"
    PANEL_ALT = "#0A2036"
    EDGE = "#12466A"
    CYAN = "#43DFFF"
    BLUE = "#168DFF"
    TEXT = "#E7F7FF"
    MUTED = "#789CB8"
    GREEN = "#52E6B0"
    ORANGE = "#FFC66D"
    RED = "#FF6F85"

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1420x900")
        self.root.minsize(1050, 700)
        self.root.configure(bg=self.BG)

        self.assistant = None
        self.thread = None
        self.busy = False
        self.pdf_path = ""
        self.image_path = ""
        self.assistant_lock = threading.Lock()
        self.orb_phase = 0
        self.closing = False

        self.create_interface()
        self.root.protocol("WM_DELETE_WINDOW", self.close_window)
        self.animate_dashboard()

    def panel(self, parent, title, subtitle=None):
        frame = tk.Frame(parent, bg=self.PANEL, highlightthickness=1,
                         highlightbackground=self.EDGE)
        head = tk.Frame(frame, bg=self.PANEL)
        head.pack(fill=tk.X, padx=12, pady=(10, 7))
        tk.Label(head, text=title, bg=self.PANEL, fg=self.CYAN,
                 font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT)
        if subtitle:
            tk.Label(head, text=subtitle, bg=self.PANEL, fg=self.MUTED,
                     font=("Segoe UI", 7, "bold")).pack(side=tk.RIGHT)
        tk.Frame(frame, bg="#12334F", height=1).pack(fill=tk.X, padx=10)
        return frame

    def button(self, parent, text, command, color="#123B62"):
        return tk.Button(parent, text=text, command=command, bg=color,
                         fg=self.TEXT, activebackground=self.BLUE,
                         activeforeground="white", font=("Segoe UI", 9, "bold"),
                         relief=tk.FLAT, bd=0, cursor="hand2",
                         padx=9, pady=9)

    def create_interface(self):
        header = tk.Frame(self.root, bg=self.BG)
        header.pack(fill=tk.X, padx=20, pady=(13, 9))
        tk.Label(header, text="A U R A", bg=self.BG, fg=self.CYAN,
                 font=("Segoe UI", 22, "bold")).pack(side=tk.LEFT)
        self.header_status = tk.Label(header, text="● SYSTEM STANDBY",
                                      bg=self.BG, fg=self.GREEN,
                                      font=("Segoe UI", 9, "bold"))
        self.header_status.pack(side=tk.RIGHT, padx=8)
        tk.Frame(self.root, bg="#0C4265", height=1).pack(fill=tk.X, padx=20)

        body = tk.Frame(self.root, bg=self.BG)
        body.pack(fill=tk.BOTH, expand=True, padx=16, pady=12)

        left = tk.Frame(body, bg=self.BG, width=220)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left.pack_propagate(False)

        center = tk.Frame(body, bg=self.BG)
        center.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        right = tk.Frame(body, bg=self.BG, width=220)
        right.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        right.pack_propagate(False)

        overview = self.panel(left, "SYSTEM OVERVIEW", "LIVE")
        overview.pack(fill=tk.X, pady=(0, 10))
        self.voice_value = tk.Label(overview, text="VOICE ENGINE   READY",
                                    bg=self.PANEL, fg=self.GREEN,
                                    font=("Segoe UI", 8, "bold"))
        self.voice_value.pack(anchor="w", padx=12, pady=12)
        self.button(overview, "▶  ACTIVATE VOICE", self.start_aura).pack(
            fill=tk.X, padx=10, pady=(0, 6))
        self.stop_button = self.button(overview, "■  STOP VOICE",
                                       self.stop_aura, "#542A3A")
        self.stop_button.pack(fill=tk.X, padx=10, pady=(0, 10))
        self.stop_button.config(state=tk.DISABLED)

        tools = self.panel(left, "MISSION TOOLS")
        tools.pack(fill=tk.X, pady=(0, 10))
        self.button(tools, "▤  LOAD PDF", self.select_pdf).pack(
            fill=tk.X, padx=10, pady=(10, 5))
        self.button(tools, "▧  ANALYZE IMAGE", self.select_image,
                    "#17465B").pack(fill=tk.X, padx=10, pady=5)
        self.selected_file_label = tk.Label(
            tools, text="No file selected", bg=self.PANEL, fg=self.MUTED,
            font=("Segoe UI", 7), wraplength=185, justify=tk.LEFT)
        self.selected_file_label.pack(anchor="w", padx=11, pady=10)

        core = self.panel(center, "AURA NEURAL CORE", "HOLOGRAPHIC DISPLAY")
        core.pack(fill=tk.X, pady=(0, 10))
        self.orb_canvas = tk.Canvas(core, bg=self.PANEL, height=245,
                                    highlightthickness=0)
        self.orb_canvas.pack(fill=tk.X, padx=5)
        self.orb_caption = tk.Label(core, text="A U R A  /  SYSTEM STANDBY",
                                    bg=self.PANEL, fg=self.CYAN,
                                    font=("Segoe UI", 9, "bold"))
        self.orb_caption.pack(pady=(0, 9))

        # The composer is packed BEFORE the expanding chat panel, so it
        # always remains visible at the bottom of the center column.
        composer = tk.Frame(center, bg=self.BG)
        composer.pack(side=tk.BOTTOM, fill=tk.X, pady=(9, 0))
        shell = tk.Frame(composer, bg=self.PANEL_ALT, highlightthickness=1,
                         highlightbackground="#145078")
        shell.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.message_entry = tk.Entry(
            shell, font=("Segoe UI", 11), bg=self.PANEL_ALT, fg=self.TEXT,
            insertbackground=self.CYAN, relief=tk.FLAT, bd=0)
        self.message_entry.pack(fill=tk.X, padx=12, pady=12)
        self.message_entry.bind("<Return>", self.on_enter)
        self.send_button = self.button(composer, "SEND  ➤",
                                       self.send_message, "#075B83")
        self.send_button.pack(side=tk.RIGHT, ipady=3)
        tk.Label(center,
                 text="TYPE YOUR MESSAGE AND PRESS ENTER  •  VOICE INPUT VIA ACTIVATE VOICE",
                 bg=self.BG, fg="#527A98",
                 font=("Segoe UI", 7, "bold")).pack(side=tk.BOTTOM, anchor="w",
                                                    pady=(5, 0))

        chat_panel = self.panel(center, "COMMAND LOG", "LIVE CONVERSATION")
        chat_panel.pack(fill=tk.BOTH, expand=True)
        self.chat = ScrolledText(
            chat_panel, bg="#04101D", fg=self.TEXT, insertbackground=self.CYAN,
            selectbackground="#17466A", font=("Consolas", 9), wrap=tk.WORD,
            state=tk.DISABLED, relief=tk.FLAT, bd=0, padx=11, pady=9)
        self.chat.pack(fill=tk.BOTH, expand=True, padx=9, pady=9)
        self.chat.tag_config("You", foreground=self.CYAN)
        self.chat.tag_config("AURA", foreground="#A7DFFF")
        self.chat.tag_config("System", foreground=self.ORANGE)
        self.chat.tag_config("Error", foreground=self.RED)
        self.chat.tag_config("body", foreground=self.TEXT)

        modules = self.panel(right, "ACTIVE MODULES", "STATUS")
        modules.pack(fill=tk.X, pady=(0, 10))
        for name in ("GEMINI AI", "VOICE INPUT", "SPEECH OUTPUT",
                     "PDF READER", "IMAGE VISION", "PRODUCTIVITY",
                     "MEMORY", "WEB SEARCH"):
            tk.Label(modules, text="●  " + name, bg=self.PANEL,
                     fg=self.GREEN, font=("Segoe UI", 8)).pack(
                         anchor="w", padx=12, pady=5)

        quick = self.panel(right, "QUICK COMMANDS")
        quick.pack(fill=tk.X)
        for label, command in (
            ("TIME & DATE", "What is the time and date?"),
            ("BATTERY STATUS", "battery status"),
            ("INTERNET STATUS", "check internet"),
            ("SYSTEM INFO", "system information"),
        ):
            self.button(quick, label,
                        lambda cmd=command: self.send_quick_command(cmd),
                        "#0C2D49").pack(fill=tk.X, padx=10, pady=5)
        self.add_message("System", "AURA command center initialized. Type a message below.")

    def on_enter(self, event):
        self.send_message()
        return "break"

    def draw_orb(self):
        c = self.orb_canvas
        c.delete("all")
        w = max(c.winfo_width(), 500)
        h = max(c.winfo_height(), 230)
        cx, cy = w / 2, h / 2
        pulse = (math.sin(self.orb_phase * 0.06) + 1) / 2
        for y in (cy - 90, cy - 55, cy + 55, cy + 90):
            c.create_line(25, y, w - 25, y, fill="#0A2A43")
        for radius, color in ((105 + pulse * 5, "#071E35"),
                              (91 + pulse * 4, "#0A2D4B"),
                              (78 + pulse * 3, "#0B3A5B")):
            c.create_oval(cx-radius, cy-radius, cx+radius, cy+radius,
                          outline=color, width=2)
        for idx, base in enumerate((100, 82, 65)):
            rot = self.orb_phase * (0.035 if idx % 2 == 0 else -0.047)
            pts = []
            for step in range(121):
                a = step / 120 * math.tau
                x0, y0 = base * math.cos(a), base * .38 * math.sin(a)
                x = x0 * math.cos(rot) - y0 * math.sin(rot)
                y = x0 * math.sin(rot) + y0 * math.cos(rot)
                pts.extend((cx+x, cy+y))
            c.create_line(*pts, fill=self.CYAN if idx != 1 else "#167FC4",
                           width=2 if idx == 0 else 1, smooth=True)
        for i in range(5):
            a = self.orb_phase * (.025 + i * .003) + i * math.tau / 5
            x, y = cx + math.cos(a)*100, cy + math.sin(a)*38
            c.create_oval(x-3, y-3, x+3, y+3, fill=self.CYAN, outline="")
        r = 42 + pulse * 4
        for radius, color in ((r+14, "#092B48"), (r+7, "#0D4770"),
                              (r, "#1476A4"), (r-12, "#168AB2"),
                              (r-23, "#55DDF3"), (r-31, "#D8FAFF")):
            c.create_oval(cx-radius, cy-radius, cx+radius, cy+radius,
                          fill=color, outline="")
        c.create_text(cx, cy, text="AURA", fill="#06243A",
                      font=("Segoe UI", 14, "bold"))
        c.create_text(35, 20, anchor="w", text="NEURAL LINK / ACTIVE",
                      fill=self.CYAN, font=("Consolas", 7, "bold"))
        c.create_text(w-35, 20, anchor="e", text="CORE 01 / ONLINE",
                      fill=self.GREEN, font=("Consolas", 7, "bold"))

    def animate_dashboard(self):
        if not self.root.winfo_exists():
            return
        self.orb_phase += 1
        self.draw_orb()
        self.root.after(35, self.animate_dashboard)

    def get_assistant(self):
        with self.assistant_lock:
            if self.assistant is None:
                self.assistant = AURA(on_message=self.display_message)
            return self.assistant

    def start_aura(self):
        if self.thread and self.thread.is_alive():
            return
        try:
            self.get_assistant()
        except Exception as error:
            messagebox.showerror("AURA Error", str(error))
            return
        self.stop_button.config(state=tk.NORMAL)
        self.set_status("VOICE SYSTEM STARTING", self.ORANGE)
        self.thread = threading.Thread(target=self.run_assistant, daemon=True)
        self.thread.start()

    def run_assistant(self):
        try:
            self.assistant.start()
        except Exception as error:
            self.display_message("Error", str(error))
        finally:
            self.root.after(0, self.assistant_stopped)

    def stop_aura(self):
        if self.assistant:
            try:
                self.assistant.stop()
            except Exception as error:
                self.display_message("Error", str(error))
        self.set_status("VOICE SYSTEM STOPPING", self.ORANGE)

    def assistant_stopped(self):
        self.stop_button.config(state=tk.DISABLED)
        self.set_status("SYSTEM STANDBY", self.GREEN)

    def send_quick_command(self, command):
        if self.busy:
            return
        self.message_entry.delete(0, tk.END)
        self.message_entry.insert(0, command)
        self.send_message()

    def send_message(self):
        message = self.message_entry.get().strip()
        if not message or self.busy:
            return
        self.message_entry.delete(0, tk.END)
        self.add_message("You", message)
        self.busy = True
        self.send_button.config(state=tk.DISABLED)
        self.set_status("PROCESSING REQUEST", self.ORANGE)
        threading.Thread(target=self.process_text, args=(message,),
                         daemon=True).start()

    def process_text(self, message):
        try:
            assistant = self.get_assistant()
            assistant.process_command(message)
        except Exception as error:
            self.display_message("Error", str(error))
        finally:
            self.root.after(0, self.finish_text_request)

    def finish_text_request(self):
        self.busy = False
        self.send_button.config(state=tk.NORMAL)
        self.set_status("SYSTEM STANDBY", self.GREEN)

    def select_pdf(self):
        path = filedialog.askopenfilename(
            title="Select PDF", filetypes=[("PDF Files", "*.pdf")])
        if not path:
            return
        self.pdf_path = path
        self.selected_file_label.config(text="PDF: " + path)
        self.add_message("System", "PDF selected: " + path)
        threading.Thread(target=self.load_pdf, args=(path,), daemon=True).start()

    def load_pdf(self, path):
        try:
            assistant = self.get_assistant()
            self.display_message("System", "Reading PDF...")
            pdf_text = assistant.pdf_reader.read_pdf(path)
            if not pdf_text:
                self.display_message("Error", "PDF read nahi ho payi.")
                return
            assistant.current_pdf_text = pdf_text
            summary = assistant.brain.summarize_pdf(pdf_text)
            assistant.say("PDF successfully load ho gayi. " + str(summary))
        except Exception as error:
            self.display_message("Error", str(error))

    def select_image(self):
        path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp")])
        if not path:
            return
        self.image_path = path
        self.selected_file_label.config(text="Image: " + path)
        self.add_message("System", "Image selected: " + path)
        threading.Thread(target=self.analyze_image, args=(path,), daemon=True).start()

    def analyze_image(self, path):
        try:
            assistant = self.get_assistant()
            self.display_message("System", "Analyzing image...")
            result = assistant.brain.understand_image(
                path, "Describe this image in simple Hindi.")
            assistant.say(result)
        except Exception as error:
            self.display_message("Error", str(error))

    def display_message(self, sender, message):
        self.root.after(0, lambda: self.add_message(sender, message))

    def add_message(self, sender, message):
        self.chat.config(state=tk.NORMAL)
        tag = sender if sender in ("You", "AURA", "System", "Error") else "System"
        self.chat.insert(tk.END, f"[ {sender.upper()} ]\n", tag)
        self.chat.insert(tk.END, f"{message}\n\n", "body")
        self.chat.see(tk.END)
        self.chat.config(state=tk.DISABLED)

    def set_status(self, text, color):
        self.root.after(0, lambda: self._set_status(text, color))

    def _set_status(self, text, color):
        self.header_status.config(text="● " + text, fg=color)
        self.orb_caption.config(text="A U R A  /  " + text)

    def close_window(self):
        self.closing = True
        if self.assistant:
            try:
                self.assistant.stop()
            except Exception:
                pass
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = AURAGUI(root)
    root.mainloop()
