# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError
import re


class aft_account_journal(models.Model):
    _inherit = "account.journal"



class aft_account_account(models.Model):
    """ Edit le nombre de chiffre sur les de comptes
    """
    _inherit = "account.account"

    client_ids = fields.Many2many('res.partner','property_account_receivable_id',
        string="Tiers Clients",compute='_computepartn',store=True,
        help="Les Clients qui utilisent ce compte")

    fournisseur_ids = fields.Many2many('res.partner','property_account_payable_id',
        string="Tiers Fournisseurs",compute='_computepartn',store=True,
        help="Les Fournisseurs qui utilisent ce compte")
        
    salarie_ids = fields.Many2many('res.partner','property_account_salarie_id',
        string="Tiers Salariés",compute='_computepartn',store=True,
        help="Les Salariés qui utilisent ce compte")

    def _computepartn(self):
        for rec in self:
            rec.client_ids = self.env['res.partner'].search([('property_account_receivable_id','=',rec.id),('customer','=','True')]) 
            rec.fournisseur_ids = self.env['res.partner'].search([('property_account_payable_id','=',rec.id),('supplier','=','True')]) 
            rec.salarie_ids = self.env['res.partner'].search([('property_account_salarie_id','=',rec.id),('employee','=','True')]) 
    
    
    @api.model
    def create(self, values):
        """ Edite le nombre de chiffre sur le compte à la création
                """
        if values.get('code'):
            code =  values.get('code')
            param = self.env['ir.config_parameter'].sudo()
            number = int(param.get_param(
                'aft_comptabilite.number_lenght'))
            pad = number - len(code) 
            if(pad > 0):
                code += '0'*pad
            elif (pad < 0):
                raise UserError(_("""
                Impossible de valider ce compte, Le noimbre de chiffre pour ce numéro de compte est incorrect.
                Nombre de chiffre maximum configuré est : {} chiffres""".format(number)))
            values['code'] = code
        return super(aft_account_account, self).create(values)
    
    @api.multi
    def write(self, values):
        """ Edite le nombre de chiffre sur le compte à la modification
        """
        if values.get('code'):
            code = values.get('code')
            param = self.env['ir.config_parameter'].sudo()
            number = int(param.get_param(
                'aft_comptabilite.number_lenght'))
            pad = number - len(code) 
            if(pad > 0):
                code += '0'*pad
                values['code'] = code
            elif (pad < 0):
                raise UserError(_("""
                Impossible de valider ce compte, Le nombre de chiffre pour ce numéro de compte est incorrect.
                Nombre de chiffre maximum configuré est : {} chiffres""".format(number)))
        super(aft_account_account, self).write(values)
