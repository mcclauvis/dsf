# -*- coding: utf-8 -*-

from odoo import fields, api, models, _
from datetime import datetime


class AccountDsfLedger(models.TransientModel):
    _name = "account.report.dsf"
    _description = "DSF"

    
    exercice = fields.Many2one(
        comodel_name='account.fiscal.exercice',
        string='Exercice'
    )
    date_from = fields.Date(related='exercice.date_debut')
    date_to = fields.Date(related='exercice.date_fin')


    def print_dsf(self, data):
        res = {}
        res['date_debut'] = self.date_from
        res['date_fin'] = self.date_to
        res['an']= self.date_to.year
        res['y']= datetime.today().year
        data['form'] = res
        return self.env.ref('aft_dsf.action_rapport_dsf').report_action(self, data=data)
