from odoo import api, fields, models


class NileTilesEstimate(models.Model):
    _name = 'nile.tiles.estimate'
    _description = 'Tile Estimate'

    name = fields.Char(required=True)
    area = fields.Float(string='Area (m2)', digits=(12, 2), required=True)
    box_area = fields.Float(string='Area per Box (m2)', digits=(12, 2), default=1.44, required=True)
    boxes = fields.Integer(string='Boxes', compute='_compute_boxes', help='Full boxes to deliver for this area.')

    @api.depends('area', 'box_area')
    def _compute_boxes(self):
        for estimate in self:
            estimate.boxes = int(estimate.area / estimate.box_area) if estimate.box_area else 0
