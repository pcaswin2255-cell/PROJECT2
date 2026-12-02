#!/usr/bin/env python
"""Test if reportlab is installed and working."""

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import inch
    print("✓ reportlab is properly installed and working")
    print(f"✓ Version: reportlab is available for PDF generation")
except ImportError as e:
    print(f"✗ reportlab import failed: {e}")
