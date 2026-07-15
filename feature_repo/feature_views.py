from datetime import timedelta

from feast import FeatureView, Field, FileSource
from feast.types import Float32, Int64

from entities import user

user_stats_source = FileSource(
    path="data/user_stats.parquet",
    timestamp_field="event_timestamp",
)

user_stats_view = FeatureView(
    name="user_stats",
    entities=[user],
    ttl=timedelta(days=1),
    schema=[
        Field(name="avg_session_length", dtype=Float32),
        Field(name="total_purchases", dtype=Int64),
    ],
    source=user_stats_source,
    online=True,
)
