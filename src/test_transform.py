from extract import extract_daily, extract_historical
from transform import transform

daily = extract_daily()
hist = extract_historical()

daily_sel, hist_sel, means = transform(daily, hist)


print("Daily (selected currencies):")
print(daily_sel.head())

print("\nHistorical (selected currencies):")
print(hist_sel.head())

print("\nHistorical mean rates:")
print(means)
