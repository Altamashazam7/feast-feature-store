"""
Retrieve a point-in-time correct training dataset from the feature store.
"""
from feast import FeatureStore


def main():
    store = FeatureStore(repo_path="feature_repo")

    # TODO: supply an entity dataframe with entity keys + timestamps
    training_df = store.get_historical_features(
        entity_df=None,
        features=[
            "user_stats:avg_session_length",
            "user_stats:total_purchases",
        ],
    ).to_df()

    print(training_df.head())


if __name__ == "__main__":
    main()
