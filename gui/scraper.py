import tkinter as tk
from tkinter import filedialog, messagebox

import ttkbootstrap as ttk

from core.web_scraper import WebScraper


class ScraperPage(ttk.Frame):
    """Web Scraper Page"""

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.url = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):

        ttk.Label(
            self,
            text="🌐 Web Scraper",
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", pady=(0, 20))

        row = ttk.Frame(self)
        row.pack(fill="x")

        ttk.Entry(
            row,
            textvariable=self.url
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ttk.Button(
            row,
            text="Scrape",
            bootstyle="success",
            command=self.scrape
        ).pack(side="left")

        ttk.Button(
            row,
            text="Export",
            bootstyle="info",
            command=self.export_report
        ).pack(side="left", padx=10)

        ttk.Button(
            row,
            text="Clear",
            bootstyle="danger",
            command=self.clear
        ).pack(side="left")

        self.output = tk.Text(
            self,
            wrap="word",
            font=("Consolas", 10)
        )

        self.output.pack(
            fill="both",
            expand=True,
            pady=20
        )

    def scrape(self):

        url = self.url.get().strip()

        if not url:
            messagebox.showwarning(
                "Warning",
                "Enter a website URL."
            )
            return

        try:

            result = WebScraper.scrape(url)

            self.output.delete("1.0", tk.END)

            self.output.insert(
                tk.END,
                f"Title : {result['title']}\n\n"
            )

            self.output.insert(
                tk.END,
                f"URL : {result['url']}\n\n"
            )

            self.output.insert(
                tk.END,
                f"Images : {result['image_count']}\n"
            )

            self.output.insert(
                tk.END,
                f"Headings : {len(result['headings'])}\n"
            )

            self.output.insert(
                tk.END,
                f"Links : {len(result['links'])}\n\n"
            )

            self.output.insert(
                tk.END,
                "=" * 60 + "\n"
            )

            self.output.insert(
                tk.END,
                "HEADINGS\n\n"
            )

            for heading in result["headings"]:
                self.output.insert(
                    tk.END,
                    f"• {heading}\n"
                )

            self.output.insert(
                tk.END,
                "\n" + "=" * 60 + "\n"
            )

            self.output.insert(
                tk.END,
                "LINKS\n\n"
            )

            for link in result["links"]:
                self.output.insert(
                    tk.END,
                    link + "\n"
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def export_report(self):

        report = self.output.get("1.0", tk.END)

        if not report.strip():
            messagebox.showwarning(
                "Warning",
                "Nothing to export."
            )
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt")
            ]
        )

        if filename:

            with open(
                filename,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(report)

            messagebox.showinfo(
                "Success",
                "Report exported successfully."
            )

    def clear(self):

        self.url.set("")

        self.output.delete(
            "1.0",
            tk.END
        )