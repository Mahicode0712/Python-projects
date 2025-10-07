#Name="Mahi Singh"
#Date="6 october,2025"
#Project=Daily Calorie Tracker
#task 1
print("WELCOME TO MY DAILY CALORIE TRACKER!")
print("This will help you track your overall calories consumed throughout the day!!\n")
#task 2
meals=[]
calories=[]
num_meals=int(input("Please, Enter the number of meals you ate today?: "))
for i in range(num_meals):
    meal_name=input(f"\nEnter the {i+1} meal name:")
    calories_taken=float(input(f"Enter the calories for {meal_name}: "))
    meals.append(meal_name)
    calories.append(calories_taken)
#task 3
total_calories=sum(calories)
print("\nYour total calories are: ",total_calories)
avg=total_calories/len(calories)
print("Your average calories are: ",avg)
#task 4
DAILY_LIMITS=float(input("\nEnter your daily calories consumpution: "))
if (total_calories>DAILY_LIMITS):
    print("\n WARNING: You have exceeded the daily limit of your calories!!!")
else:
    print("HURRAYYY!!!!!...\nYou're good to go with eating up more of you daily limit of your calories!")
#task 5
print("\nMeal Name\tCalories")
print("-------------------------")
for i in range(len(meals)):
    print(f"{meals[i]}\t\t{calories[i]}")
print("-------------------------")
print(f"Total:\t\t{total_calories}")
print(f"Average:\t{avg:.2f}")
