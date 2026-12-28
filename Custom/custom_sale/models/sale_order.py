from odoo import api, fields, models, _
from odoo.exceptions import UserError,ValidationError



class SaleOrder(models.Model):
    _inherit = "sale.order"


    #Many order -> one pickup points
    pickup_point_id = fields.Many2one(
        "pickup.point", 
        string="Pickup Point")
    
    is_priority = fields.Boolean(
        string="Priority Order"
        )

    def action_confirm(self):
        for order in self:
            if order.is_priority and not order.pickup_point_id:
                raise UserError(_("Select a pickup point for priority orders."))

            if not order.pickup_point_id and any(
                line.product_id.require_pickup for line in order.order_line
            ):
                raise UserError(_("One or more products require a pickup point."))

            for line in order.order_line:
                max_qty = line.product_id.max_order_qty
                if max_qty > 0 and line.product_uom_qty > max_qty:
                    raise UserError(
                        _("Order line quantity exceeds allowed product limit.")
                    )

        res = super().action_confirm()
        return {
            'type' : 'ir.actions.client',
            'tag' : 'display_notification',
            'params' : {
                'title' : 'Confirm',
                'message' : "order has confirmed!"
            }
        }


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    shelf_location = fields.Char(
        related="product_id.shelf_location",
        string="Shelf Location",
        readonly=True,
    )

    @api.onchange("product_uom_qty", "product_id")
    def _onchange_check_max_order_qty(self):
        if self.product_id and self.product_id.max_order_qty > 0 and self.product_uom_qty > self.product_id.max_order_qty:
            self.product_uom_qty = self.product_id.max_order_qty
            return {
                "warning": {
                    "title": "Limit Exceeded",
                    "message": f"Max quantity allowed is {self.product_id.max_order_qty}.",
                }
            }


class SaleCustomerFeedback(models.Model):
    _inherit = "sale.order"

    customer_feedback = fields.Char(
        string="Customer Feedback"
    )
    customer_rating = fields.Integer(
        string="Customer Rating"
    )
    is_priority_customer = fields.Boolean(
        string = "Priority Customer"
    )
    customer_category = fields.Selection(
        [('regular', "Regular"),
         ('premium', 'Premium'),
         ('vip', 'VIP'),
         ],
        string="Customer Category",
        default='regular',
        required=True
    )

    sales_coordinator_id = fields.Many2one(
        string="Sales Coordinator",
        comodel_name = "hr.employee",
        required=False
    )

    followup_ids = fields.One2many(
        'custom.sale.followup',
        'sale_order_id',
        string="Follow-ups"
    )

    sales_support_ids = fields.Many2many(
       'hr.employee',
       string="Sales Support Team",
       required=False
    )


    total_products = fields.Integer(
        string="Total Products",
        compute = '_compute_total_product'
    )
    total_quantity = fields.Float(
        string="Total Quantity",
        compute = '_compute_total_quantity'
    )

    @api.depends('order_line')
    def _compute_total_product(self):
        for rec in self:
            rec.total_products = len(rec.order_line.filtered(lambda l: not l.display_type))
            

    @api.depends('order_line.product_uom_qty')
    def _compute_total_quantity(self):
        for rec in self:
            rec.total_quantity = sum(rec.order_line.filtered(lambda l: not l.display_type).mapped('product_uom_qty'))


    @api.onchange('customer_category')
    def _onchange_priority_customer(self):
        for rec in self:
            if rec.customer_category == 'vip':
                rec.is_priority_customer = True
            else:   
                rec.is_priority_customer = False


    @api.constrains('customer_rating')
    def _constrains_customer_rating(self):
        for rec in self:
            if rec.customer_rating < 1 or rec.customer_rating>5:
                raise ValidationError(
                    "Customer rating must be between 1 or 5"
                )          
