# ISM2411 Lab 14 — Clean a Messy Sales CSV, Ethan Kelby, Python 
#1. Which of the three cleaning decisions — drop, fill, or flag — feels most ambiguous to you? What additional information would you want before #making that call on real data?
#The most confusing decision for me is filling in missing values. Before doing that, I would want to know why the data is missing and whether replacing it could affect the accuracy of the analysis.

#2. Look at your comments. If someone who didn't know the dataset read your script, would they understand why you made each decision? Revise any comment that only says what you did without saying why.
****# I updated my comments so they explain why I made each cleaning decision. This helps someone reading the script understand the purpose of each step #instead of just seeing what the code does.

#3. After running describe(), what is the most important thing you noticed about this dataset that you did not expect when you first loaded it?
****# After running describe(), I was surprised by how much the sales values varied. The large difference between the minimum, maximum, and average values #showed that there may be some outliers in the dataset.
