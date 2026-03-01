
def write_attendance(filename, student_records):
    with open(filename, 'w') as file:   
        for record in student_records:
            file.write(record + "\n")



def read_attendance(filename):
    with open(filename, 'r') as file:   
        lines = file.readlines()
        return [line.strip() for line in lines]   



attendance_data = [
    "Rahul,Present,2024-01-15",
    "Priya,Absent,2024-01-15",
    "Amit,Present,2024-01-15",
    "Sneha,Present,2024-01-15",
    "Karan,Absent,2024-01-15"
]


write_attendance("attendance.txt", attendance_data)


records = read_attendance("attendance.txt")

print("Attendance Records:")
for index, line in enumerate(records, start=1):
    print(f"{index}. {line}")