from extract import extract_daily, extract_historical
from transform import transform
from load import load_to_html

def main():
    daily = extract_daily()
    hist = extract_historical()

    daily_sel, hist_sel, means = transform(daily, hist)

    load_to_html(daily_sel, means)

if __name__ == "__main__":
    main()
