# Repeat Sale Order AP

Module: `repeat_sale_order_ap`

Purpose: Quickly repeat customer sale quotations by reusing the last confirmed order or selecting from a customer’s confirmed order history.

## Overview

This module streamlines repeat orders for frequent customers by allowing sales users to copy a previous confirmed sale order (or choose from the customer's order history) into a new quotation. It preserves order lines, taxes, unit prices, discounts, notes, and client references so sales teams can create new quotations faster and with less manual entry.

## Features

- Repeat a customer's last confirmed sale order or pick any confirmed order from that customer's history.
- Copy all order lines (product, quantity, unit price, discount, taxes, analytic tags where applicable).
- Copy internal and customer-facing notes and client order references.
- Post an audit message on the created quotation describing the source order used.
- Simple wizard UI integrated into the Sale Order form.
- Validations to ensure the selected source order(s) are in allowed states.

## Usage

1. Go to Sales > Orders > Quotations.  
2. Open a quotation or create a new one.  
3. Use the action/button provided by this module (e.g. `Repeat from History` or `Repeat Last Order`).  
4. A wizard appears letting you choose the source order (last confirmed or select from history) and options.  
5. Confirm to copy the order lines and metadata into the current quotation.

The module is designed to be straightforward for sales users; minimal setup is required.

## Wizard Options (typical)

- Source Order: Choose the last confirmed order or pick any confirmed order from the customer's history.  
- Include Notes: Option to include source order notes in the new quotation.  
- Include Client Order Reference: Copy client reference if present.  
- Replace Current Lines / Append: Option to replace the current quotation's lines or append copied lines.

## Constraints & Validation

- Only confirmed orders are offered as source records for repeating (to ensure accurate pricing/lines).  
- The wizard validates the customer on the target quotation; if no customer is set it will request one.  
- Custom fields on sale orders may not be copied automatically — extend the module if you need extra fields copied.

## Installation

1. Put the `repeat_sale_order_ap` folder into your Odoo `addons` path (for this repo it lives under `custom/`).  
2. Restart Odoo.  
3. Update the Apps list and install `Repeat Sale Order From History` (or use the module technical name `repeat_sale_order_ap`).  

From command line (example):

```bash
# from your Odoo root
./odoo-bin -c /path/to/odoo.conf -d <your_db> -u repeat_sale_order_ap
```

## Technical Details

- Module name: `repeat_sale_order_ap`  
- Depends on: `sale` (or `sale_management`, depending on your instance)  
- Adds a transient model (wizard) and server-side logic in `models/sale_order.py`  
- No new permanent database tables are created (uses existing `sale.order` and `sale.order.line`)  

Typical layout:
```
repeat_sale_order_ap/
├── __init__.py
├── __manifest__.py
├── models/
│   └── sale_order.py
├── wizards/
│   ├── __init__.py
│   └── repeat_order_wizard_views.xml
├── views/
│   └── sale_order_views.xml
├── security/
│   └── ir.model.access.csv
└── README.md
```

## Security & Access

- Typical access control is provided via `security/ir.model.access.csv`.  
- You can restrict who can use the repeat functionality (Sales User vs Sales Manager) by adjusting access rights in that file.

## Best Practices

- Prefer to review the copied quotation after repeating, to ensure prices, taxes, and discounts are still valid.  
- If customers frequently reorder similar products, consider making product templates and pricelists consistent to reduce manual adjustments.  
- Extend the module in a safe manner if your instance has many custom fields that must be preserved.

## Known Limitations

- Custom non-standard fields are not automatically copied; add explicit mapping for such fields in `models/sale_order.py` if required.  
- This module focuses on copying confirmed historical orders into quotations — it does not perform inventory/stock reconciliation or merge confirmed orders.

## Support

Author: Ayush Polara  
Contact: ayushpolara@gmail.com

## License

LGPL-3



