def load_to_html(daily_sel, means, filename="exchange_rates.html"):
    # Convert daily row into a simple dict
    daily_row = daily_sel.iloc[0].to_dict()

    rows = []
    for currency in ["USD", "SEK", "GBP", "JPY"]:
        rows.append({
            "Currency Code": currency,
            "Rate": daily_row.get(currency),
            "Mean Historical Rate": means.get(currency)
        })

    import pandas as pd
    df = pd.DataFrame(rows)

    html = df.to_html(index=False)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Saved HTML file: {filename}")
