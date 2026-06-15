#Sales Analysis

import numpy as np

sales = np.array([
    [1200,1500,1300],
    [2000,2100,2200],
    [900,1000,950],
    [1800,1700,1900]
])

#Rows = stores
#Columns = months

#Total Sales Per Store

total_sale = np.sum(sales, axis = 1)
print(total_sale)

#Best Store

best_store = np.argmax(total_sale)
print(best_store)

#Overall Highest Sale

Highest_sale = np.max(sales)
print(Highest_sale)

#Filtering Important Records

#Suppose management wants sales above 1800

high_sale = sales[sales > 1800]
print(high_sale)