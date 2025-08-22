class SRU_Student:
    def __init__(self, name, roll_no, department):
        self.name = name
        self.roll_no = roll_no
        self.department = department
        print("• SRU_Student class initialization")

    def Student_Data(self):
        print("• Student_Data")
        filename = f"{self.roll_no}_student_data.txt"
        with open(filename, "w") as file:
            file.write(f"Student Name: {self.name}\n")
            file.write(f"Roll No: {self.roll_no}\n")
            file.write(f"Department: {self.department}\n")
        print(f"• Text Document '{filename}' created successfully.")


# Example usage
if __name__ == "__main__":
    # Sample student
    student = SRU_Student("Ananya Sharma", "SRU12345", "Computer Science")
    student.Student_Data()
