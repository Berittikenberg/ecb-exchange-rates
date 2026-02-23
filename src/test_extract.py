from extract import extract_daily, extract_historical

daily = extract_daily()
hist = extract_historical()

print("Daily:")
print(daily.head())

print("\nHistorical:")
print(hist.head())
