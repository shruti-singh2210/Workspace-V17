# -*- coding: utf-8 -*-


from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError



class SuryaProductEnhancement(models.Model):
    _inherit = 'product.template'

    is_rug = fields.Boolean(string='Is a Rug')
    standard_pieces_per_carton = fields.Integer(
        string='Standard Pieces per Carton',
        default=0,
    )
    weaving_mill_id = fields.Many2one(
        'surya.weaving.mill',
        string='Weaving Mill',
        ondelete='restrict',
    )
    quality_certificate_ids = fields.Many2many(
        'surya.quality.certificate',
        'surya_product_quality_certificate_rel',
        'product_tmpl_id',
        'certificate_id',
        string='Quality Certificates',
    )


class SuryaWeavingMill(models.Model):
    _name = 'surya.weaving.mill'
    _description = 'Weaving Mill'
    _order = 'name'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    product_ids = fields.One2many(
        'product.template',
        'weaving_mill_id',
        string='Products',
    )

    _sql_constraints = [
        ('code_unique', 'UNIQUE(code)', 'A weaving mill code must be unique.')
    ]


class SuryaQualityCertificate(models.Model):
    _name = 'surya.quality.certificate'
    _description = 'Quality Certificate'
    _order = 'name'

    name = fields.Char(string='Name', required=True)


class SuryaPurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    is_rug = fields.Boolean(
        related='product_id.product_tmpl_id.is_rug',
        string='Rug',
        store=True,
    )
    pieces_per_carton = fields.Integer(
        string='Pieces per Carton',
        default=0,
    )
    cartons = fields.Integer(string='Cartons', default=0)

    total_pieces = fields.Float(
        string='Total Pieces',
        compute='_compute_total_pieces',
        store=True,
    )
    mills_name = fields.Char(
        string='Mills Name'
    )

    mills_code = fields.Integer(
        string="Mills Code"
    )

    
    @api.depends('is_rug', 'cartons', 'pieces_per_carton')
    def _compute_total_pieces(self):
        for line in self:
            line.total_pieces = (
                line.cartons * line.pieces_per_carton
                if line.is_rug else 0
            )

    @api.depends(
        'product_packaging_qty',
        'is_rug',
        'cartons',
        'pieces_per_carton',
    )
    def _compute_product_qty(self):
        rug_lines = self.filtered('is_rug')
        for line in rug_lines:
            line.product_qty = line.cartons * line.pieces_per_carton

        normal_lines = self - rug_lines
        if normal_lines:
            super(SuryaPurchaseOrderLine, normal_lines)._compute_product_qty()

    @api.onchange('product_id')
    def _onchange_rug_product(self):
        template = self.product_id.product_tmpl_id
        if template.is_rug:
            self.pieces_per_carton = template.standard_pieces_per_carton
        else:
            self.pieces_per_carton = 0
            self.cartons = 0

    @api.onchange('cartons', 'pieces_per_carton')
    def _onchange_rug_quantity(self):
        if self.is_rug:
            self.product_qty = self.cartons * self.pieces_per_carton

    @api.constrains('is_rug', 'cartons', 'pieces_per_carton')
    def _check_rug_carton_values(self):
        for line in self:
            if line.is_rug and (
                line.cartons <= 0 or line.pieces_per_carton <= 0
            ):
                raise ValidationError(
                    'Rug lines require positive cartons and pieces per carton.'
                )
    @api.model_create_multi
    def create(self, vals_list):
        vals_list = self._prepare_rug_values(vals_list)
        lines = super().create(vals_list)
        lines.mapped('order_id')._sync_quality_check_status()
        return lines

    def write(self, values):
        values = dict(values)
        for line in self:
            vals = dict(values)

            if 'product_id' in vals:
                template = self.env['product.product'].browse(
                    vals['product_id']
                ).product_tmpl_id
                if template.is_rug:
                    vals.setdefault(
                        'pieces_per_carton',
                        template.standard_pieces_per_carton,
                    )
                    cartons = vals.get('cartons', line.cartons)
                    vals['product_qty'] = (
                        cartons * vals['pieces_per_carton']
                    )

            elif line.is_rug and any(
                field in vals for field in ('cartons', 'pieces_per_carton')
            ):
                cartons = vals.get('cartons', line.cartons)
                pieces = vals.get(
                    'pieces_per_carton', line.pieces_per_carton
                )
                vals['product_qty'] = cartons * pieces

            elif line.is_rug and 'product_qty' in vals:
                vals['product_qty'] = (
                    line.cartons * line.pieces_per_carton
                )

            super(SuryaPurchaseOrderLine, line).write(vals)
        self.mapped('order_id')._sync_quality_check_status()
        return True

    def unlink(self):
        orders = self.mapped('order_id')
        result = super().unlink()
        orders._sync_quality_check_status()
        return result

    def _prepare_rug_values(self, vals_list):
        prepared = []
        for values in vals_list:
            values = dict(values)
            product_id = values.get('product_id')
            if product_id:
                template = self.env['product.product'].browse(
                    product_id
                ).product_tmpl_id
                if template.is_rug:
                    values.setdefault(
                        'pieces_per_carton',
                        template.standard_pieces_per_carton,
                    )
                    values.setdefault('cartons', 0)
                    values['product_qty'] = (
                        values['cartons'] * values['pieces_per_carton']
                    )
            prepared.append(values)
        return prepared


class SuryaPurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    vendor_country_id = fields.Many2one(
        'res.country',
        string='Vendor Country',
        related='partner_id.country_id',
        store=True,
    )
    total_rug_pieces = fields.Float(
        string='Total Rug Pieces',
        compute='_compute_total_rug_pieces',
        store=True,
    )
    quality_check_status = fields.Selection(
        [
            ('pending', 'Pending inspection'),
            ('cleared', 'Cleared'),
            ('not_required', 'Not required'),
        ],
        string='Quality Check',
        default='pending',
        required=True,
        tracking=True,
    )
    quality_check_cleared_by = fields.Many2one(
        'res.users',
        string='Cleared By',
        readonly=True,
    )
    quality_check_cleared_date = fields.Datetime(
        string='Cleared On',
        readonly=True,
    )

 

    @api.depends('order_line.total_pieces')
    def _compute_total_rug_pieces(self):
        for order in self:
            order.total_rug_pieces = sum(
                order.order_line.mapped('total_pieces')
            )

    def _sync_quality_check_status(self):
        for order in self:
            if order.total_rug_pieces <= 100:
                order.quality_check_status = 'not_required'
                order.quality_check_cleared_by = False
                order.quality_check_cleared_date = False
            elif order.quality_check_status == 'cleared':
                order.quality_check_status = 'pending'
                order.quality_check_cleared_by = False
                order.quality_check_cleared_date = False
            else:
                order.quality_check_status = 'pending'

    def action_clear_quality_check(self):
        if not self.env.user.has_group('purchase.group_purchase_manager'):
            raise UserError('Only purchase managers can clear quality checks.')
        for order in self:
            if order.total_rug_pieces <= 100:
                raise UserError('A quality check is not required for 100 pieces or fewer.')
            order.quality_check_status = 'cleared'
            order.quality_check_cleared_by = self.env.user
            order.quality_check_cleared_date = fields.Datetime.now()

    def button_confirm(self):
        for order in self:
            order._sync_quality_check_status()
            if (
                order.total_rug_pieces > 100
                and order.quality_check_status != 'cleared'
            ):
                raise UserError(
                    'This order has more than 100 pieces and requires a '
                    'purchase manager to clear its quality check.'
                )
        return super().button_confirm()





