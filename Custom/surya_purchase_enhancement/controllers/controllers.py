# -*- coding: utf-8 -*-
# from odoo import http


# class SuryaPurchaseEnhancement(http.Controller):
#     @http.route('/surya_purchase_enhancement/surya_purchase_enhancement', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/surya_purchase_enhancement/surya_purchase_enhancement/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('surya_purchase_enhancement.listing', {
#             'root': '/surya_purchase_enhancement/surya_purchase_enhancement',
#             'objects': http.request.env['surya_purchase_enhancement.surya_purchase_enhancement'].search([]),
#         })

#     @http.route('/surya_purchase_enhancement/surya_purchase_enhancement/objects/<model("surya_purchase_enhancement.surya_purchase_enhancement"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('surya_purchase_enhancement.object', {
#             'object': obj
#         })

