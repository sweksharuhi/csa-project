# =============================================================================
# gui/gui_app.py
# -----------------------------------------------------------------------------
# GUI VERSION of the Text Summarizer
# Built with Python's built-in Tkinter library (no installation needed!)
#
# How to run:
#   python gui/gui_app.py
#
# GUI Features:
#   ✅ Large text input area
#   ✅ Dropdown to select summary length
#   ✅ "Summarize" button
#   ✅ Summary output area
#   ✅ Load .txt file button
#   ✅ Copy Summary button
#   ✅ Clear All button
#   ✅ Word count stats displayed
# =============================================================================

import sys
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# --- Make sure Python can find our 'core' module ---
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from summarizer import summarize, read_text_file


# =============================================================================
# MAIN GUI APPLICATION CLASS
# =============================================================================
class TextSummarizerApp:
    """
    The main application class.
    All GUI components are created and managed inside this class.

    In Tkinter, you typically:
      1. Create the main window (root)
      2. Add widgets (Label, Button, Text, etc.)
      3. Arrange them using .grid() or .pack()
      4. Start the event loop with root.mainloop()
    """

    def __init__(self, root: tk.Tk):
        """
        Constructor — called when the app starts.
        'root' is the main Tkinter window.
        """
        self.root = root
        self._configure_window()
        self._define_styles()
        self._build_ui()

    # =========================================================================
    # WINDOW CONFIGURATION
    # =========================================================================
    def _configure_window(self):
        """Sets up the main window properties."""
        self.root.title("📝 Text Summarizer AI")
        self.root.geometry("950x750")          # Width x Height in pixels
        self.root.minsize(700, 550)            # Minimum resizable size
        self.root.configure(bg="#1e1e2e")      # Dark background color

        # Center the window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth()  // 2) - (950 // 2)
        y = (self.root.winfo_screenheight() // 2) - (750 // 2)
        self.root.geometry(f"+{x}+{y}")

        # Make the window content expand when resized
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

    # =========================================================================
    # STYLE DEFINITIONS (Color Palette & Font Sizes)
    # =========================================================================
    def _define_styles(self):
        """Defines the color theme and font styles used throughout the UI."""

        # --- Color Palette (dark theme) ---
        self.colors = {
            'bg':           '#1e1e2e',   # Main background (very dark blue-grey)
            'surface':      '#2a2a3e',   # Slightly lighter surface (panels)
            'surface2':     '#313145',   # Input/output box background
            'accent':       '#7c3aed',   # Purple accent (buttons)
            'accent_hover': '#6d28d9',   # Darker purple on hover
            'success':      '#10b981',   # Green (copy button)
            'danger':       '#ef4444',   # Red (clear button)
            'text':         '#e2e8f0',   # Primary text (light)
            'text_dim':     '#94a3b8',   # Dimmed/secondary text
            'border':       '#3f3f5a',   # Border color
            'highlight':    '#a78bfa',   # Light purple highlight
        }

        # --- Font Definitions ---
        self.fonts = {
            'title':    ('Segoe UI', 18, 'bold'),
            'subtitle': ('Segoe UI', 10),
            'label':    ('Segoe UI', 10, 'bold'),
            'body':     ('Consolas', 11),       # Monospace for text areas
            'button':   ('Segoe UI', 10, 'bold'),
            'stat':     ('Segoe UI', 9),
        }

        # --- Configure ttk (themed Tkinter) Styles ---
        style = ttk.Style()
        style.theme_use('clam')

        # Combobox (dropdown) styling
        style.configure('Custom.TCombobox',
            fieldbackground=self.colors['surface2'],
            background=self.colors['surface2'],
            foreground=self.colors['text'],
            arrowcolor=self.colors['accent'],
            bordercolor=self.colors['border'],
            lightcolor=self.colors['border'],
            darkcolor=self.colors['border'],
            selectbackground=self.colors['accent'],
            selectforeground='white',
            font=('Segoe UI', 10)
        )

    # =========================================================================
    # UI BUILDER — Creates all the visual widgets
    # =========================================================================
    def _build_ui(self):
        """Creates and arranges all GUI widgets."""
        c = self.colors
        f = self.fonts

        # --- OUTER FRAME (padding around everything) ---
        outer = tk.Frame(self.root, bg=c['bg'], padx=20, pady=15)
        outer.grid(row=0, column=0, sticky='nsew')
        outer.columnconfigure(0, weight=1)
        outer.rowconfigure(3, weight=1)   # Input area expands
        outer.rowconfigure(6, weight=1)   # Output area expands

        # ── TITLE SECTION ────────────────────────────────────────────────────
        title_frame = tk.Frame(outer, bg=c['bg'])
        title_frame.grid(row=0, column=0, sticky='ew', pady=(0, 15))

        tk.Label(title_frame, text="📝 Text Summarizer AI",
                 font=f['title'], bg=c['bg'], fg=c['highlight']
        ).pack(side='left')

        tk.Label(title_frame,
                 text="  Frequency-based Extractive Summarization · 100% Offline",
                 font=f['subtitle'], bg=c['bg'], fg=c['text_dim']
        ).pack(side='left', padx=(5, 0))

        # ── TOP CONTROLS (Length dropdown + File button) ─────────────────────
        controls_frame = tk.Frame(outer, bg=c['surface'], relief='flat',
                                  bd=0, padx=12, pady=10)
        controls_frame.grid(row=1, column=0, sticky='ew', pady=(0, 12))
        controls_frame.columnconfigure(3, weight=1)

        # Label: "Summary Length"
        tk.Label(controls_frame, text="Summary Length:",
                 font=f['label'], bg=c['surface'], fg=c['text']
        ).grid(row=0, column=0, padx=(0, 8), sticky='w')

        # Dropdown (Combobox) for length selection
        self.length_var = tk.StringVar(value="Medium (~40%)")
        length_options = ["Short (~20%)", "Medium (~40%)", "Long (~60%)"]
        self.length_combo = ttk.Combobox(
            controls_frame,
            textvariable=self.length_var,
            values=length_options,
            state='readonly',        # User can only select, not type
            width=18,
            style='Custom.TCombobox'
        )
        self.length_combo.grid(row=0, column=1, padx=(0, 20), sticky='w')

        # Divider label
        tk.Label(controls_frame, text="|",
                 font=f['label'], bg=c['surface'], fg=c['border']
        ).grid(row=0, column=2, padx=(0, 20))

        # Load File button
        self._make_button(
            controls_frame, "📂  Load .txt File",
            self._load_file, bg='#374151', hover='#4b5563',
            col=3, row=0, sticky='w'
        )

        # ── INPUT SECTION ─────────────────────────────────────────────────────
        # Label row
        input_label_row = tk.Frame(outer, bg=c['bg'])
        input_label_row.grid(row=2, column=0, sticky='ew', pady=(0, 4))

        tk.Label(input_label_row, text="✏️  Input Text",
                 font=f['label'], bg=c['bg'], fg=c['text']
        ).pack(side='left')

        # Word count label (updates live)
        self.input_word_label = tk.Label(input_label_row, text="0 words",
                                          font=f['stat'], bg=c['bg'],
                                          fg=c['text_dim'])
        self.input_word_label.pack(side='right')

        # Input Text Area with scrollbar
        input_frame = tk.Frame(outer, bg=c['border'], bd=1, relief='flat')
        input_frame.grid(row=3, column=0, sticky='nsew', pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)

        self.input_text = tk.Text(
            input_frame,
            font=f['body'],
            bg=c['surface2'],
            fg=c['text'],
            insertbackground=c['highlight'],   # Cursor color
            selectbackground=c['accent'],
            relief='flat',
            bd=8,
            wrap='word',                       # Wrap at word boundaries
            undo=True,                         # Enable Ctrl+Z undo
            padx=6, pady=6,
        )
        self.input_text.grid(row=0, column=0, sticky='nsew')

        # Vertical scrollbar for input
        input_scroll = tk.Scrollbar(input_frame, command=self.input_text.yview,
                                     bg=c['surface'], troughcolor=c['surface2'])
        input_scroll.grid(row=0, column=1, sticky='ns')
        self.input_text.configure(yscrollcommand=input_scroll.set)

        # Bind key release to update word count in real time
        self.input_text.bind('<KeyRelease>', self._update_input_count)

        # Placeholder text
        self._set_placeholder()

        # ── ACTION BUTTONS ────────────────────────────────────────────────────
        btn_frame = tk.Frame(outer, bg=c['bg'])
        btn_frame.grid(row=4, column=0, sticky='ew', pady=5)

        # Summarize button (main CTA)
        summarize_btn = tk.Button(
            btn_frame,
            text="⚡  SUMMARIZE",
            font=('Segoe UI', 12, 'bold'),
            bg=c['accent'],
            fg='white',
            activebackground=c['accent_hover'],
            activeforeground='white',
            relief='flat',
            bd=0,
            padx=28,
            pady=10,
            cursor='hand2',
            command=self._on_summarize
        )
        summarize_btn.pack(side='left', padx=(0, 10))
        self._add_hover(summarize_btn, c['accent'], c['accent_hover'])

        # Copy button
        self._make_button(btn_frame, "📋  Copy Summary",
                          self._copy_summary,
                          bg=c['success'], hover='#059669',
                          side='left', padx=(0, 10))

        # Clear button
        self._make_button(btn_frame, "🗑️  Clear All",
                          self._clear_all,
                          bg=c['danger'], hover='#dc2626',
                          side='left')

        # Stats label (shows after summarizing)
        self.stats_label = tk.Label(btn_frame, text="",
                                     font=f['stat'], bg=c['bg'],
                                     fg=c['text_dim'])
        self.stats_label.pack(side='right', padx=10)

        # ── OUTPUT SECTION ────────────────────────────────────────────────────
        output_label_row = tk.Frame(outer, bg=c['bg'])
        output_label_row.grid(row=5, column=0, sticky='ew', pady=(8, 4))

        tk.Label(output_label_row, text="💡  Summary Output",
                 font=f['label'], bg=c['bg'], fg=c['text']
        ).pack(side='left')

        self.output_word_label = tk.Label(output_label_row, text="",
                                           font=f['stat'], bg=c['bg'],
                                           fg=c['text_dim'])
        self.output_word_label.pack(side='right')

        # Output Text Area (read-only)
        output_frame = tk.Frame(outer, bg=c['border'], bd=1, relief='flat')
        output_frame.grid(row=6, column=0, sticky='nsew')
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)

        self.output_text = tk.Text(
            output_frame,
            font=f['body'],
            bg='#1a2235',              # Slightly different shade for distinction
            fg='#a8d8a8',              # Soft green text for output
            insertbackground=c['highlight'],
            selectbackground=c['accent'],
            relief='flat',
            bd=8,
            wrap='word',
            state='disabled',          # Read-only by default
            padx=6, pady=6,
        )
        self.output_text.grid(row=0, column=0, sticky='nsew')

        output_scroll = tk.Scrollbar(output_frame, command=self.output_text.yview,
                                      bg=c['surface'], troughcolor=c['surface2'])
        output_scroll.grid(row=0, column=1, sticky='ns')
        self.output_text.configure(yscrollcommand=output_scroll.set)

        # ── FOOTER ────────────────────────────────────────────────────────────
        tk.Label(outer,
                 text="Tip: Paste any article or paragraph above, then click Summarize.",
                 font=('Segoe UI', 9), bg=c['bg'], fg=c['text_dim']
        ).grid(row=7, column=0, sticky='w', pady=(8, 0))

    # =========================================================================
    # HELPER: Create a styled button
    # =========================================================================
    def _make_button(self, parent, text, command, bg, hover,
                     col=None, row=None, sticky=None, side=None, padx=0):
        """Creates a styled flat button with hover effect."""
        btn = tk.Button(
            parent,
            text=text,
            font=self.fonts['button'],
            bg=bg,
            fg='white',
            activebackground=hover,
            activeforeground='white',
            relief='flat',
            bd=0,
            padx=14,
            pady=7,
            cursor='hand2',
            command=command
        )
        if side is not None:
            btn.pack(side=side, padx=padx)
        else:
            btn.grid(row=row, column=col, sticky=sticky, padx=padx)

        self._add_hover(btn, bg, hover)
        return btn

    def _add_hover(self, widget, normal_bg, hover_bg):
        """Adds mouse-over color change to a button."""
        widget.bind('<Enter>', lambda e: widget.configure(bg=hover_bg))
        widget.bind('<Leave>', lambda e: widget.configure(bg=normal_bg))

    # =========================================================================
    # PLACEHOLDER TEXT
    # =========================================================================
    def _set_placeholder(self):
        """Inserts greyed-out placeholder text into the input box."""
        placeholder = (
            "Paste or type your article, paragraph, or text here...\n\n"
            "Example: Copy a news article, Wikipedia section, blog post,\n"
            "or any text you want to summarize."
        )
        self.input_text.insert('1.0', placeholder)
        self.input_text.configure(fg='#555577')

        # Remove placeholder on first click
        def on_focus_in(event):
            current = self.input_text.get('1.0', 'end-1c').strip()
            if current.startswith("Paste or type"):
                self.input_text.delete('1.0', 'end')
                self.input_text.configure(fg=self.colors['text'])

        self.input_text.bind('<FocusIn>', on_focus_in)

    # =========================================================================
    # EVENT HANDLERS
    # =========================================================================
    def _update_input_count(self, event=None):
        """Updates the word count label for the input box."""
        text = self.input_text.get('1.0', 'end-1c')
        words = len(text.split()) if text.strip() else 0
        self.input_word_label.configure(text=f"{words} words")

    def _get_length_key(self) -> str:
        """
        Converts the dropdown selection into the key used by summarize().
        E.g., "Medium (~40%)" → "medium"
        """
        selection = self.length_var.get()
        if 'Short' in selection:
            return 'short'
        elif 'Long' in selection:
            return 'long'
        else:
            return 'medium'

    def _on_summarize(self):
        """
        Called when the user clicks the SUMMARIZE button.
        Gets input text, calls the summarizer, displays the result.
        """
        # Get text from input box
        input_text = self.input_text.get('1.0', 'end-1c').strip()

        # Don't summarize placeholder text
        if not input_text or input_text.startswith("Paste or type"):
            messagebox.showwarning("No Input", "Please enter some text first!")
            return

        # Check minimum length
        if len(input_text.split()) < 10:
            messagebox.showwarning("Too Short",
                "Your text is too short to summarize.\nPlease enter at least 10 words.")
            return

        # Get selected length
        length = self._get_length_key()

        # Generate summary using our core module
        summary = summarize(input_text, length)

        # Display in output box
        self._set_output(summary)

        # Update stats
        in_words  = len(input_text.split())
        out_words = len(summary.split())
        reduction = round((1 - out_words / max(in_words, 1)) * 100, 1)

        self.stats_label.configure(
            text=f"↓ {in_words} → {out_words} words  |  {reduction}% reduction"
        )
        self.output_word_label.configure(text=f"{out_words} words")

    def _set_output(self, text: str):
        """
        Writes text to the output area.
        The output area is normally disabled (read-only), so we temporarily
        enable it, insert text, then disable it again.
        """
        self.output_text.configure(state='normal')   # Enable editing
        self.output_text.delete('1.0', 'end')        # Clear existing content
        self.output_text.insert('1.0', text)         # Insert new content
        self.output_text.configure(state='disabled') # Back to read-only

    def _load_file(self):
        """
        Opens a file dialog for the user to select a .txt file.
        Reads the file and loads its content into the input box.
        """
        filepath = filedialog.askopenfilename(
            title="Select a Text File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )

        if not filepath:
            return  # User cancelled the dialog

        content = read_text_file(filepath)

        if content.startswith("ERROR"):
            messagebox.showerror("File Error", content)
            return

        # Load content into input box
        self.input_text.configure(fg=self.colors['text'])
        self.input_text.delete('1.0', 'end')
        self.input_text.insert('1.0', content)

        self._update_input_count()

        filename = os.path.basename(filepath)
        word_count = len(content.split())
        messagebox.showinfo("File Loaded",
            f"✅ '{filename}' loaded successfully!\n{word_count} words found.")

    def _copy_summary(self):
        """Copies the summary text to the clipboard."""
        summary = self.output_text.get('1.0', 'end-1c').strip()

        if not summary:
            messagebox.showwarning("Nothing to Copy",
                "Please generate a summary first!")
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(summary)
        self.root.update()  # Needed to finalize clipboard on some systems
        messagebox.showinfo("Copied!", "✅ Summary copied to clipboard!")

    def _clear_all(self):
        """Clears both the input and output text areas."""
        # Clear input
        self.input_text.configure(fg=self.colors['text'])
        self.input_text.delete('1.0', 'end')

        # Clear output
        self.output_text.configure(state='normal')
        self.output_text.delete('1.0', 'end')
        self.output_text.configure(state='disabled')

        # Reset stats
        self.stats_label.configure(text="")
        self.input_word_label.configure(text="0 words")
        self.output_word_label.configure(text="")

        # Restore placeholder
        self._set_placeholder()


# =============================================================================
# ENTRY POINT
# =============================================================================
def main():
    """Creates the Tkinter window and starts the application."""
    root = tk.Tk()                         # Create main window
    app = TextSummarizerApp(root)          # Initialize our app
    root.mainloop()                        # Start the GUI event loop


if __name__ == '__main__':
    main()
