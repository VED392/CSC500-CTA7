from Key_Value_Room_Num import Room_Num
from Key_Value_Instructor import Instructor
from Key_Value_Meeting_Time import Meeting_Time


def Course_Info(course_number):
    instructor = Instructor.get(course_number)
    meeting_time = Meeting_Time.get(course_number)
    room = Room_Num.get(course_number)

    if instructor and meeting_time and room:
        print("\nCourse Information")
        print("-------------------")
        print(f"Course Number: {course_number}")
        print(f"Instructor: {instructor}")
        print(f"Meeting Time: {meeting_time}")
        print(f"Room Number: {room}")
    else:
        print("\nCourse not found. Please enter a valid course number.")


def main():
    while True:
        print("\nMENU")
        print("1 - Look up course")
        print("2 - Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            course_number = input("Enter a Course Number: ").upper()
            Course_Info(course_number)

        elif choice == "2":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()