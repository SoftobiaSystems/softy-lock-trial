from odoo import api, fields, models
from odoo.tools import float_round

# Share of the area added for waste (cutting and breakage), the same for every estimate.
WASTE_RATE = 0.05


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
            if not estimate.box_area:
                estimate.boxes = 0
                continue
            area_with_waste = estimate.area * (1 + WASTE_RATE)
            estimate.boxes = int(float_round(area_with_waste / estimate.box_area, precision_digits=0, rounding_method='UP'))
