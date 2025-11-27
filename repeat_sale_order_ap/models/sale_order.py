# -*- coding: utf-8 -*-
"""
Sale Order – Repeat Order Functionality
---------------------------------------

This module extends the sale.order model to provide:
1. Repeat last confirmed order.
2. Repeat order by selecting from order history via wizard.

Features:
- Provides a selection field to choose repeat mode.
- Auto-copies order lines from previously confirmed orders.
- Opens a wizard when "Choose from history" is selected.
"""

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    # -------------------------------------------------------------------------
    # Fields
    # -------------------------------------------------------------------------
    repeat_order_option = fields.Selection(
        [
            ("none", ""),
            ("last", "Last order"),
            ("history", "Choose from history"),
        ],
        string="Repeat Order",
        default="none",
        help="Choose how to repeat a previous order for this customer.",
    )

    # -------------------------------------------------------------------------
    # Helpers
    # -------------------------------------------------------------------------
    def _get_last_confirmed_sale(self, partner):
        """
        Returns the most recent confirmed sale order for the given partner.

        :param partner: res.partner record
        :return: sale.order or None
        """
        if not partner:
            return None

        domain = [
            ("partner_id", "=", partner.id),
            ("state", "=", "sale"),  # Only confirmed orders
        ]

        return self.env["sale.order"].search(domain, order="date_order desc", limit=1)

    # -------------------------------------------------------------------------
    # Main Action
    # -------------------------------------------------------------------------
    def action_apply_repeat_option(self):
        """
        Called from a button in the sale order form.

        Behavior:
        - If "Last order": copy the most recent confirmed order lines.
        - If "Choose from history": open the wizard.
        """
        self.ensure_one()

        # Customer must be set
        if not self.partner_id:
            raise UserError(
                _("Please set a customer before applying repeat order options.")
            )

        if self.repeat_order_option == "none":
            raise UserError(
                _("Please select an option: Last order or Choose from history.")
            )

        # -- Repeat Last Order -------------------------------------------------
        if self.repeat_order_option == "last":
            last_order = self._get_last_confirmed_sale(self.partner_id)
            if not last_order:
                raise UserError(_("No confirmed sale order found for this customer."))

            self._copy_lines_from_order(last_order)

            # Reset selection after applying
            self.repeat_order_option = "none"
            return True

        # -- Open History Wizard ----------------------------------------------
        if self.repeat_order_option == "history":
            return {
                "type": "ir.actions.act_window",
                "name": _("Choose Previous Sale"),
                "res_model": "repeat.sale.order.wizard",
                "view_mode": "form",
                "target": "new",
                "context": {
                    "default_partner_id": self.partner_id.id,
                    "active_sale_order_id": self.id,
                },
            }

    # -------------------------------------------------------------------------
    # Business Logic
    # -------------------------------------------------------------------------
    def _copy_lines_from_order(self, order):
        """
        Copies order lines from the provided sale.order into the current order.

        Copies:
        - product
        - quantity
        - UoM
        - unit price
        - discount
        - taxes
        - line description/name

        :param order: sale.order record
        :return: True
        """
        self.ensure_one()

        if not order:
            return False

        SaleOrderLine = self.env["sale.order.line"]

        for line in order.order_line:
            vals = {
                "order_id": self.id,
                "product_id": line.product_id.id,
                "product_uom_qty": line.product_uom_qty,
                "product_uom": line.product_uom.id,
                "price_unit": line.price_unit,
                "discount": line.discount,
                "tax_id": [(6, 0, line.tax_id.ids)] if line.tax_id else False,
                "name": line.name,
            }

            SaleOrderLine.create(vals)

        # Recompute totals
        if hasattr(self, "_compute_amount_all"):
            self._compute_amount_all()

        return True
