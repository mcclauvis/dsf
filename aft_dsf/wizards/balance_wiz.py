# -*- coding: utf-8 -*-
from datetime import datetime
from odoo import fields, models
from dateutil.relativedelta import relativedelta

class DsfBalanceRapport(models.TransientModel):
    _name = 'dsf.balance.rapport'
    _description = 'Balance Générale'


    
    exercice = fields.Many2one(
        comodel_name='account.fiscal.exercice',
        string='Exercice'
    )
    date_from = fields.Date(related='exercice.date_debut')
    date_to = fields.Date(related='exercice.date_fin')

    def print_balance(self, data):
        res = {}
        res['debut'] = self.exercice.date_debut
        res['fin'] = self.exercice.date_fin
        res['an']= self.exercice.date_fin.year
        res['y']= datetime.today().year
        data['form'] = res
        return self.env.ref('aft_dsf.action_rapport_balance').report_action(self, data=data)

    def print_balance_n_1(self, data):
        res = {}
        res['debut'] = self.exercice.date_debut - relativedelta(years=1)
        res['fin'] = self.exercice.date_fin - relativedelta(years=1)
        res['an']= (self.exercice.date_fin  - relativedelta(years=1)).year
        res['y']= datetime.today().year
        data['form'] = res
        return self.env.ref('aft_dsf.action_rapport_balance').report_action(self, data=data)

    def print_balance_xls(self, data):
        res = {}
        res['debut'] = self.exercice.date_debut
        res['fin'] = self.exercice.date_fin
        res['an']= self.exercice.date_fin.year
        res['y']= datetime.today().year
        data['form'] = res
        return self.env.ref('aft_dsf.action_rapport_balance_xls').report_action(self, data=data)

    def print_balance_n_1_xls(self, data):
        res = {}
        res['debut'] = self.exercice.date_debut - relativedelta(years=1)
        res['fin'] = self.exercice.date_fin - relativedelta(years=1)
        res['an']= (self.exercice.date_fin  - relativedelta(years=1)).year
        res['y']= datetime.today().year
        data['form'] = res
        return self.env.ref('aft_dsf.action_rapport_balance_xls').report_action(self, data=data)