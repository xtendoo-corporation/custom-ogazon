# Copyright 2021 Xtendoo (https://xtendoo.es)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import api, fields, models


class SettlementLine(models.Model):
    _inherit = "sale.commission.settlement.line"

    invoice_id = fields.Many2one(
        comodel_name='account.move',
        string='Factura',
        store=True,
        compute="_compute_invoice_id"
    )

    @api.depends('invoice_line_id', 'invoice_line_id.move_id')
    def _compute_invoice_id(self):
        for record in self:
            record.invoice_id = record.invoice_line_id.move_id if record.invoice_line_id else False
