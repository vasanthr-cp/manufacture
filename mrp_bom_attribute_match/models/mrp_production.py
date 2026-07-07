from odoo import api, models


class MrpProduction(models.Model):
    _inherit = "mrp.production"

    @api.constrains("bom_id")
    def _check_component_attributes(self):
        self.bom_id._check_component_attributes()
