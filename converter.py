EXCHANGE_RATES = {
    ("USD", "BHD"): 0.378,
    ("BHD", "USD"): 2.6455,
}


def convert_currency(amount: float, from_currency: str, to_currency: str) -> float:
    conversion = (from_currency, to_currency)
    if conversion not in EXCHANGE_RATES:
        raise ValueError(f"Conversion from {from_currency} to {to_currency} not feasible.")

    try:
        converted_amount = amount * EXCHANGE_RATES[conversion]
        return round(converted_amount, 2)
    except:
        print("Something went wrong.")

