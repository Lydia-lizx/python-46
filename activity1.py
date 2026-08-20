import keyword 
name = input("Enter your name: ")
personal_goal = input("Enter your personal goal: ")
target_month = input("Enter the target month: ")
daily_minutes = input("Enter the number of minutes you will dedicate daily to achieve your goal: ")
#print multiple variables using f-strings
print(f"\nName: {name}")
print(f"Personal Goal: {personal_goal}")
print(f"Target Month: {target_month}")

print("\n My personal goal plan\n")

print(f"goal_status = {name}")
print("Not started")

print(f"progress_reminder = {name}")
print("Keep going!")
#display the goal summary

print(
    "\n"
    f"{name} plans to achieve the goal of {personal_goal} in {target_month} for {daily_minutes} min"
)

print(keyword.kwlist)