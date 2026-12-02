import json
import shutil
import subprocess
import tkinter as tk
from tkinter import ttk, messagebox


class GitHubBulkDeleteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GitHub Bulk Repository Manager")
        self.root.geometry("820x620")
        self.root.minsize(680, 480)

        self.repositories = []
        self.check_vars = {}

        self._build_ui()
        self._check_cli()

    def _build_ui(self):
        outer = ttk.Frame(self.root, padding=12)
        outer.pack(fill="both", expand=True)

        ttk.Label(
            outer,
            text="GitHub Bulk Repository Manager",
            font=("Segoe UI", 16, "bold")
        ).pack(anchor="w")

        ttk.Label(
            outer,
            text="Load your repositories, select the ones to remove, then confirm deletion.",
        ).pack(anchor="w", pady=(4, 10))

        toolbar = ttk.Frame(outer)
        toolbar.pack(fill="x", pady=(0, 8))

        ttk.Label(toolbar, text="GitHub owner / username:").pack(side="left")
        self.owner_var = tk.StringVar()
        ttk.Entry(toolbar, textvariable=self.owner_var, width=28).pack(
            side="left", padx=6
        )
        ttk.Button(toolbar, text="Load repositories", command=self.load_repositories).pack(
            side="left", padx=4
        )
        ttk.Button(toolbar, text="Select all", command=self.select_all).pack(
            side="left", padx=4
        )
        ttk.Button(toolbar, text="Clear selection", command=self.clear_selection).pack(
            side="left", padx=4
        )

        self.status_var = tk.StringVar(value="Not connected")
        ttk.Label(outer, textvariable=self.status_var).pack(anchor="w", pady=(0, 6))

        list_frame = ttk.LabelFrame(outer, text="Repositories", padding=8)
        list_frame.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(list_frame, highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.canvas.yview)
        self.rows_frame = ttk.Frame(self.canvas)

        self.rows_frame.bind(
            "<Configure>",
            lambda event: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.rows_frame, anchor="nw"
        )
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.bind(
            "<Configure>",
            lambda event: self.canvas.itemconfigure(self.canvas_window, width=event.width)
        )
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.canvas.bind_all(
            "<MouseWheel>",
            lambda event: self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        )

        bottom = ttk.Frame(outer)
        bottom.pack(fill="x", pady=(10, 6))

        self.selected_var = tk.StringVar(value="Selected: 0")
        ttk.Label(bottom, textvariable=self.selected_var).pack(side="left")
        ttk.Button(
            bottom,
            text="DELETE SELECTED REPOSITORIES",
            command=self.delete_selected
        ).pack(side="right")

        log_frame = ttk.LabelFrame(outer, text="Activity", padding=6)
        log_frame.pack(fill="x")
        self.log = tk.Text(log_frame, height=5, wrap="word", state="disabled")
        self.log.pack(fill="x")

    def log_message(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def run_gh(self, args):
        try:
            result = subprocess.run(
                ["gh"] + args,
                capture_output=True,
                text=True,
                timeout=120,
                check=False
            )
        except FileNotFoundError:
            raise RuntimeError(
                "GitHub CLI (gh) was not found. Install it from https://cli.github.com/ "
                "and reopen this application."
            )
        except subprocess.TimeoutExpired:
            raise RuntimeError("GitHub CLI timed out. Please try again.")

        if result.returncode != 0:
            detail = result.stderr.strip() or result.stdout.strip() or "Unknown error"
            raise RuntimeError(detail)
        return result.stdout

    def _check_cli(self):
        if not shutil.which("gh"):
            self.status_var.set("GitHub CLI not found — install GitHub CLI first.")
            self.log_message("Install GitHub CLI: https://cli.github.com/")
            return
        try:
            output = self.run_gh(["auth", "status"])
            self.status_var.set("GitHub CLI found. Authentication detected.")
            self.log_message("GitHub CLI is ready.")
        except RuntimeError as exc:
            self.status_var.set("Please sign in to GitHub CLI.")
            self.log_message(str(exc))
            self.log_message("Run: gh auth login")

    def load_repositories(self):
        owner = self.owner_var.get().strip()
        if not owner:
            messagebox.showwarning("Owner required", "Enter your GitHub username or organization.")
            return

        self.status_var.set("Loading repositories...")
        self.root.update_idletasks()

        try:
            raw = self.run_gh([
                "repo", "list", owner,
                "--limit", "1000",
                "--json", "nameWithOwner,isPrivate,description"
            ])
            repos = json.loads(raw)
        except (RuntimeError, json.JSONDecodeError) as exc:
            self.status_var.set("Could not load repositories.")
            messagebox.showerror("Load failed", str(exc))
            return

        self.repositories = repos
        self.check_vars.clear()

        for child in self.rows_frame.winfo_children():
            child.destroy()

        if not repos:
            ttk.Label(self.rows_frame, text="No repositories were returned.").pack(anchor="w")
        else:
            for repo in repos:
                full_name = repo.get("nameWithOwner", "")
                is_private = repo.get("isPrivate", False)
                description = repo.get("description") or ""
                var = tk.BooleanVar(value=False)
                self.check_vars[full_name] = var

                row = ttk.Frame(self.rows_frame)
                row.pack(fill="x", anchor="w", pady=2)

                ttk.Checkbutton(
                    row,
                    text=full_name,
                    variable=var,
                    command=self.update_selected_count
                ).pack(side="left")

                visibility = "Private" if is_private else "Public"
                ttk.Label(row, text=f"  [{visibility}]  {description[:90]}").pack(
                    side="left", padx=(4, 0)
                )

        self.status_var.set(f"Loaded {len(repos)} repositories for {owner}.")
        self.log_message(f"Loaded {len(repos)} repositories for {owner}.")
        self.update_selected_count()

    def update_selected_count(self):
        count = sum(var.get() for var in self.check_vars.values())
        self.selected_var.set(f"Selected: {count}")

    def select_all(self):
        for var in self.check_vars.values():
            var.set(True)
        self.update_selected_count()

    def clear_selection(self):
        for var in self.check_vars.values():
            var.set(False)
        self.update_selected_count()

    def delete_selected(self):
        selected = [name for name, var in self.check_vars.items() if var.get()]
        if not selected:
            messagebox.showinfo("Nothing selected", "Select at least one repository.")
            return

        preview = "\n".join(selected[:12])
        if len(selected) > 12:
            preview += f"\n...and {len(selected) - 12} more"

        confirmed = messagebox.askyesno(
            "Confirm permanent deletion",
            f"You are about to permanently delete {len(selected)} repository/repositories:\n\n"
            f"{preview}\n\n"
            "This cannot generally be undone. Continue?"
        )
        if not confirmed:
            return

        typed = tk.simpledialog.askstring(
            "Final confirmation",
            "Type DELETE to permanently delete the selected repositories:"
        )
        if typed != "DELETE":
            messagebox.showinfo("Cancelled", "Confirmation did not match. Nothing was deleted.")
            return

        deleted = []
        failed = []
        self.status_var.set("Deleting selected repositories...")
        self.root.update_idletasks()

        for full_name in selected:
            try:
                self.run_gh(["repo", "delete", full_name, "--yes"])
                deleted.append(full_name)
                self.log_message(f"DELETED: {full_name}")
                self.check_vars.pop(full_name, None)
            except RuntimeError as exc:
                failed.append((full_name, str(exc)))
                self.log_message(f"FAILED: {full_name} — {exc}")

        self.repositories = [
            repo for repo in self.repositories
            if repo.get("nameWithOwner") not in deleted
        ]
        for child in self.rows_frame.winfo_children():
            child.destroy()
        remaining = self.repositories
        for repo in remaining:
            full_name = repo.get("nameWithOwner", "")
            var = self.check_vars.get(full_name, tk.BooleanVar(value=False))
            self.check_vars[full_name] = var
            row = ttk.Frame(self.rows_frame)
            row.pack(fill="x", anchor="w", pady=2)
            ttk.Checkbutton(
                row, text=full_name, variable=var, command=self.update_selected_count
            ).pack(side="left")
            visibility = "Private" if repo.get("isPrivate") else "Public"
            ttk.Label(row, text=f"  [{visibility}]").pack(side="left")

        self.update_selected_count()
        self.status_var.set(f"Finished. Deleted: {len(deleted)} | Failed: {len(failed)}")
        message = f"Deleted: {len(deleted)}\nFailed: {len(failed)}"
        if failed:
            message += "\n\nSee the Activity section for error details."
        messagebox.showinfo("Deletion results", message)


if __name__ == "__main__":
    # Required for the final typed confirmation dialog.
    from tkinter import simpledialog
    root = tk.Tk()
    app = GitHubBulkDeleteApp(root)
    root.mainloop()
