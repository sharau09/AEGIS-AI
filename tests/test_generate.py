from aegis.generate import make_demo_data
from aegis.config import FEATURES, TARGET

def test_demo_data_schema_and_labels():
    df = make_demo_data(rows=300)
    assert set(FEATURES + [TARGET]).issubset(df.columns)
    assert set(df[TARGET].unique()).issubset({0, 1})
    assert len(df) == 300
