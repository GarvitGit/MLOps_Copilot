from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MLflow MCP")


@mcp.tool()
def list_experiments():
    """
    Return available experiments.
    """

    return [
        "churn_prediction",
        "fraud_detection",
        "loan_default",
    ]


if __name__ == "__main__":
    mcp.run()