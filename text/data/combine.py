import os

food_data_dir = "./food_data"
user_data_dir = "./user_data"
output_dir = "./combined_data"

food_data = sorted(os.listdir(food_data_dir))
user_data = sorted(os.listdir(user_data_dir))

count = 0

for food_file in food_data:
    for user_file in user_data:
        with open(os.path.join(food_data_dir, food_file), 'r') as food, open(os.path.join(user_data_dir, user_file), 'r') as user:
            food_content = food.read()
            user_content = user.read()

        output_file = f"combined_{count}.txt"

        with open(os.path.join(output_dir, output_file), 'w') as output:
            output.write(food_content + "\n\n" + user_content)

        count += 1