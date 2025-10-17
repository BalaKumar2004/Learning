def load_data_from_csv(file_path):
    import pandas as pd
    return pd.read_csv(file_path)

def load_data_from_excel(file_path, sheet_name=0):
    import pandas as pd
    return pd.read_excel(file_path, sheet_name=sheet_name)

def load_data_from_json(file_path):
    import pandas as pd
    return pd.read_json(file_path)

def load_data_from_sql(query, connection):
    import pandas as pd
    return pd.read_sql(query, connection)