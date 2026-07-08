# -*- coding: utf-8 -*-

import time
from odoo import api, models, _
from odoo.exceptions import UserError
from datetime import datetime
from dateutil.relativedelta import relativedelta
import logging
import re 
from odoo.addons.cm_utils.models.tools import format_amount_to_integer
from ..function.balance import get_accounts_balance


_logger = logging.getLogger("Logger ==========")


class PartnerXlsx(models.AbstractModel):
    _name = 'report.aft_dsf.rapport_balance_xls'
    _inherit = 'report.report_xlsx.abstract'


    def generate_xlsx_report(self, workbook, data, line):
        if not data.get('form') or not self.env.context.get('active_model'):
            raise UserError(
                _("Form content is missing, this report cannot be printed."))

        y = datetime.strptime(data['form']['fin'],
                                '%Y-%m-%d').date().year
        self.model = self.env.context.get('active_model')
        docs = self.env[self.model].browse(
            self.env.context.get('active_ids', []))
        accounts = docs if self.model == 'account.account' else self.env['account.account'].search([])
        account_res = get_accounts_balance(self,accounts,data['form']['debut'],data['form']['fin'])
        account_bil = [a for a in account_res if a['internal_group'] in ['equity','asset','liability']]
        account_cres = [a for a in account_res if a['internal_group'] in ['expense','income']]
        b = {}
        bal = sum([l for p in account_bil for(k, l) in p.items() if k == 'balance'])
        b['cred'] =   (abs(bal)) if bal < 0 else 0.0
        b['deb'] =   (abs(bal)) if bal > 0 else 0.0
        b['creditl'] =   (sum([l for p in account_bil for(k, l)
                           in p.items() if k == 'creditl']))
        b['debitl'] =   (sum([l for p in account_bil for(k, l)
                          in p.items() if k == 'debitl']))
        b['creditn'] =   (sum([l for p in account_bil for(k, l)
                           in p.items() if k == 'creditn']))
        b['debitn'] =   (sum([l for p in account_bil for(k, l)
                          in p.items() if k == 'debitn']))
        cr = {}
        balc = sum([l for p in account_cres for(k, l) in p.items() if k == 'balance'])
        cr['cred'] =   (abs(balc)) if balc < 0 else 0.0
        cr['deb'] =   (abs(balc)) if balc > 0 else 0.0
        cr['creditl'] =   (sum([l for p in account_cres for(k, l)
                           in p.items() if k == 'creditl']))
        cr['debitl'] =   (sum([l for p in account_cres for(k, l)
                          in p.items() if k == 'debitl']))
        cr['creditn'] =   (sum([l for p in account_cres for(k, l)
                           in p.items() if k == 'creditn']))
        cr['debitn'] =   (sum([l for p in account_cres for(k, l)
                          in p.items() if k == 'debitn']))
        t = {}
        balt = sum([l for p in account_res for(k, l) in p.items() if k == 'balance'])
        t['cred'] =   (abs(balt)) if balt < 0 else 0.0
        t['deb'] =   (abs(balt)) if balt > 0 else 0.0
        t['creditl'] =   (sum([l for p in account_res for(k, l)
                           in p.items() if k == 'creditl']))
        t['debitl'] =   (sum([l for p in account_res for(k, l)
                          in p.items() if k == 'debitl']))
        t['creditn'] =   (sum([l for p in account_res for(k, l)
                           in p.items() if k == 'creditn']))
        t['debitn'] =   (sum([l for p in account_res for(k, l)
                          in p.items() if k == 'debitn']))
        sheet = workbook.add_worksheet('Report')
        bold0 = workbook.add_format({'bold': True, 'font_name': 'Times New Roman',
                                   'font_size': 15, 'align': 'vcenter', 'align': 'center', 'border': 1})
        bold = workbook.add_format({'bold': True, 'font_name': 'Times New Roman',
                                   'font_size': 12, 'align': 'vcenter', 'align': 'center', 'border': 1})
        sheet.set_column('A:A', 10)
        sheet.set_column('B:B', 45)
        sheet.set_column('C:C', 8)
        sheet.set_column('D:D', 8)
        sheet.set_column('E:E', 8)
        sheet.set_column('F:F', 8)
        sheet.set_column('G:G', 8)
        sheet.set_column('H:H', 8)

        sheet.merge_range('B10:B11', 'Intitulé', bold)
        sheet.merge_range('A10:A11', 'Numéro de Compte', bold)
        sheet.merge_range('C10:D10', 'Solde d ouverture', bold)
        sheet.merge_range('E10:F10', 'Mouvement', bold)
        sheet.merge_range('G10:H10', 'Solde de cloture', bold)
        sheet.merge_range(
            'A3:H5', 'BALANCE DE VÉRIFICATION  '+str(y), bold0)

        sheet.write(10, 2, u'Débit', bold)
        sheet.write(10, 3, u'Crédit', bold)
        sheet.write(10, 4, u'Débit', bold)
        sheet.write(10, 5, u'Crédit', bold)
        sheet.write(10, 6, u'Débit', bold)
        sheet.write(10, 7, u'Crédit', bold)
        r = 12
        for a in account_res:
            c = 0
            sheet.write(r, c, a.get('code'), bold)
            c += 1
            sheet.write(r, c, a.get('name'), bold)
            c += 1
            sheet.write(r, c, a.get('debitl'), bold)
            c += 1
            sheet.write(r, c, a.get('creditl'), bold)
            c += 1
            sheet.write(r, c, a.get('debitn'), bold)
            c += 1
            sheet.write(r, c, a.get('creditn'), bold)
            c += 1
            sheet.write(r, c, a.get('deb'), bold)
            c += 1
            sheet.write(r, c, a.get('cred'), bold)
            c += 1
            r += 1
        c = 0
        sheet.write(r, c, " ", bold)
        c += 1
        sheet.write(r, c, 'Totaux Comptes de Bilan', bold)
        c += 1
        sheet.write(r, c, b.get('debitl'), bold)
        c += 1
        sheet.write(r, c, b.get('creditl'), bold)
        c += 1
        sheet.write(r, c, b.get('debitn'), bold)
        c += 1
        sheet.write(r, c, b.get('creditn'), bold)
        c += 1
        sheet.write(r, c, b.get('deb'), bold)
        c += 1
        sheet.write(r, c, b.get('cred'), bold)
        c += 1
        r += 1
        c = 0
        sheet.write(r, c, " ", bold)
        c += 1
        sheet.write(r, c, 'Totaux Compte de Résultat', bold)
        c += 1
        sheet.write(r, c, cr.get('debitl'), bold)
        c += 1
        sheet.write(r, c, cr.get('creditl'), bold)
        c += 1
        sheet.write(r, c, cr.get('debitn'), bold)
        c += 1
        sheet.write(r, c,cr.get('creditn'), bold)
        c += 1
        sheet.write(r, c, cr.get('deb'), bold)
        c += 1
        sheet.write(r, c, cr.get('cred'), bold)
        c += 1
        r += 1
        c = 0
        sheet.write(r, c, " ", bold)
        c += 1
        sheet.write(r, c, 'TOTAUX  de la Balance', bold)
        c += 1
        sheet.write(r, c, t.get('debitl'), bold)
        c += 1
        sheet.write(r, c, t.get('creditl'), bold)
        c += 1
        sheet.write(r, c, t.get('debitn'), bold)
        c += 1
        sheet.write(r, c, t.get('creditn'), bold)
        c += 1
        sheet.write(r, c, t.get('deb'), bold)
        c += 1
        sheet.write(r, c, t.get('cred'), bold)
        c += 1
        r += 1

class ReportTrialBalance(models.AbstractModel):
    _name = 'report.aft_dsf.rapport_balance'


    @api.model
    def _get_report_values(self, docids, data=None):
        if not data.get('form') or not self.env.context.get('active_model'):
            raise UserError(_("Form content is missing, this report cannot be printed."))
        self.model = self.env.context.get('active_model')
        docs = self.env[self.model].browse(self.env.context.get('active_ids', []))
        y = datetime.strptime(data['form']['fin'],
                                '%Y-%m-%d').date().year
        debt = datetime.strptime(data['form']['debut'],
                                '%Y-%m-%d').date()
        fini = datetime.strptime(data['form']['fin'],
                                '%Y-%m-%d').date()
        self.model = self.env.context.get('active_model')
        docs = self.env[self.model].browse(
            self.env.context.get('active_ids', []))
        accounts = docs if self.model == 'account.account' else self.env['account.account'].search([])
        account_res = get_accounts_balance(self,accounts,data['form']['debut'],data['form']['fin'])
        account_bil = [a for a in account_res if a['internal_group'] in ['equity','asset','liability']]
        account_cres = [a for a in account_res if a['internal_group'] in ['expense','income']]
        b = {}
        bal = sum([l for p in account_bil for(k, l) in p.items() if k == 'balance'])
        b['cred'] =   (abs(bal)) if bal < 0 else 0.0
        b['deb'] =   (abs(bal)) if bal > 0 else 0.0
        b['creditl'] =   (sum([l for p in account_bil for(k, l)
                           in p.items() if k == 'creditl']))
        b['debitl'] =   (sum([l for p in account_bil for(k, l)
                          in p.items() if k == 'debitl']))
        b['creditn'] =   (sum([l for p in account_bil for(k, l)
                           in p.items() if k == 'creditn']))
        b['debitn'] =   (sum([l for p in account_bil for(k, l)
                          in p.items() if k == 'debitn']))
        cr = {}
        balc = sum([l for p in account_cres for(k, l) in p.items() if k == 'balance'])
        cr['cred'] =   (abs(balc)) if balc < 0 else 0.0
        cr['deb'] =   (abs(balc)) if balc > 0 else 0.0
        cr['creditl'] =   (sum([l for p in account_cres for(k, l)
                           in p.items() if k == 'creditl']))
        cr['debitl'] =   (sum([l for p in account_cres for(k, l)
                          in p.items() if k == 'debitl']))
        cr['creditn'] =   (sum([l for p in account_cres for(k, l)
                           in p.items() if k == 'creditn']))
        cr['debitn'] =   (sum([l for p in account_cres for(k, l)
                          in p.items() if k == 'debitn']))
        t = {}
        balt = sum([l for p in account_res for(k, l) in p.items() if k == 'balance'])
        t['cred'] =   (abs(balt)) if balt < 0 else 0.0
        t['deb'] =   (abs(balt)) if balt > 0 else 0.0
        t['creditl'] =   (sum([l for p in account_res for(k, l)
                           in p.items() if k == 'creditl']))
        t['debitl'] =   (sum([l for p in account_res for(k, l)
                          in p.items() if k == 'debitl']))
        t['creditn'] =   (sum([l for p in account_res for(k, l)
                           in p.items() if k == 'creditn']))
        t['debitn'] =   (sum([l for p in account_res for(k, l)
                          in p.items() if k == 'debitn']))
                    
        return {
            'doc_ids': self.ids,
            'doc_model': self.model,
            'data': data['form'],
            'docs': docs,
            'time': time,
            'Accounts': account_res,
            'y': y,
            'd': debt,
            'f': fini,
            't': t,
            'c': cr,
            'b': b,
            'format_amount_to_integer': format_amount_to_integer,
        }
