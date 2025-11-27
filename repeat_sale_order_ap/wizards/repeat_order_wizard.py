# -*- coding: utf-8 -*-
"""
Repeat Sale Order Wizard
------------------------

This wizard allows users to pick a previous confirmed sale order
for the same customer and copy its order lines into the current sale order.

It is opened from the sale order form when the user selects:
Repeat Order → Choose from history.
"""

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class RepeatSaleOrderWizard(models.TransientModel):
    _name = "repeat.sale.order.wizard"
    _description = "Wizard: Select and copy a previous confirmed sale order"

    # -------------------------------------------------------------------------
    # Fields
    # -------------------------------------------------------------------------
    partner_id = fields.Many2one(
        "res.partner",
        string="Customer",
        required=True,
        help="Customer for whom the previous confirmed sale orders are shown.",
    )

    sale_order_id = fields.Many2one(
        "sale.order",
        string="Previous Confirmed Sale Order",
        domain="[('partner_id', '=', partner_id), ('state', '=', 'sale')]",
        help="List of confirmed sale orders (state='sale') belonging to the customer.",
    )

    active_sale_order_id = fields.Many2one(
        "sale.order",
        string="Target Sale Order",
        help="The active sale order where copied lines will be added.",
    )

    # -------------------------------------------------------------------------
    # Defaults
    # -------------------------------------------------------------------------
    @api.model
    def default_get(self, fields_list):
        """
        Prefill the wizard with the active sale order from context.

        Supports:
        - `active_id` from standard Odoo context
        - `active_sale_order_id` from custom context
        """
        res = super().default_get(fields_list)

        ctx = self.env.context
        active_id = ctx.get("active_id") or ctx.get("active_sale_order_id")

        # If opened from sale.order form
        if active_id and ctx.get("active_model") == "sale.order":
            res["active_sale_order_id"] = active_id

        # If explicitly passed by context
        if ctx.get("active_sale_order_id"):
            res["active_sale_order_id"] = ctx.get("active_sale_order_id")

        return res

    # -------------------------------------------------------------------------
    # Main Action
    # -------------------------------------------------------------------------
    def action_fetch_order_lines(self):
        """
        Copy lines from the selected `sale_order_id` into `active_sale_order_id`.

        Validations:
        - Must choose a confirmed sale order.
        - Target sale order must exist.
        - Only confirmed orders (state='sale') allowed.

        After copying, the wizard closes automatically.
        """
        self.ensure_one()

        if not self.sale_order_id:
            raise UserError(_("Please choose a confirmed sale order."))

        if not self.active_sale_order_id:
            raise UserError(
                _("Missing target Sale Order. Open this wizard from a Sale Order form.")
            )

        if self.sale_order_id.state != "sale":
            raise UserError(
                _("Only confirmed sale orders (state = 'sale') can be reused.")
            )

        # Delegate actual copying to sale.order method
        self.active_sale_order_id._copy_lines_from_order(self.sale_order_id)

        # Close popup
        return {"type": "ir.actions.act_window_close"}
