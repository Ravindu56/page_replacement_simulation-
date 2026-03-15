# Assignments 01 - Page Replacement Algorithms Simulator - GUI
# 2022/E/033 - DAYARATHNA D.D.R.N.
# 2022/E/042 - RANASINGHE G.D.P.D.

import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque, OrderedDict, defaultdict


# ----------------- Core Algorithms ----------------- #

class PageReplacementSimulator:
    def __init__(self, num_frames):
        self.num_frames = num_frames
        self.results = {}

    def fifo(self, reference_string):
        frames = []
        page_faults = 0
        hits = 0
        details = []
        queue = deque()

        for page in reference_string:
            if page in frames:
                hits += 1
                status = "HIT"
            else:
                page_faults += 1
                status = "FAULT"

                if len(frames) < self.num_frames:
                    frames.append(page)
                    queue.append(page)
                else:
                    victim = queue.popleft()
                    frames[frames.index(victim)] = page
                    queue.append(page)

            details.append({
                "page": page,
                "frames": frames.copy(),
                "status": status
            })

        return {
            "algorithm": "FIFO",
            "page_faults": page_faults,
            "hits": hits,
            "hit_ratio": (hits / len(reference_string)) * 100 if reference_string else 0,
            "details": details
        }

    def lru(self, reference_string):
        frames = OrderedDict()
        page_faults = 0
        hits = 0
        details = []

        for page in reference_string:
            if page in frames:
                hits += 1
                status = "HIT"
                frames.move_to_end(page)
            else:
                page_faults += 1
                status = "FAULT"
                if len(frames) < self.num_frames:
                    frames[page] = True
                else:
                    frames.popitem(last=False)
                    frames[page] = True

            details.append({
                "page": page,
                "frames": list(frames.keys()),
                "status": status
            })

        return {
            "algorithm": "LRU",
            "page_faults": page_faults,
            "hits": hits,
            "hit_ratio": (hits / len(reference_string)) * 100 if reference_string else 0,
            "details": details
        }

    def lfu(self, reference_string):
        frames = []
        frequency = defaultdict(int)
        page_faults = 0
        hits = 0
        details = []

        for page in reference_string:
            frequency[page] += 1

            if page in frames:
                hits += 1
                status = "HIT"
            else:
                page_faults += 1
                status = "FAULT"

                if len(frames) < self.num_frames:
                    frames.append(page)
                else:
                    min_freq = float("inf")
                    victim = None
                    for fp in frames:
                        if frequency[fp] < min_freq:
                            min_freq = frequency[fp]
                            victim = fp
                    frames[frames.index(victim)] = page

            details.append({
                "page": page,
                "frames": frames.copy(),
                "status": status
            })

        return {
            "algorithm": "LFU",
            "page_faults": page_faults,
            "hits": hits,
            "hit_ratio": (hits / len(reference_string)) * 100 if reference_string else 0,
            "details": details
        }

    def mfu(self, reference_string):
        frames = []
        frequency = defaultdict(int)
        page_faults = 0
        hits = 0
        details = []

        for page in reference_string:
            frequency[page] += 1

            if page in frames:
                hits += 1
                status = "HIT"
            else:
                page_faults += 1
                status = "FAULT"

                if len(frames) < self.num_frames:
                    frames.append(page)
                else:
                    max_freq = -1
                    victim = None
                    for fp in frames:
                        if frequency[fp] > max_freq:
                            max_freq = frequency[fp]
                            victim = fp
                    frames[frames.index(victim)] = page

            details.append({
                "page": page,
                "frames": frames.copy(),
                "status": status
            })

        return {
            "algorithm": "MFU",
            "page_faults": page_faults,
            "hits": hits,
            "hit_ratio": (hits / len(reference_string)) * 100 if reference_string else 0,
            "details": details
        }

    def run_all(self, reference_string):
        self.results = {}
        self.results["FIFO"] = self.fifo(reference_string)
        self.results["LRU"] = self.lru(reference_string)
        self.results["LFU"] = self.lfu(reference_string)
        self.results["MFU"] = self.mfu(reference_string)

        best = min(self.results.items(), key=lambda x: x[1]["page_faults"])
        return best[0]  # best algorithm name


# ----------------- Tkinter GUI ----------------- #

class PageReplacementGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Page Replacement Algorithms Simulator - GUI")
        self.root.geometry("900x600")

        # Top frame for inputs
        input_frame = tk.LabelFrame(root, text="Input", padx=10, pady=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        # Reference string label + entry
        tk.Label(input_frame, text="Reference String:").grid(row=0, column=0, sticky="w")
        self.ref_entry = tk.Entry(input_frame, width=70)
        self.ref_entry.grid(row=0, column=1, columnspan=3, padx=5, pady=5, sticky="w")
        self.ref_entry.insert(0, "7 0 1 2 0 3 0 4 2 3 0 3 0 3 2 1 2 0 1 7 0 1")

        # Frames label + entry
        tk.Label(input_frame, text="Number of Frames:").grid(row=1, column=0, sticky="w")
        self.frames_entry = tk.Entry(input_frame, width=10)
        self.frames_entry.grid(row=1, column=1, sticky="w")
        self.frames_entry.insert(0, "3")

        # Run button
        self.run_button = tk.Button(input_frame, text="Run Simulation", command=self.run_simulation)
        self.run_button.grid(row=1, column=2, padx=10, pady=5, sticky="w")

        # Best algorithm label
        self.best_label = tk.Label(input_frame, text="Best Algorithm: -", fg="blue", font=("Arial", 10, "bold"))
        self.best_label.grid(row=1, column=3, sticky="e")

        # Middle frame for summary results
        summary_frame = tk.LabelFrame(root, text="Summary (All Algorithms)", padx=10, pady=10)
        summary_frame.pack(fill="x", padx=10, pady=5)

        columns = ("Algorithm", "Page Faults", "Hits", "Hit Ratio")
        self.summary_table = ttk.Treeview(summary_frame, columns=columns, show="headings", height=4)
        for col in columns:
            self.summary_table.heading(col, text=col)
            self.summary_table.column(col, width=120, anchor="center")
        self.summary_table.pack(fill="x")

        # Dropdown to choose algorithm for details
        details_select_frame = tk.Frame(root)
        details_select_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(details_select_frame, text="Show details for:").pack(side="left")
        self.algo_var = tk.StringVar(value="FIFO")
        self.algo_menu = ttk.Combobox(details_select_frame, textvariable=self.algo_var,
                                      values=["FIFO", "LRU", "LFU", "MFU"], width=10, state="readonly")
        self.algo_menu.pack(side="left", padx=5)
        tk.Button(details_select_frame, text="Show Details", command=self.show_details).pack(side="left", padx=5)

        # Bottom frame for step-by-step details
        details_frame = tk.LabelFrame(root, text="Step-by-step Execution", padx=10, pady=10)
        details_frame.pack(fill="both", expand=True, padx=10, pady=5)

        details_columns = ("Step", "Page", "Status", "Frames")
        self.details_table = ttk.Treeview(details_frame, columns=details_columns, show="headings")
        for col in details_columns:
            self.details_table.heading(col, text=col)
            if col == "Frames":
                self.details_table.column(col, width=400, anchor="w")
            else:
                self.details_table.column(col, width=80, anchor="center")
        self.details_table.pack(fill="both", expand=True)

        # Storage for results
        self.sim_results = {}

    def parse_reference_string(self, text):
        # Accept space- or comma-separated integers
        text = text.replace(",", " ")
        parts = [p for p in text.split() if p.strip() != ""]
        return [int(p) for p in parts]

    def run_simulation(self):
        ref_text = self.ref_entry.get().strip()
        frames_text = self.frames_entry.get().strip()

        if not ref_text:
            messagebox.showerror("Error", "Please enter a reference string.")
            return

        try:
            reference = self.parse_reference_string(ref_text)
        except ValueError:
            messagebox.showerror("Error", "Reference string must contain only integers.")
            return

        try:
            num_frames = int(frames_text)
            if num_frames <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Number of frames must be a positive integer.")
            return

        simulator = PageReplacementSimulator(num_frames)
        best_algo = simulator.run_all(reference)
        self.sim_results = simulator.results

        # Update best algorithm label
        best_info = self.sim_results[best_algo]
        self.best_label.config(
            text=f"Best Algorithm: {best_algo}  (Faults: {best_info['page_faults']}, Hit Ratio: {best_info['hit_ratio']:.2f}%)"
        )

        # Update summary table
        for row in self.summary_table.get_children():
            self.summary_table.delete(row)

        for name, res in self.sim_results.items():
            self.summary_table.insert(
                "", "end",
                values=(
                    name,
                    res["page_faults"],
                    res["hits"],
                    f"{res['hit_ratio']:.2f}%"
                )
            )

        # By default, show details for best algo
        self.algo_var.set(best_algo)
        self.show_details()

    def show_details(self):
        algo = self.algo_var.get()
        if algo not in self.sim_results:
            return

        res = self.sim_results[algo]

        # Clear existing rows
        for row in self.details_table.get_children():
            self.details_table.delete(row)

        # Insert new details
        for i, step in enumerate(res["details"], start=1):
            frames_str = "[" + ", ".join(str(p) for p in step["frames"]) + "]"
            self.details_table.insert(
                "", "end",
                values=(i, step["page"], step["status"], frames_str)
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = PageReplacementGUI(root)
    root.mainloop()