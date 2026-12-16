"""This test is to ensure the examples/pricing_example_2026-12.json format does not drift out of format. It is read by the load_pricing_file method in performance.py."""


from pathlib import Path

from openbench.performance import load_pricing_file

ROOT = Path(__file__).resolve().parents[1]


def test_pricing_example_2026_contents() -> None:
    path = Path(str(ROOT / "examples" / "pricing_example_2026-12.json"))
    models = ["claude", "chatgpt", "gemini", "deepseek", "llama3.2"]
    prices = []
    currencies = []
    for i, model in enumerate(models):
        result = load_pricing_file(path, model)
        assert result.price == prices[i]
        assert result.currency == currencies[i]


def test_wrong_path_error() -> None:
    path = Path(str(ROOT / "examples" / "random_nonexistent_path.json"))