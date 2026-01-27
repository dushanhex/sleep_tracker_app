import json
import os
from datetime import datetime, timedelta
import statistics

class SleepTracker:
    def __init__(self):
        self.filename = "sleep_data.json"
        self.load_data()
    
    def load_data(self):
        """Load sleep data from file"""
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                self.sleep_records = json.load(f)
        else:
            self.sleep_records = []
    
    def save_data(self):
        """Save sleep data to file"""
        with open(self.filename, 'w') as f:
            json.dump(self.sleep_records, f, indent=4)
    
    def add_sleep_entry(self):
        """Add a new sleep entry"""
        print("\n--- Add Sleep Entry ---")
        date = input("Date (YYYY-MM-DD) or press Enter for today: ").strip()
        
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        try:
            # Validate date format
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format!")
            return
        
        bedtime = input("Bedtime (HH:MM in 24-hour format, e.g., 22:30): ").strip()
        wake_time = input("Wake time (HH:MM in 24-hour format, e.g., 06:30): ").strip()
        
        try:
            # Calculate sleep duration
            bed = datetime.strptime(bedtime, "%H:%M")
            wake = datetime.strptime(wake_time, "%H:%M")
            
            # Handle overnight sleep
            if wake < bed:
                wake += timedelta(days=1)
            
            duration = (wake - bed).total_seconds() / 3600  # Convert to hours
            
            quality = input("Sleep quality (1-10): ").strip()
            quality = int(quality)
            
            if quality < 1 or quality > 10:
                print("Quality must be between 1 and 10!")
                return
            
            notes = input("Notes (optional): ").strip()
            
            entry = {
                "date": date,
                "bedtime": bedtime,
                "wake_time": wake_time,
                "duration": round(duration, 2),
                "quality": quality,
                "notes": notes
            }
            
            self.sleep_records.append(entry)
            self.save_data()
            print(f"\n✓ Sleep entry added! Duration: {duration:.2f} hours")
            
        except ValueError:
            print("Invalid input format!")
    
    def view_all_entries(self):
        """Display all sleep entries"""
        if not self.sleep_records:
            print("\nNo sleep records found.")
            return
        
        print("\n" + "="*70)
        print("ALL SLEEP RECORDS")
        print("="*70)
        
        for i, record in enumerate(self.sleep_records, 1):
            print(f"\n{i}. Date: {record['date']}")
            print(f"   Bedtime: {record['bedtime']} | Wake: {record['wake_time']}")
            print(f"   Duration: {record['duration']} hours | Quality: {record['quality']}/10")
            if record['notes']:
                print(f"   Notes: {record['notes']}")
        print("="*70)
    
    def view_statistics(self):
        """Display sleep statistics"""
        if not self.sleep_records:
            print("\nNo sleep records found.")
            return
        
        durations = [r['duration'] for r in self.sleep_records]
        qualities = [r['quality'] for r in self.sleep_records]
        
        print("\n" + "="*70)
        print("SLEEP STATISTICS")
        print("="*70)
        print(f"Total nights tracked: {len(self.sleep_records)}")
        print(f"\nSleep Duration:")
        print(f"  Average: {statistics.mean(durations):.2f} hours")
        print(f"  Minimum: {min(durations):.2f} hours")
        print(f"  Maximum: {max(durations):.2f} hours")
        
        print(f"\nSleep Quality:")
        print(f"  Average: {statistics.mean(qualities):.2f}/10")
        print(f"  Minimum: {min(qualities)}/10")
        print(f"  Maximum: {max(qualities)}/10")
        
        # Weekly average (last 7 days)
        recent = self.sleep_records[-7:]
        if len(recent) >= 1:
            recent_duration = statistics.mean([r['duration'] for r in recent])
            recent_quality = statistics.mean([r['quality'] for r in recent])
            print(f"\nLast {len(recent)} days average:")
            print(f"  Duration: {recent_duration:.2f} hours")
            print(f"  Quality: {recent_quality:.2f}/10")
        
        print("="*70)
    
    def view_sleep_chart(self):
        """Display a simple text-based chart"""
        if not self.sleep_records:
            print("\nNo sleep records found.")
            return
        
        print("\n" + "="*70)
        print("SLEEP DURATION CHART (Last 14 days)")
        print("="*70)
        
        recent = self.sleep_records[-14:]
        
        for record in recent:
            date = record['date']
            duration = record['duration']
            quality = record['quality']
            
            # Create bar visualization
            bar_length = int(duration * 2)  # Scale for display
            bar = "█" * bar_length
            
            # Color indicator based on quality
            if quality >= 8:
                indicator = "😊"
            elif quality >= 5:
                indicator = "😐"
            else:
                indicator = "😴"
            
            print(f"{date} | {bar} {duration:.1f}h {indicator}")
        
        print("="*70)
        print("Goal: 7-9 hours per night")
        print("="*70)
    
    def delete_entry(self):
        """Delete a sleep entry"""
        if not self.sleep_records:
            print("\nNo sleep records found.")
            return
        
        self.view_all_entries()
        try:
            index = int(input("\nEnter the number of the entry to delete (0 to cancel): "))
            if index == 0:
                return
            
            if 1 <= index <= len(self.sleep_records):
                deleted = self.sleep_records.pop(index - 1)
                self.save_data()
                print(f"\n✓ Deleted entry for {deleted['date']}")
            else:
                print("Invalid entry number!")
        except ValueError:
            print("Invalid input!")
    
    def run(self):
        """Main application loop"""
        while True:
            print("\n" + "="*70)
            print("SLEEP TRACKER APP")
            print("="*70)
            print("1. Add sleep entry")
            print("2. View all entries")
            print("3. View statistics")
            print("4. View sleep chart")
            print("5. Delete entry")
            print("6. Exit")
            print("="*70)
            
            choice = input("\nSelect an option (1-6): ").strip()
            
            if choice == '1':
                self.add_sleep_entry()
            elif choice == '2':
                self.view_all_entries()
            elif choice == '3':
                self.view_statistics()
            elif choice == '4':
                self.view_sleep_chart()
            elif choice == '5':
                self.delete_entry()
            elif choice == '6':
                print("\nGoodnight! Sleep well! 😴")
                break
            else:
                print("\nInvalid option! Please try again.")

# Run the app
if __name__ == "__main__":
    app = SleepTracker()
    app.run()