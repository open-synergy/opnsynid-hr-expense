# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class HrExpenseTypeProductCategory(models.Model):
    """
    Detail line linking an expense type to an allowed product category.
    Restricts which product categories employees can submit expenses
    against for a given expense type.
    """

    _name = "hr.expense_type_product_category"
    _description = "Expense Type Product Category"

    type_id = fields.Many2one(
        string="Expense Type",
        comodel_name="hr.expense_type",
        ondelete="cascade",
        required=True,
    )
    categ_id = fields.Many2one(
        string="Product Category",
        comodel_name="product.category",
        ondelete="restrict",
        required=True,
    )
    active = fields.Boolean(
        string="Active",
        default=True,
    )

    def name_get(self):
        """Return ``<expense type> - <product category>`` as the display name.

        The line has no ``name`` field, so this is overridden to keep it
        readable in Many2one dropdowns and in the chatter.

        :return: list of ``(id, name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.type_id.name or "/",
                record.categ_id.display_name or "",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search lines by expense type name or product category name.

        An empty name or a negative operator falls back to the standard
        behaviour.

        :param name: text typed by the user
        :param args: extra domain restricting the result
        :param operator: comparison operator applied to both names
        :param limit: maximum number of records
        :param name_get_uid: user used to check the access rights
        :return: matching record ids
        """
        if not name or operator in expression.NEGATIVE_TERM_OPERATORS:
            return super()._name_search(
                name,
                args=args,
                operator=operator,
                limit=limit,
                name_get_uid=name_get_uid,
            )
        domain = [
            "|",
            ("type_id.name", operator, name),
            ("categ_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
