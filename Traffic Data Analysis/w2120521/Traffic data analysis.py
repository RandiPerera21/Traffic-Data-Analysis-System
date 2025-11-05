# Author:H.R.S.Perera
# Date:10/12/2024
# Student ID:20233124

import csv
from collections import Counter
import tkinter as tk

# Task A: Input Validation
def validate_date_input():
    """
    Validates user input for day, month, and year.
    Returns the constructed file name.
    """
    while True:
        try:
            day = int(input("Please enter the day of the survey in the format DD: "))
            if 1 <= day <= 31:
                break
            else:
                print("Out of range - values must be in the range 1 and 31.")
        except ValueError:
            print("Integer required")

    while True:
        try:
            month = int(input("Please enter the month of the survey in the format MM: "))
            if 1 <= month <= 12:
                break
            else:
                print("Out of range - values must be in the range 1 to 12.")
        except ValueError:
            print("Integer required")

    while True:
        try:
            year = int(input("Please enter the year of the survey in the format YYYY: "))
            if 2000 <= year <= 2024:
                break
            else:
                print("Out of range - values must be in the range 2000 and 2024.")
        except ValueError:
            print("Integer required")

    # Construct the file name
    file_name = f"traffic_data{day:02d}{month:02d}{year}.csv"
    print("\n***************************")
    print(f"Data file selected is {file_name}")
    print("***************************\n")
    return file_name, day, month, year


def validate_continue_input():
    """
    Prompts the user to decide whether to load another dataset.
    If "Y", calls validate_date_input. If "N", exits the program.
    """
    while True:
        choice = input("Do you want to select another data file for a different date? Y/N > ").strip().lower()
        if choice == "n":
            print("End of run")
            return False
        elif choice == "y":
            return True
        else:
            print("Please enter 'Y' or 'N'.")


# Task B: Processed Outcomes
def process_csv_data(file_path):
    """
    Processes the CSV data for the selected date and extracts various metrics.
    """
    try:
        with open(file_path, mode='r') as file:
            reader = csv.DictReader(file)
            data = list(reader)

            # Initialize counters
            total_vehicles = len(data)
            trucks = 0
            electric_vehicles = 0
            two_wheeled_vehicles = 0
            buses_north = 0
            straight_vehicles = 0
            over_speed_limit = 0
            elm_vehicles = 0
            hanley_vehicles = 0
            scooters_at_elm = 0
            hanley_peak_hours = Counter()
            bicycles_per_hour = Counter()
            rain_hours = set()

            # Process each row
            for row in data:
                junction = row["JunctionName"].strip()
                vehicle_type = row["VehicleType"].lower().strip()
                direction_in = row["travel_Direction_in"].strip()
                direction_out = row["travel_Direction_out"].strip()
                speed_limit = int(row["JunctionSpeedLimit"])
                vehicle_speed = int(row["VehicleSpeed"])
                weather = row["Weather_Conditions"].lower().strip()
                time_of_day = row["timeOfDay"].strip()
                hour = time_of_day.split(":")[0]

                # Count 
                if vehicle_type == "truck":
                    trucks += 1
                if row.get("Electric", "").lower() == "true":
                    electric_vehicles += 1
                if vehicle_type in ["bike", "motorbike", "scooter"]:
                    two_wheeled_vehicles += 1
                if vehicle_speed > speed_limit:
                    over_speed_limit += 1

                # Junction calculations
                if junction == "Elm Avenue/Rabbit Road":
                    elm_vehicles += 1
                    if vehicle_type == "scooter":
                        scooters_at_elm += 1
                    if direction_out == "N" and vehicle_type == "bus":
                        buses_north += 1
                elif junction == "Hanley Highway/Westway":
                    hanley_vehicles += 1
                    hanley_peak_hours[hour] += 1

                # Straight vehicles
                if direction_in == direction_out:
                    straight_vehicles += 1

                # Weather condition
                if "rain" in weather:
                    rain_hours.add(hour)

                # Bicycles per hour
                if vehicle_type == "bicycle":
                    bicycles_per_hour[hour] += 1

            # Calculate other calculations
            truck_percentage = round((trucks / total_vehicles) * 100) if total_vehicles > 0 else 0
            avg_bicycles_per_hour = round(sum(bicycles_per_hour.values()) / len(bicycles_per_hour)) if bicycles_per_hour else 0
            scooter_percentage_elm = round((scooters_at_elm / elm_vehicles) * 100) if elm_vehicles > 0 else 0

            busiest_hour_count = max(hanley_peak_hours.values()) if hanley_peak_hours else 0
            busiest_hours = [
                f"Between {hour}:00 and {int(hour)+1}:00"
                for hour, count in hanley_peak_hours.items()
                if count == busiest_hour_count]

            return {
                "file_name": file_path,
                "total_vehicles": total_vehicles,
                "trucks": trucks,
                "electric_vehicles": electric_vehicles,
                "two_wheeled_vehicles": two_wheeled_vehicles,
                "buses_north": buses_north,
                "straight_vehicles": straight_vehicles,
                "truck_percentage": truck_percentage,
                "avg_bicycles_per_hour": avg_bicycles_per_hour,
                "over_speed_limit": over_speed_limit,
                "elm_vehicles": elm_vehicles,
                "hanley_vehicles": hanley_vehicles,
                "scooter_percentage_elm": scooter_percentage_elm,
                "busiest_hours": busiest_hours,
                "busiest_hour_count": busiest_hour_count,
                "rain_hours": len(rain_hours),}

    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return None




#display outputs
def display_outcomes(outcomes):
    """
    Displays the processed outcomes in the console.
    """
    print(f"The total number of vehicles recorded for this date is {outcomes['total_vehicles']}")
    print(f"The total number of trucks recorded for this date is {outcomes['trucks']}")
    print(f"The total number of electric vehicles recorded for this date is {outcomes['electric_vehicles']}")
    print(f"The total number of two-wheeled vehicles for this date is {outcomes['two_wheeled_vehicles']}")
    print(f"The total number of Buses leaving Elm Avenue/Rabbit Road heading North is {outcomes['buses_north']}")
    print(f"The total number of Vehicles through both junctions not turning left or right is {outcomes['straight_vehicles']}")
    print(f"The percentage of total vehicles that are trucks for this date is {outcomes['truck_percentage']}%")
    print(f"The average number of Bikes per hour for this date is {outcomes['avg_bicycles_per_hour']}\n\n")
    print(f"The total number of Vehicles recorded as over the speed limit for this date is {outcomes['over_speed_limit']}")
    print(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {outcomes['elm_vehicles']}")
    print(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {outcomes['hanley_vehicles']}")
    print(f"{outcomes['scooter_percentage_elm']}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.\n\n")
    print(f"The highest number of vehicles in an hour on Hanley Highway/Westway is {outcomes['busiest_hour_count']}")
    print(f"The most vehicles through Hanley Highway/Westway were recorded between {', '.join(outcomes['busiest_hours'])}")
    print(f"The number of hours of rain for this date is {outcomes['rain_hours']}")

    


#Task c: Save Results to text file
def save_results_to_file(outcomes):
    """
    Saves the processed outcomes to a text file and appends if the program loops.
    """
    with open("results.txt", mode="a") as file:
        file.write(f"Data file selected is {outcomes['file_name']}\n")
        
        file.write(f"The total number of vehicles recorded for this date is {outcomes['total_vehicles']}\n")
        file.write(f"The total number of trucks recorded for this date is {outcomes['trucks']}\n")
        file.write(f"The total number of electric vehicles for this date is {outcomes['electric_vehicles']}\n")
        file.write(f"The total number of two-wheeled vehicles for this date is {outcomes['two_wheeled_vehicles']}\n")
        file.write(f"The total number of Buses leaving Elm Avenue/Rabbit Road heading North is {outcomes['buses_north']}\n")
        file.write(f"The total number of Vehicles through both junctions not turning left or right is {outcomes['straight_vehicles']}\n")
        file.write(f"The percentage of total vehicles recorded that are trucks for this date is {outcomes['truck_percentage']}%\n")
        file.write(f"The average number of Bikes per hour for this date is {outcomes['avg_bicycles_per_hour']}\n")
        file.write(f"The total number of Vehicles recorded as over the speed limit for this date is {outcomes['over_speed_limit']}\n")
        file.write(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {outcomes['elm_vehicles']}\n")
        file.write(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {outcomes['hanley_vehicles']}\n")
        file.write(f"{outcomes['scooter_percentage_elm']}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.\n")
        file.write(f"The highest number of vehicles in an hour on Hanley Highway/Westway is {outcomes['busiest_hour_count']}\n")
        file.write(f"The most vehicles through Hanley Highway/Westway were recorded between {', '.join(outcomes['busiest_hours'])}\n")
        file.write(f"The number of hours of rain for this date is {outcomes['rain_hours']}\n")
        file.write("\n***************************\n")

# Task D: Histogram Display
class HistogramApp:
    def __init__(self, traffic_data, day, month, year):
        self.traffic_data = traffic_data
        self.day = day
        self.month = month
        self.year = year
        self.root = tk.Tk()
        self.canvas = None
        self.canvas_width = 1000
        self.canvas_height = 600

    def setup_window(self):
        self.root.title(f"Histogram")
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height)
        self.canvas.pack()

    def add_legend(self):
        # Legend for Elm Avenue/Rabbit Road
        self.canvas.create_rectangle(30, 70, 50, 90, fill="#19B127")
        self.canvas.create_text(60, 80, text="Elm Avenue/Rabbit Road", anchor="w", font=("verdana", 10))

        # Legend for Hanley Highway/Westway
        self.canvas.create_rectangle(30, 100, 50, 120, fill="#F48762")
        self.canvas.create_text(60, 110, text="Hanley Highway/Westway", anchor="w", font=("verdana", 10))

    def draw_histogram(self):
        hours = range(24)
        junctions = {"Elm Avenue/Rabbit Road": [0] * 24, "Hanley Highway/Westway": [0] * 24}

        for row in self.traffic_data:
            junction = row["JunctionName"].strip()
            hour = int(row["timeOfDay"].split(":")[0])
            junctions[junction][hour] += 1

        x_offset = 50
        y_offset = 50
        max_volume = max(max(junctions["Elm Avenue/Rabbit Road"]), max(junctions["Hanley Highway/Westway"]))
        bar_width = ((self.canvas_width - x_offset * 2)  // (24 * 5 - 1)) * 2 # bar width 2 points space between 1 point
        scaling_factor = (self.canvas_height - 100) / max_volume if max_volume > 0 else 1

        for hour in hours:
            elm_height = junctions["Elm Avenue/Rabbit Road"][hour] * scaling_factor
            hanley_height = junctions["Hanley Highway/Westway"][hour] * scaling_factor

            self.canvas.create_rectangle(
                x_offset, self.canvas_height - elm_height - y_offset,
                x_offset + bar_width, self.canvas_height - y_offset,
                fill="#19B127"
            )

            self.canvas.create_rectangle(
                x_offset + bar_width, self.canvas_height - hanley_height - y_offset,
                x_offset + bar_width * 2, self.canvas_height - y_offset,
                fill="#F48762"
            )

            # Add values on top of bars
            self.canvas.create_text(
                x_offset + bar_width // 2, self.canvas_height - elm_height - y_offset - 10,
                text=str(junctions["Elm Avenue/Rabbit Road"][hour]),
                font=("Arial", 10),
                fill="#19B127"
            )
            self.canvas.create_text(
                x_offset + bar_width * 3 // 2, self.canvas_height - hanley_height - y_offset - 10,
                text=str(junctions["Hanley Highway/Westway"][hour]),
                font=("Arial", 10),
                fill="#F48762"
            )

            self.canvas.create_text(
                x_offset + bar_width, self.canvas_height - (y_offset - 10),
                text=str(hour),
                font=("Arial", 10),
                anchor="n"
            )

            x_offset += bar_width * 5 / 2

        self.canvas.create_text(300,40,
            text=f"Histogram of Vehicle Frequency per Hour ({self.day:02d}/{self.month:02d}/{self.year})",
            font=("Arial", 16)
        )
        self.canvas.create_text(
            self.canvas_width // 2, self.canvas_height - 10,
            text="Hours  00:00 to 24:00",
            font=("Arial", 12)
        )
        self.add_legend()

    def run(self):          #tkinter main loop
        self.setup_window()
        self.draw_histogram()
        self.root.mainloop()

   

#main program   
if __name__ == "__main__":
    while True:
        file_name, day, month, year = validate_date_input()
        outcomes = process_csv_data(file_name)
        if outcomes:
            display_outcomes(outcomes)
            save_results_to_file(outcomes)
            
            
            traffic_data = [
                {k: v for k, v in row.items()}  # Convert row to dictionary for access
                for row in csv.DictReader(open(file_name)) 
            ]

            # Run the histogram app
            histogram_app = HistogramApp(traffic_data, day, month, year)
            histogram_app.run()
                

        if not validate_continue_input():
            break
