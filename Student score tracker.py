

class ScoreTracker:
    def __init__(self, filename="scores.json"):
        self.filename = filename
        # 7. Load records on start
        try:
            with open(self.filename, 'r') as f: self.data = json.load(f)
        except: self.data = {}

    def save(self): # 6. Save to file
        with open(self.filename, 'w') as f: json.dump(self.data, f)

    def stats(self): # 5. Statistics
        if not self.data: return "No data."
        scores = list(self.data.values())
        return f"Avg: {sum(scores)/len(scores):.2f} | High: {max(scores)} | Low: {min(scores)}"

# --- Main Program Loop ---
tracker = ScoreTracker()

while True:
    cmd = input("\n1:Add/Upd 2:View 3:Del 4:Stats 5:Exit\n> ")
    
    if cmd == '1': # 1 & 3. Add/Update
        name, score = input("Name: "), float(input("Score: "))
        tracker.data[name] = score
        tracker.save()
    elif cmd == '2': # 2. View all
        for n, s in tracker.data.items(): print(f"{n}: {s}")
    elif cmd == '3': # 4. Delete
        name = input("Name to delete: ")
        if tracker.data.pop(name, None): tracker.save()
    elif cmd == '4':
        print(tracker.stats())
    elif cmd == '5':
        break