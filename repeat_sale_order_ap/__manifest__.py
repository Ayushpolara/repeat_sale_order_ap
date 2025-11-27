# -*- coding: utf-8 -*-
{
    "name": "Repeat Sale Order From History",
    "version": "18.0.0.0.0",
    "category": "Sales",
    "summary": "Easily repeat customer sale orders by reusing the last order or selecting from full order history. Automatically copy products, quantities, prices, and taxes into the current sale order.",
    "description": """
Repeat Sale Order
=================
Enhance your sales workflow by enabling quick order repetition from past confirmed sales.

Features:
---------
* Repeat customer’s last confirmed sale order
* Choose from customer’s complete confirmed sale history
* Automatically copy order lines into the new quote
* Smooth and simple UI integration in the Sale Order form

This module saves time and reduces manual effort when customers frequently reorder the same products.
    """,
    "author": "Ayush Polara",
    "website": "http://in.linkedin.com/in/ayush-polara-017b4b221",
    "license": "LGPL-3",
    "depends": ["sale"],
    "data": [
        "security/ir.model.access.csv",
        "views/sale_order_views.xml",
        "wizards/repeat_order_wizard_views.xml",
    ],
    "images": ["static/description/banner.gif"],
    "installable": True,
    "application": False,
    "auto_install": False,
    "price": 0.00,
    "currency": "EUR",
}
