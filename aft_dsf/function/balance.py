# -*- coding: utf-8 -*-

import time
from odoo import api, models, _
from odoo.exceptions import UserError
from datetime import datetime
from dateutil.relativedelta import relativedelta


# from odoo.addons.cm_utils.models.tools import format_amount_to_integer

def get_accounts_balance(self, accounts, debut,fin):
    """ compute the balance, debit and credit for the provided accounts
        :Arguments:
            `accounts`: Liste des Comptes,
            `display_account`: Utilisé pour afficher soit tous les comptes soit les comptes avec solde non nul
            `name`: Account name,
            `code`: Account code,
            `creditn`: total amount of credit pdt le mouvement,
            `debitn`: total amount of debit  pdt le mouvement,
            `creditl`: total amount of credit avant ouverture,
            `debitl`: total amount of debit avant ouverture,
            `credit`: total amount of credit,
            `debit`: total amount of debit,
            `balance`: total amount of balance,
    """

    account_result = {}
    account_resultl = {}
    account_resultn = {}
    # Prepare sql query base on selected parameters from wizard
    tables, where_clause, where_params = self.env['account.move.line']._query_get(
    )
    tables = tables.replace('"', '')

    fin_ = datetime.strptime(fin,'%Y-%m-%d').date()
    if not tables:
        tables = 'account_move_line'
    wheres = [" AND date_maturity <= %s"]
    if where_clause.strip():
        wheres.append(where_clause.strip())
    filters = " AND ".join(wheres)
    # compute the balance, debit and credit for the provided accounts
    request = ("SELECT account_id AS id, SUM(debit) AS debit, SUM(credit) AS credit, (SUM(debit) - SUM(credit)) AS balance" +
                " FROM " + tables + " WHERE account_id IN %s " + filters + " GROUP BY account_id")
    params = (tuple(accounts.ids),)+ (fin_,) + tuple(where_params)
    self.env.cr.execute(request, params)
    for row in self.env.cr.dictfetchall():
        account_result[row.pop('id')] = row
###################################################################
    # deb = datetime.strptime(
    #     d['form']['date_from'], '%Y-%m-%d').date() - relativedelta(years=1)
    # fin = datetime.strptime(d['form']['date_to'],
    #                         '%Y-%m-%d').date() - relativedelta(years=1)
    lafin = datetime.strptime(debut,'%Y-%m-%d').date()
    wheresl = [" AND date_maturity < %s"]
    # wheresl = [" AND date_maturity <= (SELECT CAST(CONCAT(cast(extract(year from CURRENT_TIMESTAMP)-1 as varchar(4)),'-12-31') as DATE))"]
    if where_clause.strip():
        wheresl.append(where_clause.strip())
    filtersl = " AND ".join(wheresl)
    # compute the balance, debit and credit for the provided accounts
    requestl = ("SELECT account_id AS id, SUM(debit) AS debitl, SUM(credit) AS creditl, (SUM(debit) - SUM(credit)) AS balance" +
                " FROM " + tables + " WHERE account_id IN %s " + filtersl + " GROUP BY account_id")
    # paramsl = (tuple(accountsids.),) + tuple(where_params)
    paramsl = (tuple(accounts.ids),) + (lafin,) + tuple(where_params)
    self.env.cr.execute(requestl, paramsl)
    for row in self.env.cr.dictfetchall():
        account_resultl[row.pop('id')] = row
# "
    deb0 = datetime.strptime(debut, '%Y-%m-%d').date()
    fin0 = datetime.strptime(fin, '%Y-%m-%d').date()
    #wheresn = [" AND date_maturity BETWEEN '2021-01-01' AND '2021-12-31'"]
    wheresn = [" AND date_maturity BETWEEN %s AND %s"]
    # wheresn = [" AND date_maturity BETWEEN (SELECT CAST(CONCAT(cast(extract(year from CURRENT_TIMESTAMP) as varchar(4)),'-01-01') as DATE)) AND (SELECT CAST(CONCAT(cast(extract(year from CURRENT_TIMESTAMP) as varchar(4)),'-12-31') as DATE))"]
    if where_clause.strip():
        wheresn.append(where_clause.strip())
    filtersn = " AND ".join(wheresn)
    # compute the balance, debit and credit for the provided accounts
    requestn = ("SELECT account_id AS id, SUM(debit) AS debitn, SUM(credit) AS creditn, (SUM(debit) - SUM(credit)) AS balance" +
                " FROM " + tables + " WHERE account_id IN %s " + filtersn + " GROUP BY account_id")
    # paramsn = (tuple(accounts.ids),) + tuple(where_params)
    paramsn = (tuple(accounts.ids),) + (deb0,) + \
        (fin0,) + tuple(where_params)
    self.env.cr.execute(requestn, paramsn)
    for row in self.env.cr.dictfetchall():
        account_resultn[row.pop('id')] = row
# """"""""""
    account_res = []
    for account in accounts:
        res = dict((fn, 0.0) for fn in [
                    'cred', 'deb','credit', 'debit', 'creditl', 'debitl', 'creditn', 'debitn'])
        currency = account.currency_id and account.currency_id or account.company_id.currency_id
        res['code'] = account.code
        res['name'] = account.name
        res['internal_group'] = account.internal_group
        res['internal_type'] = account.internal_type
        if account.id in account_result:
            res['debit'] = (
                account_result[account.id].get('debit'))
            res['credit'] = (
                account_result[account.id].get('credit'))
            res['deb'] =   (abs(account_result[account.id].get('balance'))) if account_result[account.id].get('balance') > 0 else 0.0
            res['cred'] =   (abs(account_result[account.id].get('balance'))) if account_result[account.id].get('balance') < 0 else 0.0
            # res['deb'] = (abs(account_result[account.id].get('balance'))) if account_result[account.id].get('balance') > 0 else 0.0
            # res['cred'] = (abs(account_result[account.id].get('balance'))) if account_result[account.id].get('balance') < 0 else 0.0
            res['balance'] = account_result[account.id].get('balance')
        if account.id in account_resultl:
            res['debitl'] =   (
                account_resultl[account.id].get('debitl'))
            res['creditl'] =   (
                account_resultl[account.id].get('creditl'))
        if account.id in account_resultn:
            res['debitn'] =   (
                account_resultn[account.id].get('debitn'))
            res['creditn'] =   (
                account_resultn[account.id].get('creditn'))
        account_res.append(res)

    return account_res



