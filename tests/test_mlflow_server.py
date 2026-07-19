from mcp_servers.mlflow_server.server import list_experiments


def test_list_experiments():
    result = list_experiments()

    assert len(result) == 3
    assert "churn_prediction" in result