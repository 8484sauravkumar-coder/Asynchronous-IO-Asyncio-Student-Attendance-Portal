
import asyncio

students = [
    {"roll": 101, "name": "Rahul", "attendance": 85},
    {"roll": 102, "name": "Aman", "attendance": 90},
    {"roll": 103, "name": "Priya", "attendance": 65},
    {"roll": 104, "name": "Rohit", "attendance": 70},
    {"roll": 105, "name": "Sneha", "attendance": 95}
]

async def process_student(student):
    print(f"Processing attendance for {student['name']}...")
    
    await asyncio.sleep(1)

    if student["attendance"] >= 75:
        status = "Eligible"
    else:
        status = "Short Attendance"

    print(
        f"Roll: {student['roll']} | "
        f"Name: {student['name']} | "
        f"Attendance: {student['attendance']}% | "
        f"Status: {status}"
    )

async def main():
    print("Student Attendance Portal")
    print("Starting asynchronous processing...\n")

    tasks = [
        process_student(student)
        for student in students
    ]

    await asyncio.gather(*tasks)

    print("\nAll student records processed successfully!")

asyncio.run(main())
