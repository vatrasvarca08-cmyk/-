import json


def add_expense(budget,expenses):   
    description=input('введите описание вашей траты: ')
    amount=float(input("введите сумму покупки: "))
    if budget-amount<0:
        print("недостаточно денег")
        return budget
    else:
        expenses.append({
            "description":description,
            "amount":amount,
        })
        print(f"добавлена трата: {description},потрачено денег:{amount}")
        return budget-amount


def show_budget_details(first_budget, budget, expenses, new_budget):
    print(f"изночально было денег: {first_budget}")
    print("траты:")
    for expense in expenses:
        print(f"- {expense['description']} : {expense['amount']}p ")
    print(f"текущий баланс: {budget}")
    print(f"добавлены к бюджету:{new_budget}")
    print(f"всего потрачено: {get_total_expenses(expenses)}")


def get_total_expenses(expenses):
    sum=0
    for expense in expenses:
        sum+=expense["amount"]
    return sum


def save_budget_details(initial_budget, expenses, first_budget):
    data={
        "first_budget": first_budget,
        "initial_budget": initial_budget,
        "expenses": expenses
   }
    with open('data.json', 'w', encoding="utf8") as file:
        json.dump(data, file, ensure_ascii=False)


def load_budget_data():
    try:
        with open("data.json","r", encoding="utf-8") as file:
            data=json.load(file)
            return data ["initial_budget"], data["expenses"], data["first_budget"]
    except (FileNotFoundError, json.JSONDecodeError):       
        return 0, [], 0


def update_budget(budget):
    new_budget=float(input("введите сумму которую хотите добавить в бюджет: "))
    return new_budget+budget, new_budget


def main():
    print("добро пожаловать здесь ты можешь сотреть за своими финансоми")
    inital_budget, expenses, first_budget=load_budget_data()

    if inital_budget==0:
        inital_budget=float(input("Пожайлуста введите имеющиееся у вас кол-во денег:"))
        first_budget=inital_budget
    if not expenses:
        expenses=[]
    budget=inital_budget
    new_budget=0
    while True:
        choice=int(input("""чтобы вы хотели сделать?
        1. добавить траты
        2. показать кол-во оставшихся денег
        3. обновить бюджет
        4. выйти
        ваш выбор 1/2/3/4: """))
        if choice==1:
            budget=add_expense(budget,expenses)
        elif choice==2:
            show_budget_details(first_budget, budget, expenses, new_budget)
        elif choice==3:
            budget, new_budget=update_budget(budget)
        elif choice==4:
            save_budget_details(inital_budget, expenses, first_budget)
            print("спасибо, что воспользовались приложением!")
            break
        else:
            print("непонятный выбор")


if __name__=="__main__":
    main()