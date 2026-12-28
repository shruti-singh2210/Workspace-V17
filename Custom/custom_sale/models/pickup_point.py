from odoo import fields, models,api,_
from odoo.exceptions import ValidationError


class PickupPoint(models.Model):
    _name="pickup.point"
    _description = "Pickup Point"
    name = fields.Char(string="Name", required=True)
    code = fields.Char(string="Code", required=True)
    active = fields.Boolean(string="Active", default=True)


    #many pickup point -> one manager
    manager_id = fields.Many2one(
        comodel_name="res.users",
        string="Manager",
        default=lambda self:self.env.user,
    )

    #one pickup point -> many order 
    order_ids = fields.One2many(
        "sale.order",
        "pickup_point_id",
        string="Orders",
    )

    order_count = fields.Integer(
        string="Order Count",
        compute="_compute_order_count",
    )

    @api.depends("order_ids")
    def _compute_order_count(self):
            for rec in self:
                rec.order_count = len(rec.order_ids)


    @api.constrains("code")
    def _check_code(self):
            for rec in self:
                if not rec.code or len(rec.code) < 2 or " " in rec.code:
                    raise ValidationError(
                        _("Code must be at least 2 characters long and contain no spaces.")
                    )
