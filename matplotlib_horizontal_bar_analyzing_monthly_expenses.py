#C:\PerScholas\2026-RTT-25\python-pandas\matplotlib_horizontal_bar_analyzing_monthly_expenses.py

import numpy as np
import matplotlib.pyplot as plt
# Assigning x and y co-ordinates
expense_category =  ['Groceries', 'Utilities', 'Transportation', 'Dining Out', 'Entertainment']
amount_spent = [500, 300, 200, 400, 250]

colors = ['blue', 'orange', 'green', 'red','purple'  ] 

# Plotting horizontal bar chart
plt.barh(expense_category,amount_spent, color=colors,height = .8)

plt.ylabel('Amount Spent')
plt.xlabel('Expense Category')

#Displaying the title
plt.title('Monthly Expenses Distribution')

plt.show()
