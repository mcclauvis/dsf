# -*- coding: utf-8 -*-

import time
from odoo import api, models, _
from odoo.exceptions import UserError
from datetime import datetime
from dateutil.relativedelta import relativedelta
import re 
from odoo.addons.cm_utils.models.tools import format_amount_to_integer

class ReportCompteResultat(models.AbstractModel):
    _name = 'report.accounting_pdf_reports.report_compte_resultat'

    def _get_accounts_cr(self, accounts, d):

        account_result = {}
        account_resultp = {}
        # Prepare sql query base on selected parameters from wizard
        tables, where_clause, where_params = self.env['account.move.line']._query_get()
        tables = tables.replace('"','')
        self.env['account.move.line']
        if not tables:
            tables = 'account_move_line'
        wheres = [" AND date_maturity >= %s AND date_maturity <= %s"]
        # wheres = [" AND date_maturity BETWEEN %s AND %s"]

        if where_clause.strip():
            wheres.append(where_clause.strip())
        filters = " AND ".join(wheres)
        # compute the balance, debit and credit for the provided accounts
        request = ("SELECT account_id AS id, SUM(debit) AS debit, SUM(credit) AS credit, (SUM(credit) - SUM(debit)) AS balance" +\
                   " FROM " + tables + " WHERE account_id IN %s " + filters + " GROUP BY account_id")
        params = (tuple(accounts.ids),) + (d['form']['date_debut'],) + (d['form']['date_fin'],)
        self.env.cr.execute(request, params)
        # self.env.cr.execute(request, )
        for row in self.env.cr.dictfetchall():
            account_result[row.pop('id')] = row
###################################################################
        deb = datetime.strptime(d['form']['date_debut'],'%Y-%m-%d').date() - relativedelta(years=1)
        fin = datetime.strptime(d['form']['date_fin'],'%Y-%m-%d').date() - relativedelta(years=1)
        # deb = datetime.strptime(d['form']['date_debut'],'%Y-%m-%d %H:%M:%S').date() - relativedelta(years=1)
        # fin = datetime.strptime(d['form']['date_fin'],'%Y-%m-%d %H:%M:%S').date() - relativedelta(years=1)
        wheresp = [" AND date_maturity >= %s AND date_maturity <= %s"]
        if where_clause.strip():
            wheresp.append(where_clause.strip())
        filtersp = " AND ".join(wheresp)
        # compute the balance, debit and credit for the provided accounts
        requestp = ("SELECT account_id AS id, SUM(debit) AS debitp, SUM(credit) AS creditp, (SUM(credit) - SUM(debit)) AS balancep" +\
                   " FROM " + tables + " WHERE account_id IN %s " + filtersp + " GROUP BY account_id")
        paramsp = (tuple(accounts.ids),) + (deb,) + (fin,)
        self.env.cr.execute(requestp, paramsp)
        for row in self.env.cr.dictfetchall():
            account_resultp[row.pop('id')] = row
##########################################################################"
        account_res = []
        X2 = dict((fn, 0.0) for fn in ['XA', 'XB', 'XC', 'XD', 'XE', 'XF', 'XG', 'XH', 'XI'])
        X = dict((fn, 0.0) for fn in ['XA', 'XB', 'XC', 'XD', 'XE', 'XF', 'XG', 'XH', 'XI'])
        R = dict((fn, []) for fn in ['RA', 'RB', 'RC', 'RD', 'RE', 'RF', 'RG', 'RH', 'RI', 'RJ', 'RK', 'RL', 'RM', 'RN', 'RO', 'RP', 'RQ', 'RS'])
        T = dict((fn, []) for fn in ['TA', 'TB', 'TC', 'TD', 'TE', 'TF', 'TG', 'TH', 'TI', 'TJ', 'TK', 'TL', 'TM', 'TN', 'TN1', 'TN2', 'TO'])
        for account in accounts:
            if re.match('701', account.code) is not None:
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = "VENTE DE MARCHANDISES ("+account.name+")"
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TA'].append(res)
            elif re.match('601', account.code) is not None:
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = "ACHATS DE MARCHANDISES ("+ account.name+")"
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RA'].append(res)
            elif re.match('6031', account.code) is not None:
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RB'].append(res)
            elif (re.match('702', account.code) is not None)  or (re.match('703', account.code) is not None) or (re.match('704', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = "VENTES DE PRODUITS FABRIQUÉS ("+account.name+")"
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TB'].append(res)
            elif (re.match('705', account.code) is not None)  or (re.match('706', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = "TRAVAUX, SERVICES VENDUS ("+account.name+")"
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TC'].append(res)
            elif (re.match('707', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TD'].append(res)
            elif (re.match('73', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TE'].append(res)
            elif (re.match('72', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TF'].append(res)
            elif (re.match('71', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TG'].append(res)
            elif (re.match('75', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TH'].append(res)
            elif (re.match('781', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TI'].append(res)
            elif (re.match('602', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RC'].append(res)
            elif (re.match('6032', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RD'].append(res)
            elif (re.match('604', account.code) is not None)  or (re.match('605', account.code) is not None) or (re.match('608', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RE'].append(res)
            elif (re.match('6033', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RF'].append(res)
            elif (re.match('61', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RG'].append(res)
            elif (re.match('62', account.code) is not None)  or (re.match('63', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RH'].append(res)
            elif (re.match('64', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RI'].append(res)
            elif (re.match('65', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RJ'].append(res)
            elif (re.match('66', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RK'].append(res)
            elif (re.match('791', account.code) is not None)  or (re.match('798', account.code) is not None) or (re.match('799', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TJ'].append(res)
            elif (re.match('681', account.code) is not None) or (re.match('691', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RL'].append(res)
            elif (re.match('77', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TK'].append(res)
            elif (re.match('797', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TL'].append(res) 
            elif (re.match('787', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TM'].append(res)
            elif (re.match('67', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RM'].append(res)
            elif (re.match('697', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RN'].append(res)
            elif (re.match('82', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TN'].append(res)
            elif (re.match('821', account.code) is not None) or (re.match('822', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TN1'].append(res)
            elif (re.match('826', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TN2'].append(res)
            elif (re.match('84', account.code) is not None)  or (re.match('86', account.code) is not None) or (re.match('88', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                T['TO'].append(res)
            elif (re.match('81', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RO'].append(res)
            elif (re.match('83', account.code) is not None) or (re.match('85', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RP'].append(res)
            elif (re.match('87', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RQ'].append(res)
            elif (re.match('89', account.code) is not None):
                res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
                res['code'] = account.code
                res['name'] = account.name
                if account.id in account_result:
                    res['balance'] = round(account_result[account.id].get('balance'),0)
                if account.id in account_resultp:
                    res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
                R['RS'].append(res)

        # R['RB'] = -R['RB']
        # R['RA'] = -R['RA']
        # R['RC'] = -R['RC']
        # R['RD'] = -R['RD']
        # R['RE'] = -R['RE']
        # R['RF'] = -R['RF']
        # R['RG'] = -R['RG']
        # R['RH'] = -R['RH']
        # R['RI'] = -R['RI']
        # R['RJ'] = -R['RJ']
        # R['RK'] = -R['RK']
        # R['RL'] = -R['RL']
        # R['RM'] = -R['RM']
        # R['RN'] = -R['RN']
        # R['RO'] = -R['RO']
        # R['RP'] = -R['RP']
        # R['RQ'] = -R['RQ']
        # R['RS'] = -R['RS']
        X['XA'] = sum([l.get('balance') for l in T['TA']]) + sum([l.get('balance') for l in R['RA']]) + sum([l.get('balance') for l in R['RB']])
        X['XB'] = sum([l.get('balance') for l in T['TA']]) + sum([l.get('balance') for l in T['TB']]) + sum([l.get('balance') for l in T['TC']]) + sum([l.get('balance') for l in T['TD']])
        X['XC'] =  X['XB'] + sum([l.get('balance') for l in R['RA']]) + sum([l.get('balance') for l in R['RB']]) + sum([l.get('balance') for l in T['TE']]) + sum([l.get('balance') for l in T['TF']]) + sum([l.get('balance') for l in T['TG']]) + sum([l.get('balance') for l in T['TH']]) + sum([l.get('balance') for l in T['TI']])+ sum([l.get('balance') for l in R['RC']])+ sum([l.get('balance') for l in R['RD']]) + sum([l.get('balance') for l in R['RE']])+ sum([l.get('balance') for l in R['RF']]) + sum([l.get('balance') for l in R['RG']]) + sum([l.get('balance') for l in R['RH']]) + sum([l.get('balance') for l in R['RI']]) + sum([l.get('balance') for l in R['RJ']])
        X['XD'] = X['XC'] + sum([l.get('balance') for l in R['RK']])
        X['XE'] = X['XD']+ sum([l.get('balance') for l in T['TJ']]) + sum([l.get('balance') for l in R['RL']])
        X['XF'] = sum([l.get('balance') for l in T['TK']]) + sum([l.get('balance') for l in T['TL']]) + sum([l.get('balance') for l in T['TM']])
        X['XG'] = X['XE'] + X['XF']
        X['XH'] = sum([l.get('balance') for l in T['TN']]) + sum([l.get('balance') for l in T['TO']]) + sum([l.get('balance') for l in R['RO']]) + sum([l.get('balance') for l in R['RP']])
        X['XI'] = X['XG'] + X['XH'] + sum([l.get('balance') for l in R['RQ']]) + sum([l.get('balance') for l in R['RS']])

        X2['XA'] = sum([l.get('balancep') for l in T['TA']]) + sum([l.get('balancep') for l in R['RA']]) + sum([l.get('balancep') for l in R['RB']])
        X2['XB'] = sum([l.get('balancep') for l in T['TA']]) + sum([l.get('balancep') for l in T['TB']]) + sum([l.get('balancep') for l in T['TC']]) + sum([l.get('balancep') for l in T['TD']])
        X2['XC'] = X2['XB'] + sum([l.get('balancep') for l in R['RA']]) + sum([l.get('balancep') for l in R['RB']])+ sum([l.get('balancep') for l in T['TE']]) + sum([l.get('balancep') for l in T['TF']]) + sum([l.get('balancep') for l in T['TG']]) + sum([l.get('balancep') for l in T['TH']]) + sum([l.get('balancep') for l in T['TI']])+ sum([l.get('balancep') for l in R['RC']])+ sum([l.get('balancep') for l in R['RD']]) + sum([l.get('balancep') for l in R['RE']])+ sum([l.get('balancep') for l in R['RF']]) + sum([l.get('balancep') for l in R['RG']]) + sum([l.get('balancep') for l in R['RH']]) + sum([l.get('balancep') for l in R['RI']]) + sum([l.get('balancep') for l in R['RJ']])
        X2['XD'] = X2['XC'] + sum([l.get('balancep') for l in R['RK']])
        X2['XE'] = X2['XD']+ sum([l.get('balancep') for l in T['TJ']]) + sum([l.get('balancep') for l in R['RL']])
        X2['XF'] = sum([l.get('balancep') for l in T['TK']]) + sum([l.get('balancep') for l in T['TL']]) + sum([l.get('balancep') for l in T['TM']])
        X2['XG'] = X2['XE'] + X2['XF']
        X2['XH'] = sum([l.get('balancep') for l in T['TN']]) + sum([l.get('balancep') for l in T['TO']]) + sum([l.get('balancep') for l in R['RO']]) + sum([l.get('balancep') for l in R['RP']])
        X2['XI'] = X2['XG'] + X2['XH'] + sum([l.get('balancep') for l in R['RQ']]) + sum([l.get('balancep') for l in R['RS']])
        account_res = [R,T,X,X2]
        return account_res
        
    @api.model
    def _get_report_values(self, docids, data=None):
        if not data.get('form') or not self.env.context.get('active_model'):
            raise UserError(_("Form content is missing, this report cannot be printed."))
        self.model = self.env.context.get('active_model')
        docs = self.env[self.model].browse(self.env.context.get('active_ids', []))
        accounts = docs if self.model == 'account.account' else self.env['account.account'].search([])
        account_res = self._get_accounts_cr(accounts, data)

        return {
            'doc_ids': self.ids,
            'doc_model': self.model,
            'data': data['form'],
            'docs': docs,
            'time': time,
            'Accounts': account_res,
            'd' : datetime.strptime(data['form']['date_debut'],
                                '%Y-%m-%d').date(),
            'f' : datetime.strptime(data['form']['date_fin'],
                                '%Y-%m-%d').date(),
            'format_amount_to_integer': format_amount_to_integer,

        }
