# Web Search Engine App

A Python application with a GUI that searches the web and displays results just like Google. Built with Tkinter for the interface and DuckDuckGo Search API for accurate web results.

## Features

✅ **Clean Google-like Interface** - Simple search bar with an intuitive layout  
✅ **Accurate Web Results** - Uses DuckDuckGo for accurate, unbiased search results  
✅ **Clickable Results** - Click on any title or URL to open it in your browser  
✅ **Result Snippets** - Shows title, URL, and description preview like Google  
✅ **Responsive Design** - Scrollable results with hover effects  
✅ **Fast Searching** - Uses threading to keep the UI responsive  

## Installation

### 1. Install Python (if not already installed)
Download from [python.org](https://www.python.org/downloads/)

### 2. Install Required Packages
Open Command Prompt/PowerShell in the app directory and run:

```bash
pip install -r requirements.txt
```

Or manually install:
```bash
pip install duckduckgo-search
```

## Usage

### Method 1: Run from Command Line
```bash
python search_app.py
```

### Method 2: Create a Shortcut
1. Right-click on `search_app.py`
2. Select "Create shortcut"
3. Double-click the shortcut to run

## How to Use the App

1. **Enter your search query** in the search bar
2. **Press Enter or click "Search"** to search
3. **Click any result** to open it in your browser
4. **Use "Clear"** to clear the current results

## System Requirements

- **Python 3.7+**
- **Windows/Mac/Linux** (any OS that supports Python)
- **Internet Connection** (required for searching)

## Troubleshooting

**Problem:** "ModuleNotFoundError: No module named 'duckduckgo_search'"
- **Solution:** Run `pip install duckduckgo-search` again

**Problem:** App is slow when searching
- **Solution:** This is normal - DuckDuckGo can take a few seconds depending on your internet connection

**Problem:** No results found
- **Solution:** Check your internet connection and try a different search query

## How It Works

1. The app uses **DuckDuckGo Search** to fetch accurate web results
2. Results are displayed with title, URL, and snippet preview
3. All searches are performed in a background thread to keep the UI responsive
4. Click any link to open it in your default browser

## Customization

You can modify the following in `search_app.py`:
- **Window size:** Change `self.root.geometry("900x700")` to your preferred size
- **Number of results:** Change `max_results=10` to show more/fewer results
- **Font sizes:** Modify the `font` parameters in labels
- **Colors:** Change the color values (e.g., `#1f2937`, `#0066cc`)

Enjoy your web searches! 🔍
