class TimeAnalyticsTool:
    def __init__(self):
        self.activities = {}
        self.start_time = None

    def start_activity(self, name):
        self.start_time = datetime.now()
        self.activities[name] = {"start_time": self.start_time}

    def stop_activity(self, name):
        if name in self.activities:
            end_time = datetime.now()
            self.activities[name]["end_time"] = end_time
            self.activities[name]["duration"] = (end_time - self.start_time).total_seconds()

    def get_activity_time(self, name):
        if name in self.activities:
            return self.activities[name]["duration"]
        else:
            return None

    def get_all_activities(self):
        return self.activities

import datetime

def main():
    tool = TimeAnalyticsTool()
    while True:
        print("1. Start activity")
        print("2. Stop activity")
        print("3. Get activity time")
        print("4. Get all activities")
        print("5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter activity name: ")
            tool.start_activity(name)
        elif choice == "2":
            name = input("Enter activity name: ")
            tool.stop_activity(name)
        elif choice == "3":
            name = input("Enter activity name: ")
            time = tool.get_activity_time(name)
            if time:
                print(f"Activity time: {time} seconds")
            else:
                print("Activity not found")
        elif choice == "4":
            activities = tool.get_all_activities()
            for name, activity in activities.items():
                print(f"Activity: {name}, Duration: {activity['duration']} seconds")
        elif choice == "5":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()