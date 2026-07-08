# -*- coding: utf-8 -*-

import time
from odoo import api, models, _
from odoo.exceptions import UserError
from datetime import datetime
from dateutil.relativedelta import relativedelta
import re
import logging

_logger = logging.getLogger("Logger ==========")


def rematch(l, a):
    b = 1
    for m in l:
        if re.match(m, a) is None:
            b = None
    return b

def rmatch(l, a):
    b = None
    for m in l:
        if re.match(m, a) is not None:
            b = 1
    return b



def get_accounts_bilan(self, accounts, d):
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
    request = ("SELECT account_id AS id, SUM(debit) AS debit, SUM(credit) AS credit, (SUM(debit) - SUM(credit)) AS balance" +\
                " FROM " + tables + " WHERE account_id IN %s " + filters + " GROUP BY account_id")
    params = (tuple(accounts.ids),) + (d['form']['date_debut'],) + (d['form']['date_fin'],)
    self.env.cr.execute(request, params)
    # self.env.cr.execute(request, )
    for row in self.env.cr.dictfetchall():
        account_result[row.pop('id')] = row
###################################################################
    deb = datetime.strptime(d['form']['date_debut'],'%Y-%m-%d').date() - relativedelta(years=1)
    fin = datetime.strptime(d['form']['date_fin'],'%Y-%m-%d').date() - relativedelta(years=1)
    wheresp = [" AND date_maturity >= %s AND date_maturity <= %s"]
    if where_clause.strip():
        wheresp.append(where_clause.strip())
    filtersp = " AND ".join(wheresp)
    # compute the balance, debit and credit for the provided accounts
    requestp = ("SELECT account_id AS id, SUM(debit) AS debitp, SUM(credit) AS creditp, (SUM(debit) - SUM(credit)) AS balancep" +\
                " FROM " + tables + " WHERE account_id IN %s " + filtersp + " GROUP BY account_id")
    paramsp = (tuple(accounts.ids),) + (deb,) + (fin,)
    self.env.cr.execute(requestp, paramsp)
    for row in self.env.cr.dictfetchall():
        account_resultp[row.pop('id')] = row
##########################################################################"
    account_res = []
    X2 = dict((fn, 0.0) for fn in ['AD', 'AI', 'AQ', 'AZ', 'BG', 'BK', 'BT', 'BZ', 'CP', 'DD', 'DF', 'DP', 'DT', 'DZ'])
    X = dict((fn, 0.0) for fn in ['AD', 'AI', 'AQ', 'AZ', 'BG', 'BK', 'BT', 'BZ', 'CP', 'DD', 'DF', 'DP', 'DT', 'DZ'])
    Y = dict((fn, 0.0) for fn in ['AD', 'AI', 'AQ', 'AZ', 'BG', 'BK', 'BT', 'BZ'])

    ACTIF = dict((fn, []) for fn in ['AE', 'AF', 'AG', 'AH', 'AJ', 'AK', 'AL', 'AM', 'AN', 'AP', 'AR', 'AS', 'BA', 'BB', 'BH', 'BI', 'BJ', 'BQ', 'BR', 'BS', 'BU'])
    AMORT = dict((fn, []) for fn in ['AE', 'AF', 'AG', 'AH', 'AJ', 'AK', 'AL', 'AM', 'AN', 'AP', 'AR', 'AS', 'BA', 'BB', 'BH', 'BI', 'BJ', 'BQ', 'BR', 'BS', 'BU'])
    PASSIF = dict((fn, []) for fn in ['CA', 'CB', 'CD', 'CE', 'CF', 'CG', 'CH', 'CJ', 'CL', 'CM', 'DA', 'DB', 'DC', 'DD', 'DH', 'DI', 'DJ', 'DK', 'DM', 'DN', 'DQ', 'DR', 'DV'])
    for account in accounts:
        if (re.match('211', account.code) is not None) or (re.match('2191', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AE'].append(res)
        elif (re.match('212', account.code) is not None) or (re.match('213', account.code) is not None) or (re.match('214', account.code) is not None) or (re.match('2193', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AF'].append(res)
        elif (re.match('215', account.code) is not None) or (re.match('216', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AG'].append(res)
        elif (re.match('2198', account.code) is not None) or (re.match('217', account.code) is not None)or (re.match('218', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AH'].append(res)
        elif (re.match('22', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AJ'].append(res)
        elif (re.match('231', account.code) is not None) or (re.match('232', account.code) is not None) or (re.match('233', account.code) is not None) or (re.match('237', account.code) is not None) or (re.match('239', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AK'].append(res)
        elif (re.match('234', account.code) is not None) or (re.match('235', account.code) is not None) or (re.match('238', account.code) is not None)  or (re.match('239', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AL'].append(res)
        elif (re.match('241', account.code) is not None) or (re.match('242', account.code) is not None)or (re.match('243', account.code) is not None)or (re.match('244', account.code) is not None) or (re.match('246', account.code) is not None) or (re.match('247', account.code) is not None) or (re.match('248', account.code) is not None) or ((re.match('249', account.code)is not None) and (re.match('2495', account.code) is None)):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AM'].append(res)
        elif (re.match('245', account.code) is not None) or (re.match('2495', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AN'].append(res)
        elif (re.match('25', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AP'].append(res)
        elif (re.match('26', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AR'].append(res)
        elif (re.match('27', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['AS'].append(res)
        elif (re.match('485', account.code) is not None) or (re.match('486', account.code) is not None) or (re.match('488', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BA'].append(res)
        elif ((re.match('3', account.code)is not None) and (re.match('39', account.code) is None)):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BB'].append(res)
        elif (re.match('409', account.code)is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BH'].append(res)
        elif ((re.match('41', account.code)is not None) and (re.match('419', account.code) is None)):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BI'].append(res)
        elif (re.match('421', account.code) is not None) or (re.match('4287', account.code) is not None)or (re.match('4387', account.code) is not None)or (re.match('4449', account.code) is not None) or (re.match('447', account.code) is not None) or (re.match('4487', account.code) is not None) or (re.match('445', account.code) is not None) or (re.match('449', account.code)is not None) or (re.match('45', account.code)is not None) or (re.match('46', account.code)is not None) or (re.match('4711', account.code)is not None) or (re.match('475', account.code)is not None) or (re.match('476', account.code)is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BJ'].append(res)
        elif ((re.match('50', account.code)is not None) and (re.match('419', account.code) is None)):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BQ'].append(res)
        elif ((re.match('51', account.code)is not None) and (re.match('419', account.code) is None)):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BR'].append(res)
        elif (re.match('52', account.code) is not None) or (re.match('53', account.code) is not None)or (re.match('54', account.code) is not None)or (re.match('57', account.code) is not None) or (re.match('581', account.code) is not None) or (re.match('582', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BS'].append(res)
        elif ((re.match('478', account.code)is not None) and (re.match('419', account.code) is None)):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            ACTIF['BU'].append(res)
        ######################################  AMORTISSEMENTSSS   ##################################################################################
        if (re.match('2811', account.code) is not None) or (re.match('2919', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AE'].append(res)
        elif rematch(['2812', '2813', '2814','2912', '2913', '2914', '2919'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AF'].append(res)
        elif rematch(['2815', '2816', '2915', '2916'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AG'].append(res)
        elif rematch(['2817', '2818', '2917','2918', '2919'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            AMORT['AH'].append(res)
        elif rematch(['282', '292'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AJ'].append(res)
        elif rematch(['2831', '2832', '2833','2837', '2931', '2932','2933', '2937', '2939'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AK'].append(res)
        elif ((rematch(['283'], account.code) is not None) and (re.match('2831', account.code) is None)) or ((rematch(['283'], account.code) is not None) and (re.match('2832', account.code) is None)) or ((rematch(['283'], account.code) is not None) and (re.match('2833', account.code) is None)) or ((rematch(['283'], account.code) is not None) and (re.match('2837', account.code) is None)) or (rematch(['2939'], account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AL'].append(res)
        elif ((rematch(['284'], account.code) is not None) and (re.match('2845', account.code) is None)) or ((rematch(['294'], account.code) is not None) and (re.match('2945', account.code) is None))  or (rematch(['2949'], account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AM'].append(res)
        elif rematch(['2845', '2945', '2949'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AN'].append(res)
        elif rematch(['295'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AP'].append(res)
        elif rematch(['296'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AR'].append(res)
        elif rematch(['297'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['AS'].append(res)
        elif rematch(['498'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BA'].append(res)
        elif rematch(['391', '3981','392', '393', '398','394', '395','396', '397', '398'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BB'].append(res)
        elif rematch(['490'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BH'].append(res)
        elif rematch(['491'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BI'].append(res)
        elif rematch(['492', '493', '495', '496','497'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BJ'].append(res)
        elif rematch(['590'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BQ'].append(res)
        elif rematch(['591'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BR'].append(res)
        elif rematch(['592', '593', '594'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            AMORT['BS'].append(res)

        ##################################   PASSIFS ######################################################################################

        elif rematch(['101', '102', '103','104'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CA'].append(res)
        elif rematch(['109'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CB'].append(res)
        elif rematch(['105'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CD'].append(res)
        elif rematch(['106'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CE'].append(res)
        elif rematch(['111', '112', '113'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CF'].append(res)
        elif rematch(['118'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CG'].append(res)
        elif rematch(['121','129'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CH'].append(res)
        # elif (re.match('13', account.code) is not None) and (re.match('131', account.code) is None) and (re.match('139', account.code) is None): 
        #     res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
        #     res['code'] = account.code
        #     res['name'] = account.name
        #     if account.id in account_result:
        #         res['balance'] = round(account_result[account.id].get('balance'),0)
        #     if account.id in account_resultp:
        #         res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
        #     PASSIF['CJ'].append(res)
        elif rematch(['131', '139'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CJ'].append(res)
        elif rematch(['14'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CL'].append(res)
        elif rematch(['15'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['CM'].append(res)
        elif rematch(['161', '162', '1661', '1662'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DA'].append(res)
        elif rematch(['17'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DB'].append(res)
        elif (rematch(['163', '164', '165','167', '168', '181', '182', '183', '184'], account.code) is not None) or ((rematch(['166'], account.code) is not None) and (re.match('1661', account.code) is None)) or ((rematch(['166'], account.code) is not None) and (re.match('1662', account.code) is None)):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DC'].append(res)
        elif rematch(['19'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DD'].append(res)
        elif rematch(['481', '482', '483', '484', '4998'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DH'].append(res)
        elif rematch(['419'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DI'].append(res)
        elif rematch(['401', '402', '408'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DJ'].append(res)
        elif rematch(['441', '442', '443', '4441', '446', '447', '4486', '4499'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DK'].append(res)
        # elif ((rematch(['42'], account.code) is not None) and (re.match('421', account.code) is None)) or ((rematch(['42'], account.code) is not None) and (re.match('4287', account.code) is None)) or ((rematch(['43'], account.code) is not None) and (re.match('4387', account.code) is None)):
        #     res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
        #     res['code'] = account.code
        #     res['name'] = account.name
        #     if account.id in account_result:
        #         res['balance'] = round(account_result[account.id].get('balance'),0)
        #     if account.id in account_resultp:
        #         res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
        #     PASSIF['DL'].append(res)
        elif rematch(['185', '4712', '472', '477'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DM'].append(res)
        elif ((rematch(['499'], account.code) is not None) and (re.match('4998', account.code) is None)) or (re.match('599', account.code) is not None):
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DN'].append(res)
        elif rematch(['564', '565'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DQ'].append(res)
        elif rematch(['561', '566'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DR'].append(res)
        # elif rematch(['52'], account.code) is not None:
        #     res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
        #     res['code'] = account.code
        #     res['name'] = account.name
        #     if account.id in account_result:
        #         res['balance'] = round(account_result[account.id].get('balance'),0)
        #     if account.id in account_resultp:
        #         res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
        #     PASSIF['DS'].append(res)
        elif rematch(['479'], account.code) is not None:
            res = dict((fn, 0.0) for fn in ['balance', 'balancep'])
            res['code'] = account.code
            res['name'] = account.name
            if account.id in account_result:
                res['balance'] = round(account_result[account.id].get('balance'),0)
            if account.id in account_resultp:
                res['balancep'] = round(account_resultp[account.id].get('balancep'),0)
            PASSIF['DV'].append(res)
        #################################################################################""
    X['AD'] = sum([ l.get('balance') for p in [ACTIF['AE'],ACTIF['AF'],ACTIF['AG'],ACTIF['AH']] for l in p])
    X['AI'] = sum([ l.get('balance') for p in [ACTIF['AJ'],ACTIF['AK'],ACTIF['AL'],ACTIF['AM'],ACTIF['AN'],ACTIF['AP']] for l in p])
    X['AQ'] = sum([ l.get('balance') for p in [ACTIF['AR'],ACTIF['AS']] for l in p])
    X['AZ'] = X['AD'] + X['AI'] + X['AQ']
    X['BG'] = sum([ l.get('balance') for p in [ACTIF['BH'],ACTIF['BI'],ACTIF['BJ']] for l in p])
    X['BK'] = sum([ l.get('balance') for p in [ACTIF['BA'],ACTIF['BB']] for l in p]) + X['BG']
    X['BT'] = sum([ l.get('balance') for p in [ACTIF['BQ'],ACTIF['BR'],ACTIF['BS']] for l in p])
    X['BZ'] = X['AZ'] + X['BK'] + X['BT'] + sum([ l.get('balance') for p in [ACTIF['BU']] for l in p])
    
    X['CP'] = sum([ l.get('balance') for p in [PASSIF['CA'],PASSIF['CB'],PASSIF['CD'],PASSIF['CE'],PASSIF['CF'],PASSIF['CG'],PASSIF['CH'],PASSIF['CJ'],PASSIF['CL'],PASSIF['CM']] for l in p])
    X['DD'] = sum([ l.get('balance') for p in [PASSIF['DA'],PASSIF['DB'],PASSIF['DC']] for l in p])
    X['DF'] = X['CP'] + X['DD']
    X['DP'] = sum([ l.get('balance') for p in [PASSIF['DH'],PASSIF['DI'],PASSIF['DJ'],PASSIF['DK'],PASSIF['DM'],PASSIF['DN']] for l in p])
    X['DT'] = sum([ l.get('balance') for p in [PASSIF['DQ'],PASSIF['DR']] for l in p])
    X['DZ'] = X['DF'] + X['DP'] + X['DT'] + sum([ l.get('balance') for p in [PASSIF['DV']] for l in p])

    Y['AD'] = sum([ l.get('balance') for p in [AMORT['AE'],AMORT['AF'],AMORT['AG'],AMORT['AH']] for l in p])
    Y['AI'] = sum([ l.get('balance') for p in [AMORT['AJ'],AMORT['AK'],AMORT['AL'],AMORT['AM'],AMORT['AN'],AMORT['AP']] for l in p])
    Y['AQ'] = sum([ l.get('balance') for p in [AMORT['AR'],AMORT['AS']] for l in p])
    Y['AZ'] = Y['AD'] + Y['AI'] + Y['AQ']
    Y['BG'] = sum([ l.get('balance') for p in [AMORT['BH'],AMORT['BI'],AMORT['BJ']] for l in p])
    Y['BK'] = sum([ l.get('balance') for p in [AMORT['BA'],AMORT['BB']] for l in p]) + Y['BG']
    Y['BT'] = sum([ l.get('balance') for p in [AMORT['BQ'],AMORT['BR'],AMORT['BS']] for l in p])
    Y['BZ'] = Y['AZ'] + Y['BK'] + Y['BT'] + sum([ l.get('balance') for p in [AMORT['BU']] for l in p])
    X2['AD'] = sum([ l.get('balancep') for p in [ACTIF['AE'],ACTIF['AF'],ACTIF['AG'],ACTIF['AH']] for l in p])
    X2['AI'] = sum([ l.get('balancep') for p in [ACTIF['AJ'],ACTIF['AK'],ACTIF['AL'],ACTIF['AM'],ACTIF['AN'],ACTIF['AP']] for l in p])
    X2['AQ'] = sum([ l.get('balancep') for p in [ACTIF['AR'],ACTIF['AS']] for l in p])
    X2['AZ'] = X2['AD'] + X2['AI'] + X2['AQ']
    X2['BG'] = sum([ l.get('balancep') for p in [ACTIF['BH'],ACTIF['BI'],ACTIF['BJ']] for l in p])
    X2['BK'] = sum([ l.get('balancep') for p in [ACTIF['BA'],ACTIF['BB']] for l in p]) + X2['BG']
    X2['BT'] = sum([ l.get('balancep') for p in [ACTIF['BQ'],ACTIF['BR'],ACTIF['BS']] for l in p])
    X2['BZ'] = X2['AZ'] + X2['BK'] + X2['BT'] + sum([ l.get('balancep') for p in [ACTIF['BU']] for l in p])
    
    X2['CP'] = sum([ l.get('balancep') for p in [PASSIF['CA'],PASSIF['CB'],PASSIF['CD'],PASSIF['CE'],PASSIF['CF'],PASSIF['CG'],PASSIF['CH'],PASSIF['CJ'],PASSIF['CL'],PASSIF['CM']] for l in p])
    X2['DD'] = sum([ l.get('balancep') for p in [PASSIF['DA'],PASSIF['DB'],PASSIF['DC']] for l in p])
    X2['DF'] = X2['CP'] + X2['DD']
    X2['DP'] = sum([ l.get('balancep') for p in [PASSIF['DH'],PASSIF['DI'],PASSIF['DJ'],PASSIF['DK'],PASSIF['DM'],PASSIF['DN']] for l in p])
    X2['DT'] = sum([ l.get('balancep') for p in [PASSIF['DQ'],PASSIF['DR']] for l in p])
    X2['DZ'] = X2['DF'] + X2['DP'] + X2['DT'] + sum([ l.get('balancep') for p in [PASSIF['DV']] for l in p])
    account_res = [ACTIF,AMORT,PASSIF,X,Y,X2]
    return account_res