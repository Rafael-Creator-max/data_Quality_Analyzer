from data_access.database_operations import get_quality_counts


def analyze_dataset(connection, dataset_id):

    result = get_quality_counts(connection, dataset_id)

    quality = {
        "total_rows": result[0],
        "missing_timestamps": result[1],
        "missing_countries": result[2],
        "missing_loads": result[3],
        "negative_loads": result[4]
    }

    return quality