# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Odoo DSF',
    'version': '12.0.1.0.0',
    'category': 'Invoicing Management',
    'summary': 'DSF OHADA',
    'sequence': '11',
    'author': 'MINOUMISSEK CEDRIGUE CLAUVIS',
    'company': 'AFREETECH CAMEROUN',
    'maintainer': 'MINOUMISSEK CEDRIGUE CLAUVIS',
    'support': 'mc0clauvis@gmail.com',
    'website': '',
    'depends': ['account','cm_utils','report_xlsx','aft_comptabilite'],
    'live_test_url': 'https://www.youtube.com/watch?v=Qu6R3yNKR60',
    'demo': [],
    'data': [
        'security/ir.model.access.csv',
        # 'security/security.xml',
        'reports/report.xml',
        'reports/rapport_balance.xml',
        # 'reports/report_general_ledger.xml',
        # 'reports/report_trial_balance.xml',
        # 'reports/report_financial.xml',
        # 'reports/report_tax.xml',
        # 'reports/report_aged_partner.xml',
        # 'reports/report_journal_audit.xml',
        # 'reports/report_compte_resultat.xml',
        # 'reports/report_bilan.xml',
        # 'reports/report_tresor.xml',
        # 'reports/report_livre_analytique.xml',
        # 'reports/report_plan_compte.xml',


        # 'views/account_pdf_reports.xml',
        # 'views/account_reports_settings.xml',
        # 'wizards/partner_ledger.xml',
        # 'wizards/general_ledger.xml',
        # 'wizards/trial_balance.xml',
        # 'wizards/balance_sheet.xml',
        # 'wizards/profit_and_loss.xml',
        # 'wizards/tax_report.xml',
        # 'wizards/aged_partner.xml',
        # 'wizards/journal_audit.xml',
        # 'wizards/compte_resultat_view.xml',
        # 'wizards/bilan_view.xml',
        # 'wizards/tresorerie_view.xml',
        # 'wizards/livre_analytique_wiz.xml',
        # 'wizards/plan_compte_wiz.xml',
        #Wizards
        'wizards/dsf_view.xml',
        'wizards/balance_wiz.xml',

        # Menu
        'views/menu.xml',


    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'images': ['static/description/banner.gif'],
    'qweb': [],
}
