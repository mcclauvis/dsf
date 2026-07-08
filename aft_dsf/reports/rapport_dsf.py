# -*- coding: utf-8 -*-

import time
from odoo import api, models, _
from odoo.exceptions import UserError
from datetime import datetime
from dateutil.relativedelta import relativedelta
from .templates.bilan_vue import bilan_tmp


class DsfXlsx(models.AbstractModel):
    _name = 'report.aft_dsf.rapport_dsf_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, line):
        if not data.get('form') or not self.env.context.get('active_model'):
            raise UserError(_("Form content is missing, this report cannot be printed."))
        self.model = self.env.context.get('active_model')
        docs = self.env[self.model].browse(self.env.context.get('active_ids', []))
        accounts = docs if self.model == 'account.account' else self.env['account.account'].search([])
        bilan_tmp(self,workbook,accounts,data)
        workbook.close()




