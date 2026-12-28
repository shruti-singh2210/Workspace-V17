from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    require_pickup = fields.Boolean(string="Require Pickup Point")
    max_order_qty = fields.Float(string="Max Order Quantity", default=0.0)
    shelf_location = fields.Char(string="Shelf Location")

    @api.constrains("max_order_qty")
    def _check_max_order_qty(self):
        for rec in self:
            if rec.max_order_qty < 0:
                raise ValidationError(_("Maximum order quantity cannot be negativeeeee."))

class ProductTemplate(models.Model):
    _inherit = 'account.move'

    test_field= fields.Char(string="Test Field")




class ProductTemplate(models.Model):
    _inherit = 'account.move.line'

    test_field= fields.Char(string="Test Field")