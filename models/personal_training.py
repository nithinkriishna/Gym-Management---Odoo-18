from odoo import models, fields, api


class GymPersonal_training(models.Model):
    _name = 'gym.personal_training'
    _description = 'Gym Personal Training'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'reference'

    reference = fields.Char(
        string='Reference',
        default='New'
    )

    member_id = fields.Many2one(
        'gym.member',
        string='Gym Member'
    )

    date_joining = fields.Date(
        string='Starting Date'
    )

    notes = fields.Text(
        string='Notes'
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('pending', 'Pending'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], default='draft', tracking=True)
    personal_training_line_ids=fields.One2many(
        'gym.personal_training_line',
        'personal_training_id',
        string="Lines"

    )

    height = fields.Float(
        string='Height (cm)'
    )

    weight = fields.Float(
        string='Weight (kg)'
    )

    @api.model_create_multi
    def create(self, vals_list):
        print("Gym Personal Training", vals_list)

        for vals in vals_list:
            if vals.get('reference', 'New') == 'New':
                vals['reference'] = self.env[
                    'ir.sequence'
                ].next_by_code(
                    'gym.personal_training'
                ) or 'New'

        return super().create(vals_list)

    def action_confirm(self):
        for rec in self:
            rec.state = 'confirmed'

    def action_pending(self):
        for rec in self:
            rec.state = 'pending'

    def action_done(self):
        for rec in self:
            rec.state = 'done'

    def action_cancel(self):
        for rec in self:
            rec.state = 'cancel'

class GymPersonal_training_line(models.Model):
        _name = 'gym.personal_training_line'
        _description = ('Gym Personal Training Line')
        personal_training_id=fields.Many2one(
            'gym.personal_training',
            string='Personal Training'
        )
        product_id=fields.Many2one(
            'product.product',
            string='Product'
        )
        qty=fields.Float(string='Quantity')