from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNileTilesEstimate(TransactionCase):

    def test_an_area_of_whole_boxes(self):
        estimate = self.env['nile.tiles.estimate'].create({'name': 'Kitchen', 'area': 2.88, 'box_area': 1.44})
        self.assertEqual(estimate.boxes, 2)
