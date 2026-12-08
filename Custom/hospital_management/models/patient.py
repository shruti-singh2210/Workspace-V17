from odoo import fields, models
from odoo.exceptions import UserError


class Patient(models.Model):
    _name = 'hospital.patient'
    _description = 'Patient'
    _rec_name = 'name'

    name = fields.Char(string="Patient Name", required=True)
    email = fields.Char(string="Email")
    phone = fields.Char(string="Phone")
    age = fields.Integer(string="Age")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ],
    string="Gender"
    )
    address = fields.Text(string="Address")
    status = fields.Boolean(string="Active", default=True)
    visit_ids = fields.One2many(
        'hospital.visit',
        'patient_id',
        string="Check In / Check Out",
    )


class HospitalVisit(models.Model):
    _name = 'hospital.visit'
    _description = 'Patient Visit'
    _order = 'check_in_datetime desc, id desc'

    patient_id = fields.Many2one(
        'hospital.patient',
        string="Patient",
        required=True,
        ondelete='restrict',
    )
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('checked_in', 'Checked In'),
            ('checked_out', 'Checked Out'),
        ],
        string="Status",
        default='draft',
        required=True,
        readonly=True,
    )
    check_in_datetime = fields.Datetime(string="Check-in Time", readonly=True)
    check_out_datetime = fields.Datetime(string="Check-out Time", readonly=True)

    def action_check_in(self):
        for visit in self:
            if visit.state != 'draft':
                raise UserError("Only draft visits can be checked in.")
            visit.write({
                'state': 'checked_in',
                'check_in_datetime': fields.Datetime.now(),
            })

    def action_check_out(self):
        for visit in self:
            if visit.state != 'checked_in':
                raise UserError("Only checked-in visits can be checked out.")
            visit.write({
                'state': 'checked_out',
                'check_out_datetime': fields.Datetime.now(),
            })

