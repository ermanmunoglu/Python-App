import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import webbrowser
from ddgs import DDGS
from urllib.parse import urlparse

class SearchApp:
    # Color schemes
    LIGHT_THEME = {
        'bg': '#f5f5f5',
        'header_bg': 'white',
        'title_fg': '#1f2937',
        'result_bg': 'white',
        'text_fg': '#1f2937',
        'url_fg': '#006621',
        'snippet_fg': '#4d5156',
        'status_fg': '#666',
        'bar_bg': '#f0f0f0',
        'accent': '#0066cc'
    }
    
    DARK_THEME = {
        'bg': '#1a1a1a',
        'header_bg': '#2d2d2d',
        'title_fg': '#e0e0e0',
        'result_bg': '#2d2d2d',
        'text_fg': '#e0e0e0',
        'url_fg': '#66bb6a',
        'snippet_fg': '#b0b0b0',
        'status_fg': '#999',
        'bar_bg': '#3d3d3d',
        'accent': '#66bb6a'
    }
    
    def __init__(self, root):
        self.root = root
        self.root.title("Web Search Engine")
        self.root.geometry("900x700")
        self.is_dark_mode = False
        self.current_theme = self.LIGHT_THEME
        self.root.configure(bg=self.current_theme['bg'])
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Search.TButton', font=('Arial', 11))
        
        # Header Frame
        self.header_frame = tk.Frame(root, bg=self.current_theme['header_bg'], relief=tk.FLAT)
        self.header_frame.pack(fill=tk.X, padx=0, pady=0)
        
        self.title = tk.Label(self.header_frame, text="🔍 Web Search", font=('Arial', 24, 'bold'), 
                             bg=self.current_theme['header_bg'], fg=self.current_theme['title_fg'])
        self.title.pack(pady=15)
        
        # Search Frame
        self.search_frame = tk.Frame(root, bg=self.current_theme['header_bg'])
        self.search_frame.pack(fill=tk.X, padx=20, pady=15)
        
        # Search bar container (to mimic Google's search bar design)
        self.bar_frame = tk.Frame(self.search_frame, bg=self.current_theme['bar_bg'], relief=tk.FLAT, bd=1, 
                                   highlightthickness=2, highlightbackground=self.current_theme['accent'])
        self.bar_frame.pack(fill=tk.X, padx=0, pady=0)
        
        self.search_entry = tk.Entry(self.bar_frame, font=('Arial', 15), fg=self.current_theme['text_fg'], 
                                     bg=self.current_theme['bar_bg'], border=0, relief=tk.FLAT)
        self.search_entry.pack(fill=tk.BOTH, padx=15, pady=12, expand=True)
        self.search_entry.bind('<Return>', lambda e: self.perform_search())
        
        # Button Frame
        self.button_frame = tk.Frame(root, bg=self.current_theme['header_bg'])
        self.button_frame.pack(fill=tk.X, padx=20, pady=10)
        
        search_button = ttk.Button(self.button_frame, text="Search", command=self.perform_search, style='Search.TButton')
        search_button.pack(side=tk.LEFT, padx=5)
        
        clear_button = ttk.Button(self.button_frame, text="Clear", command=self.clear_results, style='Search.TButton')
        clear_button.pack(side=tk.LEFT, padx=5)
        
        theme_button = ttk.Button(self.button_frame, text="🌙 Dark Mode", command=self.toggle_theme, style='Search.TButton')
        theme_button.pack(side=tk.LEFT, padx=5)
        self.theme_button = theme_button
        
        self.status_label = tk.Label(self.button_frame, text="", font=('Arial', 10), 
                                    bg=self.current_theme['header_bg'], fg=self.current_theme['status_fg'])
        self.status_label.pack(side=tk.LEFT, padx=10)
        
        # Results Frame with scrollbar
        self.results_frame = tk.Frame(root, bg=self.current_theme['bg'])
        self.results_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Canvas with scrollbar for results
        self.canvas = tk.Canvas(self.results_frame, bg=self.current_theme['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.results_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=self.current_theme['bg'])
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mouse wheel
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        
        self.search_entry.focus()
        
    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def perform_search(self):
        query = self.search_entry.get().strip()
        
        if not query:
            messagebox.showwarning("Warning", "Please enter a search query!")
            return
        
        # Clear previous results
        self.clear_results()
        self.status_label.config(text="Searching...", fg="#0066cc")
        self.root.update()
        
        # Run search in background thread
        search_thread = threading.Thread(target=self._search_thread, args=(query,), daemon=True)
        search_thread.start()
    
    def _search_thread(self, query):
        try:
            # Perform search using DuckDuckGo
            results = DDGS().text(query, max_results=10)
            
            # Update GUI in main thread
            self.root.after(0, self._display_results, results, query)
        except Exception as e:
            self.root.after(0, self._show_error, str(e))
    
    def _display_results(self, results, query):
        if not results:
            self.status_label.config(text="No results found", fg="#d32f2f")
            messagebox.showinfo("No Results", f"No results found for '{query}'")
            return
        
        # Title for results
        title_label = tk.Label(self.scrollable_frame, text=f"Results for '{query}'", 
                              font=('Arial', 16, 'bold'), bg=self.current_theme['bg'], 
                              fg=self.current_theme['title_fg'], justify=tk.LEFT)
        title_label.pack(anchor=tk.W, padx=20, pady=(15, 10))
        
        result_count = tk.Label(self.scrollable_frame, text=f"About {len(results)} results", 
                               font=('Arial', 12), bg=self.current_theme['bg'], 
                               fg=self.current_theme['snippet_fg'])
        result_count.pack(anchor=tk.W, padx=20, pady=(0, 20))
        
        # Display each result
        for idx, result in enumerate(results):
            self._create_result_widget(result, idx + 1)
        
        self.status_label.config(text=f"Found {len(results)} results", fg=self.current_theme['accent'])
    
    def _create_result_widget(self, result, index):
        # Container for each result
        result_frame = tk.Frame(self.scrollable_frame, bg=self.current_theme['result_bg'], relief=tk.FLAT)
        result_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        # Extract domain from URL
        try:
            domain = urlparse(result['href']).netloc.replace('www.', '')
        except:
            domain = result['href']
        
        # URL label (green, like Google)
        url_label = tk.Label(result_frame, text=domain, font=('Arial', 10), 
                            bg=self.current_theme['result_bg'], fg=self.current_theme['url_fg'], cursor="hand2")
        url_label.pack(anchor=tk.W, pady=(10, 2))
        url_label.bind('<Button-1>', lambda e, url=result['href']: webbrowser.open(url))
        url_label.bind('<Enter>', lambda e, label=url_label: label.config(fg=self.current_theme['accent'], underline=True))
        url_label.bind('<Leave>', lambda e, label=url_label: label.config(fg=self.current_theme['url_fg'], underline=False))
        
        # Title (clickable like Google)
        title_label = tk.Label(result_frame, text=result['title'], font=('Arial', 13, 'bold'),
                              bg=self.current_theme['result_bg'], fg=self.current_theme['text_fg'], 
                              cursor="hand2", wraplength=800, justify=tk.LEFT)
        title_label.pack(anchor=tk.W, pady=(2, 5))
        title_label.bind('<Button-1>', lambda e, url=result['href']: webbrowser.open(url))
        title_label.bind('<Enter>', lambda e, label=title_label: label.config(fg=self.current_theme['accent'], underline=True))
        title_label.bind('<Leave>', lambda e, label=title_label: label.config(fg=self.current_theme['text_fg'], underline=False))
        
        # Snippet (gray text like Google)
        snippet_text = result['body'][:250]  # Limit snippet length
        if len(result['body']) > 250:
            snippet_text += "..."
        
        snippet_label = tk.Label(result_frame, text=snippet_text, font=('Arial', 11),
                                bg=self.current_theme['result_bg'], fg=self.current_theme['snippet_fg'], 
                                wraplength=800, justify=tk.LEFT)
        snippet_label.pack(anchor=tk.W, pady=(5, 10))
        
        # Hover effect
        hover_bg = '#f0f0f0' if not self.is_dark_mode else '#3d3d3d'
        for widget in [result_frame, url_label, title_label, snippet_label]:
            widget.bind('<Enter>', lambda e, frame=result_frame, bg=hover_bg: frame.config(bg=bg))
            widget.bind('<Leave>', lambda e, frame=result_frame: frame.config(bg=self.current_theme['result_bg']))
    
    def _show_error(self, error_msg):
        self.status_label.config(text=f"Error: {error_msg[:40]}", fg="#d32f2f")
        messagebox.showerror("Search Error", f"An error occurred:\n{error_msg}")
    
    def toggle_theme(self):
        """Toggle between light and dark mode"""
        self.is_dark_mode = not self.is_dark_mode
        self.current_theme = self.DARK_THEME if self.is_dark_mode else self.LIGHT_THEME
        
        # Update theme button text
        self.theme_button.config(text="☀️ Light Mode" if self.is_dark_mode else "🌙 Dark Mode")
        
        # Update main window
        self.root.configure(bg=self.current_theme['bg'])
        
        # Update frames
        self.header_frame.config(bg=self.current_theme['header_bg'])
        self.search_frame.config(bg=self.current_theme['header_bg'])
        self.bar_frame.config(bg=self.current_theme['bar_bg'], highlightbackground=self.current_theme['accent'])
        self.button_frame.config(bg=self.current_theme['header_bg'])
        self.results_frame.config(bg=self.current_theme['bg'])
        self.canvas.config(bg=self.current_theme['bg'])
        self.scrollable_frame.config(bg=self.current_theme['bg'])
        
        # Update labels
        self.title.config(bg=self.current_theme['header_bg'], fg=self.current_theme['title_fg'])
        self.search_entry.config(fg=self.current_theme['text_fg'], bg=self.current_theme['bar_bg'])
        self.status_label.config(bg=self.current_theme['header_bg'], fg=self.current_theme['status_fg'])
        
        # Refresh results display
        self.clear_results()
    
    def clear_results(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.status_label.config(text="")
        self.search_entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = SearchApp(root)
    root.mainloop()
