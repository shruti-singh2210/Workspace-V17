from odoo import api, fields, models



class Followups(models.Model):
    _name = "custom.sale.followup"

    sale_order_id = fields.Many2one(
        'sale.order',
        string="Sales Order"
    )
    description = fields.Char(
        string="Description"
    )
    followup_date = fields.Date(
        string="Follow-up-date"
    )

