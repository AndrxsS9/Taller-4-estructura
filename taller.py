
import tkinter as tk
from tkinter import messagebox
from collections import deque

class Order:
    def __init__(self, code, category):
        self.code = code
        self.category = category


class OrderManager:
    def __init__(self):
        self.pending = deque()      
        self.classified = []        
        self.dispatched = []        

    def add_order(self, code, category):
        order = Order(code, category)
        self.pending.append(order)

    def classify(self):
        self.classified = list(self.pending)
        self.classified.sort(key=lambda o: o.category)

    def dispatch(self, code):
        for order in self.pending:
            if order.code == code:
                self.dispatched.append(order)
                self.pending.remove(order)
                return True
        return False


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Amazon Hub Simulator")
        self.root.geometry("800x600")

 
        self.BG_COLOR = "#1E1E1E"
        self.TEXT_COLOR = "#D4D4D4"
        self.BUTTON_COLOR = "#007ACC"
        self.BUTTON_TEXT = "#FFFFFF"
        self.FRAME_COLOR = "#3C3C3C"

        self.root.config(bg=self.BG_COLOR)


        self.manager = OrderManager()


        self.create_widgets()
        self.update_lists()

    def create_widgets(self):

        input_frame = tk.Frame(self.root, bg=self.FRAME_COLOR, padx=10, pady=10)
        input_frame.pack(side="top", fill="x", padx=10, pady=10)

        tk.Label(input_frame, text="Code:", bg=self.FRAME_COLOR, fg=self.TEXT_COLOR).grid(row=0, column=0)
        tk.Label(input_frame, text="Category:", bg=self.FRAME_COLOR, fg=self.TEXT_COLOR).grid(row=1, column=0)

        self.code_entry = tk.Entry(input_frame)
        self.category_entry = tk.Entry(input_frame)
        self.code_entry.grid(row=0, column=1, pady=2)
        self.category_entry.grid(row=1, column=1, pady=2)

        tk.Button(input_frame, text="Add Order", bg=self.BUTTON_COLOR, fg=self.BUTTON_TEXT,
                  command=self.add_order_ui).grid(row=2, column=0, columnspan=2, pady=5)

 
        lists_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        lists_frame.pack(fill="both", expand=True, padx=10, pady=10)

        pending_frame = tk.LabelFrame(lists_frame, text="Pending Orders", bg=self.BG_COLOR, fg=self.TEXT_COLOR)
        pending_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        self.pending_listbox = tk.Listbox(pending_frame, bg=self.FRAME_COLOR, fg=self.TEXT_COLOR)
        self.pending_listbox.pack(fill="both", expand=True, padx=5, pady=5)


        classified_frame = tk.LabelFrame(lists_frame, text="Classified Orders", bg=self.BG_COLOR, fg=self.TEXT_COLOR)
        classified_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        self.classified_listbox = tk.Listbox(classified_frame, bg=self.FRAME_COLOR, fg=self.TEXT_COLOR)
        self.classified_listbox.pack(fill="both", expand=True, padx=5, pady=5)

        dispatched_frame = tk.LabelFrame(lists_frame, text="Dispatched Orders", bg=self.BG_COLOR, fg=self.TEXT_COLOR)
        dispatched_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        self.dispatched_listbox = tk.Listbox(dispatched_frame, bg=self.FRAME_COLOR, fg=self.TEXT_COLOR)
        self.dispatched_listbox.pack(fill="both", expand=True, padx=5, pady=5)

        button_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        button_frame.pack(fill="x", padx=10, pady=5)

        tk.Button(button_frame, text="Classify Orders", bg=self.BUTTON_COLOR, fg=self.BUTTON_TEXT,
                  command=self.classify_ui).pack(side="left", padx=5)
        tk.Button(button_frame, text="Dispatch Order", bg=self.BUTTON_COLOR, fg=self.BUTTON_TEXT,
                  command=self.dispatch_ui).pack(side="left", padx=5)
        tk.Button(button_frame, text="Reset Simulation", bg=self.BUTTON_COLOR, fg=self.BUTTON_TEXT,
                  command=self.reset_ui).pack(side="right", padx=5)
        tk.Button(button_frame, text="Clear All", bg="#CC0000", fg=self.BUTTON_TEXT,
                  command=self.clear_all_ui).pack(side="right", padx=5)


    def add_order_ui(self):
        code = self.code_entry.get()
        category = self.category_entry.get()
        if code and category:
            self.manager.add_order(code, category)
            messagebox.showinfo("Added", f"Order {code} added to the queue")
            self.update_lists()
            self.clear_entries()
        else:
            messagebox.showwarning("Error", "All fields are required")

    def classify_ui(self):
        self.manager.classify()
        self.update_lists()

    def dispatch_ui(self):
        selected = self.pending_listbox.curselection()
        if not selected:
            messagebox.showwarning("Error", "Select an order to dispatch")
            return
        index = selected[0]
        text = self.pending_listbox.get(index)
        code = text.split(" ")[0]
        if self.manager.dispatch(code):
            messagebox.showinfo("Dispatched", f"Order {code} dispatched")
            self.update_lists()

    def reset_ui(self):
        self.manager = OrderManager()
        self.update_lists()

    def clear_all_ui(self):
        if messagebox.askyesno("Confirm", "Do you really want to clear all orders?"):
            self.manager = OrderManager()
            self.update_lists()


    def update_lists(self):

        self.pending_listbox.delete(0, tk.END)
        for o in self.manager.pending:
            self.pending_listbox.insert(tk.END, f"{o.code} ({o.category})")

        self.classified_listbox.delete(0, tk.END)
        for o in self.manager.classified:
            self.classified_listbox.insert(tk.END, f"{o.code} ({o.category})")


        self.dispatched_listbox.delete(0, tk.END)
        for o in self.manager.dispatched:
            self.dispatched_listbox.insert(tk.END, f"{o.code} ({o.category})")

    def clear_entries(self):
        self.code_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()