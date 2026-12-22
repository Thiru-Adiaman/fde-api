calorie_dict = {
    "apple": 130,
    "avocado": 50,
    "banana": 110,
    "cantaloupe": 50,
    "grapefruit": 60,
    "grapes": 90,
    "honeydew melon": 50,
    "kiwifruit": 90,
    "lemon": 15,
    "lime": 20,
    "nectarine": 60,
    "orange": 80,
    "peach": 60,
    "pear": 100,
    "pineapple": 50,
    "plums": 70,
    "strawberries": 50,
    "sweet cherries": 100,
    "tangerine": 50,
    "watermelon": 80
}

def get_calories(fruit):
    fruit = fruit.lower()
    if fruit in calorie_dict:
            return calorie_dict[fruit]
    

def main():
    result = get_calories(input("Item: "))
    if result is not None:
        print(f"Calories: {result}")
    

if __name__ == "__main__":
    main()