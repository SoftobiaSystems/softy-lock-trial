from odoo import api, fields, models
from odoo.tools import float_round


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
            # A box is never sold open, so a started box counts as a full one. float_round
            # ignores the tiny remainder a division can leave, where math.ceil would add a box.
            quotient = estimate.area / estimate.box_area
            estimate.boxes = int(float_round(quotient, precision_digits=0, rounding_method='UP'))
