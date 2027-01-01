from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNileTilesEstimate(TransactionCase):

    def test_an_area_of_whole_boxes(self):
        estimate = self.env['nile.tiles.estimate'].create({'name': 'Kitchen', 'area': 2.88, 'box_area': 1.44})
        self.assertEqual(estimate.boxes, 2)

    def _boxes(self, area, box_area):
        return self.env['nile.tiles.estimate'].create({'name': 'Test', 'area': area, 'box_area': box_area}).boxes

    def test_a_started_box_is_a_full_box(self):
        self.assertEqual(self._boxes(10, 1.44), 7)
        self.assertEqual(self._boxes(2.89, 1.44), 3)
        self.assertEqual(self._boxes(0.01, 1.44), 1)

    def test_an_exact_area_gets_no_extra_box(self):
        self.assertEqual(self._boxes(2.88, 1.44), 2)
        self.assertEqual(self._boxes(0.30, 0.10), 3)
        self.assertEqual(self._boxes(1440000, 1.44), 1000000)

    def test_exact_and_started_boxes_over_many_sizes(self):
        sizes = [(box_area, count) for box_area in (0.10, 0.29, 1.44, 2.56) for count in range(1, 201)]
        vals_list = []
        for box_area, count in sizes:
            vals_list.append({'name': 'Test', 'area': round(count * box_area, 2), 'box_area': box_area})
            vals_list.append({'name': 'Test', 'area': round(count * box_area + 0.01, 2), 'box_area': box_area})
        estimates = self.env['nile.tiles.estimate'].create(vals_list)
        quotients = []
        for (box_area, count), exact, started in zip(sizes, estimates[::2], estimates[1::2]):
            self.assertEqual(exact.boxes, count, 'exact area, %s boxes of %s' % (count, box_area))
            self.assertEqual(started.boxes, count + 1, 'started box, %s boxes of %s' % (count, box_area))
            quotients.append((exact.area / exact.box_area, count))
        # Without these, the sizes would not cover the remainder a division leaves.
        self.assertTrue(any(quotient > count for quotient, count in quotients))
        self.assertTrue(any(quotient < count for quotient, count in quotients))

    def test_no_area_per_box_gives_no_boxes(self):
        self.assertEqual(self._boxes(10, 0), 0)

    def test_no_area_gives_no_boxes(self):
        self.assertEqual(self._boxes(0, 1.44), 0)

    def test_a_new_area_changes_the_boxes(self):
        estimate = self.env['nile.tiles.estimate'].create({'name': 'Test', 'area': 2.88, 'box_area': 1.44})
        self.assertEqual(estimate.boxes, 2)
        estimate.write({'area': 10})
        self.assertEqual(estimate.boxes, 7)
