
def add_attendance_record(filename, new_record):
    with open(filename, 'a') as file:   
        file.write(new_record + "\n")



def count_present_students(filename):
    with open(filename, 'r') as file:
        count = 0
        for line in file:
            parts = line.strip().split(',')
            if len(parts) >= 2 and parts[1] == "Present":
                count += 1
        return count



add_attendance_record("attendance.txt", "Neha,Present,2024-01-15")
add_attendance_record("attendance.txt", "Vikram,Absent,2024-01-15")

\
present_count = count_present_students("attendance.txt")

print("\nTotal students present:", present_count)