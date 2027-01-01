from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNileTilesEstimate(TransactionCase):

    def _estimate(self, area, box_area):
        return self.env['nile.tiles.estimate'].create({'name': 'Kitchen', 'area': area, 'box_area': box_area})

    def test_waste_is_added_to_the_area(self):
        self.assertEqual(self._estimate(2.88, 1.44).boxes, 3)

    def test_exactly_full_boxes_add_no_extra_box(self):
        self.assertEqual(self._estimate(48, 1.44).boxes, 35)
        self.assertEqual(self._estimate(96, 1.44).boxes, 70)
        self.assertEqual(self._estimate(20, 1.05).boxes, 20)

    def test_just_over_and_just_under_a_full_box(self):
        self.assertEqual(self._estimate(48.01, 1.44).boxes, 36)
        self.assertEqual(self._estimate(47.99, 1.44).boxes, 35)

    def test_part_of_a_box_rounds_up(self):
        self.assertEqual(self._estimate(30, 1.44).boxes, 22)
        self.assertEqual(self._estimate(0.01, 1.44).boxes, 1)

    def test_nothing_to_deliver(self):
        self.assertEqual(self._estimate(0, 1.44).boxes, 0)
        self.assertEqual(self._estimate(30, 0).boxes, 0)

    def test_compute_leaves_the_inputs_unchanged(self):
        estimate = self._estimate(30, 1.44)
        self.assertEqual(estimate.boxes, 22)
        self.assertAlmostEqual(estimate.area, 30, places=2)
        self.assertAlmostEqual(estimate.box_area, 1.44, places=2)

    def test_boxes_is_an_integer(self):
        self.assertIs(type(self._estimate(30, 1.44).boxes), int)

    def test_editing_the_area_updates_the_boxes(self):
        estimate = self._estimate(30, 1.44)
        self.assertEqual(estimate.boxes, 22)
        estimate.write({'area': 48})
        self.assertEqual(estimate.boxes, 35)
