from odoo import api, fields, models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def _notify_get_recipients(self, message, msg_vals=None, **kwargs):
        recipients = super()._notify_get_recipients(
            message,
            msg_vals=msg_vals,
            **kwargs
        )
    
        for recipient in recipients:
            partner = recipient.get('partner')
            if partner and partner.purchase_email:
                recipient['email'] = partner.purchase_email
    
        return recipients

    def _notify_by_email_get_final_mail_values(self, recipient_ids, mail_values, additional_values=None):
        res = super()._notify_by_email_get_final_mail_values(
            recipient_ids, mail_values, additional_values
        )
    
        partners = self.env['res.partner'].browse(recipient_ids)
    
        emails = []
        for p in partners:
            email = p.purchase_email or p.email
            if email:
                emails.append(email)
    
        if emails:
            res['email_to'] = ','.join(emails)
            res.pop('recipient_ids', None)
    
        return res