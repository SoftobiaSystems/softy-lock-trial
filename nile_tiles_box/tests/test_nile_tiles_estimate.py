from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNileTilesEstimate(TransactionCase):

    def test_an_area_of_whole_boxes(self):
        estimate = self.env['nile.tiles.estimate'].create({'name': 'Kitchen', 'area': 2.88, 'box_area': 1.44})
        self.assertEqual(estimate.boxes, 2)

    def _boxes(self, area, box_area=1.44):
        estimate = self.env['nile.tiles.estimate'].create({'name': 'Room', 'area': area, 'box_area': box_area})
        return estimate.boxes

    def test_part_of_a_box_counts_as_a_full_box(self):
        cases = [(10.0, 7), (10.09, 8), (1.43, 1), (1.45, 2), (0.01, 1), (1440004.33, 1000004)]
        for area, boxes in cases:
            with self.subTest(area=area, box_area=1.44):
                self.assertEqual(self._boxes(area), boxes)

    def test_an_exact_fit_gets_no_extra_box(self):
        cases = [
            (1.44, 1.44, 1), (4.32, 1.44, 3), (8.64, 1.44, 6), (12.96, 1.44, 9), (10.08, 1.44, 7),
            (2882.88, 1.44, 2002), (1440004.32, 1.44, 1000003), (0.60, 0.20, 3),
        ]
        for area, box_area, boxes in cases:
            with self.subTest(area=area, box_area=box_area):
                self.assertEqual(self._boxes(area, box_area), boxes)

    def test_no_area_per_box_gives_no_boxes(self):
        with self.subTest(area=10.0, box_area=0.0):
            self.assertEqual(self._boxes(10.0, 0.0), 0)

    def test_no_area_gives_no_boxes(self):
        with self.subTest(area=0.0, box_area=1.44):
            self.assertEqual(self._boxes(0.0), 0)
