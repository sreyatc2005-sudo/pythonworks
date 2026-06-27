daily_data = 2
days = 28

total_data = daily_data * days

daily_usage = 1.5
used_data = daily_usage * days

remaining_data = total_data - used_data

print("Total Data Available =", total_data, "GB")
print("Remaining Data =", remaining_data, "GB")