from odoo import _, api, fields, models
import logging

_logger = logging.getLogger(__name__)
class ResPartner(models.Model):
    _inherit = 'res.partner'

    support_email = fields.Char(string='Email reclamos')
    sales_email = fields.Char(string='Email cobranzas')
    purchase_email = fields.Char(string='Email compras')