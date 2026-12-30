# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class surya_purchase_enhancement(models.Model):
#     _name = 'surya_purchase_enhancement.surya_purchase_enhancement'
#     _description = 'surya_purchase_enhancement.surya_purchase_enhancement'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

