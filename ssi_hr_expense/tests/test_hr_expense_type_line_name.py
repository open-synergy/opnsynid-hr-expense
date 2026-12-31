# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestHrExpenseTypeLineName(YamlTransactionCase):
    """Cover display name and name search of the expense type lines."""

    def setUp(self):
        """Prepare one expense type with a product and a category line."""
        super().setUp()
        self.expense_type = self.env["hr.expense_type"].create(
            {"name": "Tour Type X", "code": "LINENAME001"}
        )
        self.category = self.env["product.category"].create(
            {"name": "Zulu Line Category"}
        )
        self.product = self.env["product.product"].create({"name": "Zulu Line Product"})
        self.product_line = self.env["hr.expense_type_product"].create(
            {"type_id": self.expense_type.id, "product_id": self.product.id}
        )
        self.category_line = self.env["hr.expense_type_product_category"].create(
            {"type_id": self.expense_type.id, "categ_id": self.category.id}
        )

    def _search_ids(self, model, name):
        """Return the ids found by ``name_search`` on a line model.

        :param model: name of the line model
        :param name: text to search for
        :return: list of record ids
        """
        return [result[0] for result in self.env[model].name_search(name)]

    def test_product_line_name_get(self):
        """Assert the display name of a product line.

        Pure Python - trigger P1 (L-01: the ``call`` action discards the
        return value of ``name_get``).
        """
        self.assertEqual(
            self.product_line.name_get(),
            [
                (
                    self.product_line.id,
                    "Tour Type X - %s" % self.product.display_name,
                )
            ],
        )

    def test_category_line_name_get(self):
        """Assert the display name of a product category line.

        Pure Python - trigger P1 (L-01: the ``call`` action discards the
        return value of ``name_get``).
        """
        self.assertEqual(
            self.category_line.name_get(),
            [
                (
                    self.category_line.id,
                    "Tour Type X - %s" % self.category.display_name,
                )
            ],
        )

    def test_name_get_without_target_does_not_print_false(self):
        """Assert lines without product or category never show ``False``.

        Pure Python - trigger P1 (L-01: the ``call`` action discards the
        return value of ``name_get``).
        """
        for model in (
            "hr.expense_type_product",
            "hr.expense_type_product_category",
        ):
            record = self.env[model].new({"type_id": self.expense_type.id})
            self.assertEqual(record.name_get()[0][1], "Tour Type X - ")

    def test_product_line_name_search(self):
        """Assert a product line is found by product or type name only.

        Pure Python - trigger P1 (L-01: the ``call`` action discards the
        result of ``name_search``).
        """
        model = "hr.expense_type_product"
        self.assertIn(
            self.product_line.id, self._search_ids(model, "Zulu Line Product")
        )
        self.assertIn(self.product_line.id, self._search_ids(model, "Tour Type X"))
        self.assertNotIn(
            self.product_line.id, self._search_ids(model, "No Such Text Qqq")
        )

    def test_category_line_name_search(self):
        """Assert a category line is found by category or type name only.

        Pure Python - trigger P1 (L-01: the ``call`` action discards the
        result of ``name_search``).
        """
        model = "hr.expense_type_product_category"
        self.assertIn(
            self.category_line.id, self._search_ids(model, "Zulu Line Category")
        )
        self.assertIn(self.category_line.id, self._search_ids(model, "Tour Type X"))
        self.assertNotIn(
            self.category_line.id, self._search_ids(model, "No Such Text Qqq")
        )
