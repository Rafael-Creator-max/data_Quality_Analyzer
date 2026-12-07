from models.measurement import Measurement

def create_measurement(row,dataset_id):
    timestamp = row["DateUTC"].strip() or None
    country_code = row["CountryCode"].strip() or None
    load_mw = row["Value"].strip()

    if load_mw == "":
        load_mw = None
    else:
        load_mw = float(load_mw)

    measurement = Measurement(
        None,
        dataset_id,
        timestamp,
        country_code,
        load_mw
    )

    return measurement