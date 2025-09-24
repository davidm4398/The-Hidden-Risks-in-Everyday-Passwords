import os
import pandas as pd

# Set the directory containing your text files
input_directory = 'includes/pw_database'  # CHANGE THIS

# List to store all data
all_data = []

# Loop through all files in the directory
for filename in os.listdir(input_directory):
    if filename.endswith('.txt'):
        file_path = os.path.join(input_directory, filename)
        # Read the single-column text file
        df = pd.read_csv(file_path, header=None, names=['value'], dtype=str)
        all_data.append(df)

# Concatenate all data into a single DataFrame
result_df = pd.concat(all_data, ignore_index=True)

# Display the result
print(result_df)

# Optional: Save the combined DataFrame to a CSV
# result_df.to_csv('combined_output.csv', index=False)

