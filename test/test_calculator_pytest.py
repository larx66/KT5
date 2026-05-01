"""Tests for calculator module using pytest."""

import pytest
from financial_calc.calculator import Calculator


class TestSimpleInterest:
    """Test cases for simple interest calculation."""

    def test_basic_calculation(self) -> None:
        """Test basic simple interest calculation."""
        assert Calculator.calculate_simple_interest(1000, 10, 2) == 200
        assert Calculator.calculate_simple_interest(500, 5, 1) == 25

    def test_zero_principal(self) -> None:
        """Test with zero principal."""
        assert Calculator.calculate_simple_interest(0, 10, 2) == 0

    def test_negative_values_raise_error(self) -> None:
        """Test that negative values raise ValueError."""
        with pytest.raises(ValueError, match="неотрицательными"):
            Calculator.calculate_simple_interest(-100, 10, 2)

        with pytest.raises(ValueError, match="неотрицательными"):
            Calculator.calculate_simple_interest(1000, -10, 2)

        with pytest.raises(ValueError, match="неотрицательными"):
            Calculator.calculate_simple_interest(1000, 10, -2)


class TestCompoundInterest:
    """Test cases for compound interest calculation."""

    def test_basic_calculation(self) -> None:
        """Test basic compound interest calculation."""
        result = Calculator.calculate_compound_interest(1000, 10, 2)
        assert round(result, 2) == 1210.0

        result2 = Calculator.calculate_compound_interest(1000, 10, 2, 2)
        assert round(result2, 2) == 1215.51

    def test_zero_principal(self) -> None:
        """Test with zero principal."""
        assert Calculator.calculate_compound_interest(0, 10, 2) == 0

    def test_invalid_n_raises_error(self) -> None:
        """Test that invalid n parameter raises ValueError."""
        with pytest.raises(ValueError, match="положительным целым числом"):
            Calculator.calculate_compound_interest(1000, 10, 2, 0)

        with pytest.raises(ValueError, match="положительным целым числом"):
            Calculator.calculate_compound_interest(1000, 10, 2, -1)

    def test_negative_values_raise_error(self) -> None:
        """Test that negative values raise ValueError."""
        with pytest.raises(ValueError, match="неотрицательными"):
            Calculator.calculate_compound_interest(-100, 10, 2)


class TestTax:
    """Test cases for tax calculation."""

    def test_basic_calculation(self) -> None:
        """Test basic tax calculation."""
        assert Calculator.calculate_tax(1000, 10) == 100
        assert Calculator.calculate_tax(500, 20) == 100

    def test_zero_tax_rate(self) -> None:
        """Test with zero tax rate."""
        assert Calculator.calculate_tax(1000, 0) == 0

    def test_invalid_tax_rate_raises_error(self) -> None:
        """Test that invalid tax rate raises ValueError."""
        with pytest.raises(ValueError, match="от 0 до 100"):
            Calculator.calculate_tax(1000, -5)

        with pytest.raises(ValueError, match="от 0 до 100"):
            Calculator.calculate_tax(1000, 150)

    def test_negative_amount_raises_error(self) -> None:
        """Test that negative amount raises ValueError."""
        with pytest.raises(ValueError, match="отрицательной"):
            Calculator.calculate_tax(-1000, 10)
