import pytest

from app.calculator import add, divide
from app.cli import main


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(3, 2) == 1.5


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Деление на ноль невозможно"):
        divide(10, 0)


@pytest.mark.parametrize(
    ("arguments", "output"),
    [(("add", "2", "3"), "5"), (("divide", "3", "2"), "1.5")],
)
def test_cli_ok(arguments, output, capsys):
    assert main(arguments) == 0
    assert capsys.readouterr().out.strip() == output


def test_cli_invalid_divisor(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["divide", "10", "0"])
    assert exc.value.code == 2
    assert "Деление на ноль невозможно" in capsys.readouterr().err
