from datetime import date
from decimal import Decimal

from invoices import overdue_report

AS_OF = date(2026, 3, 15)

SAMPLE = [
    {"id": "INV-1001", "currency": "INR", "amount": "12000.00", "due": "2026-02-28"},
    {"id": "INV-1002", "currency": "INR", "amount": "8500.50", "paid": "8500.50", "due": "2026-03-01"},
    {"id": "INV-1003", "currency": "USD", "amount": "640.00", "paid": "140.00", "due": "2026-03-10"},
    {"id": "INV-1004", "currency": "INR", "amount": "3000.00", "due": "2026-04-30"},
    {"id": "INV-1005", "currency": "USD", "amount": "99.99", "due": "2026-05-15"},
]


def test_long_past_due_invoices_are_overdue():
    report = overdue_report(SAMPLE, AS_OF)
    assert "INV-1001" in report["overdue"]
    assert "INV-1003" in report["overdue"]


def test_future_invoices_are_not_overdue():
    report = overdue_report(SAMPLE, AS_OF)
    assert "INV-1004" not in report["overdue"]
    assert "INV-1005" not in report["overdue"]


def test_paid_invoices_are_left_out():
    report = overdue_report(SAMPLE, AS_OF)
    assert "INV-1002" not in report["overdue"]


def test_overdue_list_is_oldest_first():
    report = overdue_report(SAMPLE, AS_OF)
    assert report["overdue"] == ["INV-1001", "INV-1003"]


def test_outstanding_totals_per_currency():
    report = overdue_report(SAMPLE, AS_OF)
    assert report["outstanding"] == {
        "INR": Decimal("15000.00"),
        "USD": Decimal("599.99"),
    }


def test_no_invoices():
    assert overdue_report([], AS_OF) == {"overdue": [], "outstanding": {}}
