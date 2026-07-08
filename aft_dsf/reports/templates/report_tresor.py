# -*- coding: utf-8 -*-

import time
from odoo import api, models, _
from odoo.exceptions import UserError
from datetime import datetime
from dateutil.relativedelta import relativedelta
from odoo.addons.cm_utils.models.tools import format_amount_to_integer
import logging
from ..function.balance import get_accounts_bilan


_logger = logging.getLogger(__name__)


class ReportTFT(models.AbstractModel):
    _name = 'report.accounting_pdf_reports.report_tresor'
    _inherit = ['report.accounting_pdf_reports.report_compte_resultat','report.accounting_pdf_reports.report_bilan']



    @api.model
    def _get_report_values(self, docids, data=None):
        if not data.get('form') or not self.env.context.get('active_model'):
            raise UserError(_("Form content is missing, this report cannot be printed."))
        self.model = self.env.context.get('active_model')
        docs = self.env[self.model].browse(self.env.context.get('active_ids', []))
        accounts = docs if self.model == 'account.account' else self.env['account.account'].search([])
        bil = get_accounts_bilan(self,accounts, data)
        # bil = self.get_accounts_bil(accounts, data)
        cr = self._get_accounts_cr(accounts, data)
        dta = {}
        res = {}
        res['date_debut'] = str(datetime.strptime(data['form']['date_debut'],'%Y-%m-%d').date() - relativedelta(years=1))
        res['date_fin'] = str(datetime.strptime(data['form']['date_fin'],'%Y-%m-%d').date() - relativedelta(years=1))
        # res['date_debut'] = data['form']['date_debut'] - relativedelta(years=1)
        # res['date_fin'] = data['form']['date_fin'] - relativedelta(years=1)
        dta['form'] = res
        # bil_l = self.get_accounts_bil(accounts, dta)
        bil_l = get_accounts_bilan(self,accounts, dta)

        cr_l = self._get_accounts_cr(accounts, dta)
        X2 = dict((fn, 0) for fn in ['ZA', 'ZB', 'ZC', 'ZD', 'ZE', 'ZF', 'ZG', 'ZH'])
        X = dict((fn, 0) for fn in ['ZA', 'ZB', 'ZC', 'ZD', 'ZE', 'ZF', 'ZG', 'ZH'])
        # Y = dict((fn, 0) for fn in ['AD', 'AI', 'AQ', 'AZ', 'BG', 'BK', 'BT', 'BZ'])

        LAST = dict((fn, []) for fn in ['FA', 'FB', 'FC', 'FD', 'FE', 'FG', 'FH', 'FJ', 'FK', 'FL', 'FM', 'FN', 'FO', 'FP', 'FQ', 'FI'])
        FLUX = dict((fn, 0) for fn in ['FA', 'FB', 'FC', 'FD', 'FE', 'FG', 'FH', 'FJ', 'FK', 'FL', 'FM', 'FN', 'FO', 'FP', 'FQ', 'FI'])

            #################################################################################""
        #Flux de opérationnel
        #FLUX['FA'] = cr[2].get('XI') - cr[1].get('TJ') - cr[1].get('TL') - cr[1].get('TN') + cr[0].get('RL') + cr[0].get('RN') + cr[0].get('RO')
        FLUX['FA'] = cr[2].get('XD') + sum([l.get('balance') for l in cr[1].get('TO')]) + sum([l.get('balance') for l in cr[1].get('TK')]) - sum([l.get('balance') for l in cr[0].get('RM')]) - sum([l.get('balance') for l in cr[0].get('RS')])
        FLUX['FB'] = sum([l.get('balancep') for l in bil[0].get('BA')]) - sum([l.get('balance') for l in bil[0].get('BA')]) 
        FLUX['FC'] = sum([l.get('balancep') for l in bil[0].get('BB')]) - sum([l.get('balance') for l in bil[0].get('BB')]) 
        FLUX['FD'] = bil[5].get('BG') - bil[3].get('BG')
        FLUX['FE'] = bil[3].get('DP') - bil[5].get('DP')
        #flux d'investissement
        FLUX['FF'] = bil[5].get('AD') - bil[3].get('AD')
        FLUX['FG'] = bil[5].get('AI') - bil[3].get('AI')
        FLUX['FH'] = bil[5].get('AQ') - bil[3].get('AQ')
        FLUX['FI'] = sum([l.get('balance') for l in cr[1].get('TN1')])
        FLUX['FJ'] = sum([l.get('balance') for l in cr[1].get('TN2')])
        #flux de financement
        FLUX['FK'] = sum([l.get('balance') for l in bil[2].get('CA')]) - sum([l.get('balancep') for l in bil[2].get('CA')])
        FLUX['FL'] = sum([l.get('balance') for l in bil[2].get('CL')])
        FLUX['FM'] = -sum([l.get('balance') for l in bil[2].get('CM')])
        FLUX['FN'] = -sum([l.get('balance') for l in bil[2].get('CD')])
        #Flux de trésorerie provenant du financement par les capitaux étrangers
        FLUX['FO'] = sum([l.get('balance') for l in bil[2].get('DD')])
        FLUX['FP'] = sum([l.get('balance') for l in bil[2].get('DD')])
        FLUX['FQ'] = -sum([l.get('balance') for l in bil[2].get('DD')])
        # _logger.info('#################################################################################')
        # _logger.info('#################################################################################')
        # _logger.info(FLUX)
        # Flux de opérationnel
        #FLUX['FA'] = cr[2].get('XI') - cr[1].get('TJ') - cr[1].get('TL') - cr[1].get('TN') + cr[0].get('RL') + cr[0].get('RN') + cr[0].get('RO')
        LAST['FA'] = cr_l[2].get('XD') + sum([l.get('balance') for l in cr_l[1].get('TO')]) + sum([l.get('balance') for l in cr_l[1].get('TK')]) - sum([l.get('balance') for l in cr_l[0].get('RM')]) - sum([l.get('balance') for l in cr_l[0].get('RS')])
        LAST['FB'] = sum([l.get('balancep') for l in bil_l[0].get('BA')]) - sum([l.get('balance') for l in bil_l[0].get('BA')]) 
        LAST['FC'] = sum([l.get('balancep') for l in bil_l[0].get('BB')]) - sum([l.get('balance') for l in bil_l[0].get('BB')]) 
        LAST['FD'] = bil_l[5].get('BG') - bil_l[3].get('BG')
        LAST['FE'] = bil_l[3].get('DP') - bil_l[5].get('DP')
        #LAST d'investissement
        LAST['FF'] = bil_l[5].get('AD') - bil_l[3].get('AD')
        LAST['FG'] = bil_l[5].get('AI') - bil_l[3].get('AI')
        LAST['FH'] = bil_l[5].get('AQ') - bil_l[3].get('AQ')
        LAST['FI'] = sum([l.get('balance') for l in cr_l[1].get('TN1')])
        LAST['FJ'] = sum([l.get('balance') for l in cr_l[1].get('TN2')])
        #LAST de financement
        LAST['FK'] = sum([l.get('balance') for l in bil_l[2].get('CA')]) - sum([l.get('balancep') for l in bil_l[2].get('CA')])
        LAST['FL'] = sum([l.get('balance') for l in bil_l[2].get('CL')])
        LAST['FM'] = -sum([l.get('balance') for l in bil_l[2].get('CM')])
        LAST['FN'] = -sum([l.get('balance') for l in bil_l[2].get('CD')])
        #LAST de trésorerie provenant du financement par les capitaux étrangers
        LAST['FO'] = sum([l.get('balance') for l in bil_l[2].get('DD')])
        LAST['FP'] = sum([l.get('balance') for l in bil_l[2].get('DD')])
        LAST['FQ'] = -sum([l.get('balance') for l in bil_l[2].get('DD')])
        # _logger.info('#################################################################################')
        # _logger.info('#################################################################################')
        # _logger.info(FLUX)
        X['ZA'] = bil[5].get('BT') - bil[5].get('DT')
        X['ZB'] = FLUX['FA'] + FLUX['FB'] + FLUX['FC'] + FLUX['FD'] + FLUX['FE']
        X['ZC'] = FLUX['FF'] + FLUX['FG'] + FLUX['FH'] + FLUX['FI'] + FLUX['FJ']
        X['ZD'] = FLUX['FK'] + FLUX['FL'] + FLUX['FM'] + FLUX['FN']
        X['ZE'] = FLUX['FO'] + FLUX['FP'] + FLUX['FQ']
        X['ZF'] = X['ZD'] + X['ZE']
        X['ZG'] = X['ZB'] + X['ZC'] + X['ZF']
        X['ZH'] = X['ZG'] + X['ZA']

        #X['ZD'] = 
        # X['ZE'] = sum([ l.get('balance') for p in [ACTIF['BH'],ACTIF['BI'],ACTIF['BJ']] for l in p])
        X2['ZA'] = bil_l[5].get('BT') - bil_l[5].get('DT')
        X2['ZB'] = LAST['FA'] + LAST['FB'] + LAST['FC'] + LAST['FD'] + LAST['FE']
        X2['ZC'] = LAST['FF'] + LAST['FG'] + LAST['FH'] + LAST['FI'] + LAST['FJ']
        X2['ZD'] = LAST['FK'] + LAST['FL'] + LAST['FM'] + LAST['FN']
        X2['ZE'] = LAST['FO'] + LAST['FP'] + LAST['FQ']
        X2['ZF'] = X2['ZD'] + X2['ZE']
        X2['ZG'] = X2['ZB'] + X2['ZC'] + X2['ZF']
        X2['ZH'] = X2['ZG'] + X2['ZA']
        
        lst = [FLUX,X,LAST,X2]

        return {
            'doc_ids': self.ids,
            'doc_model': self.model,
            'data': data['form'],
            'docs': docs,
            'time': time,
            'tft': lst,
            'd' : datetime.strptime(data['form']['date_debut'],
                                '%Y-%m-%d').date(),
            'f' : datetime.strptime(data['form']['date_fin'],
                                '%Y-%m-%d').date(),
            'format_amount_to_integer': format_amount_to_integer,

        }
