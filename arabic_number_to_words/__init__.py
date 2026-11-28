"""Write Arabic numbers in words (تفقيط) for contracts, invoices and receipts."""

from .words import CURRENCIES, tafqit, to_words

__all__ = ["to_words", "tafqit", "CURRENCIES"]
__version__ = "1.0.0"
