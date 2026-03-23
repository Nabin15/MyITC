import pandas as pd
import mlflow

import mlflow.sklearn
import os
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from dotenv import load_dotenv

load_dotenv()

TRACKING_URI = os.environ.get("MLFLOW_TRACKING_URI", "localhost:5000")
EXPERIMENT_NAME = os.environ.get("EXPERIMENT_NAME", "randomexp")

def main():
    experiment = mlflow.get_experiment_by_name(EXPERIMENT_NAME)
    if experiment is None:
        mlflow.create_experiment(EXPERIMENT_NAME)
    else:
        experiment_id = experiment.experiment_id

    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment(EXPERIMENT_NAME)

    iris = load_iris(as_frame = True)

    X_train, X_test, y_train, y_test = train_test_split(
        iris.data,
        iris.target,
        test_size = 0.2,
        stratify = iris.target
        )
    
    params = {
        "C":1.0,
        "max_iter": 100
    }

    model = LogisticRegression(**params)
    with mlflow.start_run(run_name = "iris_logreg") as run:
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        acc = accuracy_score(y_test, predictions)
        prec = precision_score(y_test, predictions,average="macro")
        recall = recall_score(y_test, predictions, average="macro")

        mlflow.log_params(params)
        mlflow.log_metric("Acc", acc)
        mlflow.log_metric("prec", prec)
        mlflow.log_metric("Recall", recall)

        mlflow.sklearn.log_model(
            model,
            artifact_path = 'model',
            input_example = X_train.head(2)
        )

    print("run_complete")
    print('*'*50)     

if __name__ == "__main__":
    main()