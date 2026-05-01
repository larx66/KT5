"""Financial calculation utilities."""


class Calculator:
    """Calculator for financial operations."""

    @staticmethod
    def validate_non_negative(*args: float) -> None:
        """Validate that all arguments are non-negative.
        
        Args:
            *args: Numeric values to validate.
            
        Raises:
            ValueError: If any argument is negative.
        """
        if any(arg < 0 for arg in args):
            raise ValueError("Аргументы должны быть неотрицательными")

    @staticmethod
    def calculate_simple_interest(principal: float, rate: float, time: float) -> float:
        """Calculate simple interest.
        
        Args:
            principal: Initial amount.
            rate: Annual interest rate (percentage).
            time: Time period in years.
            
        Returns:
            Interest amount.
            
        Raises:
            ValueError: If any argument is negative.
        """
        Calculator.validate_non_negative(principal, rate, time)
        return principal * rate * time / 100

    @staticmethod
    def calculate_compound_interest(
        principal: float, rate: float, time: float, n: int = 1
    ) -> float:
        """Calculate compound interest.
        
        Args:
            principal: Initial amount.
            rate: Annual interest rate (percentage).
            time: Time period in years.
            n: Compounding frequency per year (default: 1).
            
        Returns:
            Final amount including compound interest.
            
        Raises:
            ValueError: If arguments are invalid.
        """
        Calculator.validate_non_negative(principal, rate, time)
        
        if not isinstance(n, int) or n <= 0:
            raise ValueError("n должно быть положительным целым числом")
        
        return principal * (1 + rate / (100 * n)) ** (n * time)

    @staticmethod
    def calculate_tax(amount: float, tax_rate: float) -> float:
        """Calculate tax amount.
        
        Args:
            amount: Base amount for tax calculation.
            tax_rate: Tax rate (0-100 percentage).
            
        Returns:
            Tax amount.
            
        Raises:
            ValueError: If arguments are invalid.
        """
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")
        
        if tax_rate < 0 or tax_rate > 100:
            raise ValueError("Налог должен быть от 0 до 100")
        
        return amount * tax_rate / 100


# Backward compatibility: module-level functions
def calculate_simple_interest(principal: float, rate: float, time: float) -> float:
    """Calculate simple interest. (Deprecated: use Calculator.calculate_simple_interest)"""
    return Calculator.calculate_simple_interest(principal, rate, time)


def calculate_compound_interest(
    principal: float, rate: float, time: float, n: int = 1
) -> float:
    """Calculate compound interest. (Deprecated: use Calculator.calculate_compound_interest)"""
    return Calculator.calculate_compound_interest(principal, rate, time, n)


def calculate_tax(amount: float, tax_rate: float) -> float:
    """Calculate tax. (Deprecated: use Calculator.calculate_tax)"""
    return Calculator.calculate_tax(amount, tax_rate)
