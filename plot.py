import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_pickle("./data/final_dataset.pkl")

#
# # Convert 'created_at' column to datetime type
# df['created_at'] = pd.to_datetime(df['created_at'])
#
# # Group by 'created_at' and calculate mean sentiment
# df_grouped = df.groupby(pd.Grouper(key='created_at', freq='M')).mean().reset_index()
#
# # Plotting
# plt.bar(df_grouped['created_at'], df_grouped['best_score'], width=20)  # Adjust width as needed
# plt.title('Sentiment of Dish Over Time')
# plt.xlabel('Time')
# plt.ylabel('Popularity')
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()

# Filter rows for the "Best Ever Banana Bread" recipe
banana_bread_df = df[df['recipe_name'] == 'Best Ever Banana Bread'][['created_at', 'best_score']]

# Convert created_at to datetime if it's not already
banana_bread_df['created_at'] = pd.to_datetime(banana_bread_df['created_at'], unit='s')

# Set created_at as the index
banana_bread_df.set_index('created_at', inplace=True)

# Plotting
plt.figure(figsize=(10, 6))
banana_bread_df.plot(color='skyblue')
plt.xlabel('Time')
plt.ylabel('Best Score')
plt.title('Best Ever Banana Bread Recipe Ratings Over Time')
plt.xticks(rotation=45)  # Rotate x-axis labels for better readability
plt.tight_layout()  # Adjust layout to prevent clipping of labels
plt.show()