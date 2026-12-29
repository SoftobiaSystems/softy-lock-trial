from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    nile_short_name = fields.Char(string='Short Name (10 letters)', compute='_compute_nile_short_name')

    @api.depends('name')
    def _compute_nile_short_name(self):
        for partner in self:
            partner.nile_short_name = (partner.name or '')[:9]
