import matplotlib.pyplot as plt

# Data for plotting
categories=['Category A', 'Category B', 'Category C']
values=[23, 17, 35]

# Creating bar chart
plt.bar(categories, values)
plt.title('Bar Chart Example')
plt.xlabel('Categories')
plt.ylabel('Values')

# Show plot
plt.show()