import pandas as pd
from etl import extraer, transformar


def test_extraer_returns_dataframe():
    df = extraer()
    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_transformar_removes_duplicates_and_normalizes():
    df = pd.DataFrame([
        {"team_id": 1, "name": " Colombia ", "group_letter": "a"},
        {"team_id": 1, "name": "Colombia", "group_letter": "A"},
    ])

    df_clean = transformar(df)
    # Duplicate rows should be removed
    assert len(df_clean) == 1
    # Name should be stripped and group letter uppercased
    assert df_clean.iloc[0]['name'] == 'Colombia'
    assert df_clean.iloc[0]['group_letter'] == 'A'
