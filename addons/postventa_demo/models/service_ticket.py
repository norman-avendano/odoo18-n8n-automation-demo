from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError


class PostventaTicketDemo(models.Model):
    """Modelo demostrativo de gestión de tickets de postventa en Odoo 18."""

    _name = "postventa.ticket.demo"
    _description = "Ticket de Postventa (Demo)"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "priority desc, create_date desc"

    name = fields.Char(string="Referencia", required=True, tracking=True)
    partner_id = fields.Many2one("res.partner", string="Cliente", required=True, tracking=True)
    priority = fields.Selection(
        [("0", "Normal"), ("1", "Alta"), ("2", "Crítica")],
        string="Prioridad",
        default="0",
        tracking=True,
    )
    state = fields.Selection(
        [
            ("draft", "Nuevo"),
            ("in_progress", "En diagnóstico"),
            ("done", "Resuelto"),
            ("cancel", "Cancelado"),
        ],
        string="Estado",
        default="draft",
        tracking=True,
    )
    sla_deadline = fields.Datetime(
        string="Vencimiento SLA",
        compute="_compute_sla_deadline",
        store=True,
    )
    notes = fields.Text(string="Diagnóstico técnico")

    @api.depends("priority", "create_date")
    def _compute_sla_deadline(self):
        hours_by_priority = {"0": 48, "1": 24, "2": 4}
        for rec in self:
            base = rec.create_date or fields.Datetime.now()
            rec.sla_deadline = base + timedelta(hours=hours_by_priority.get(rec.priority, 48))

    def action_start_diagnosis(self):
        for rec in self:
            if rec.state != "draft":
                raise UserError("Solo los tickets en estado Nuevo pueden pasar a diagnóstico.")
            rec.state = "in_progress"

    def action_mark_done(self):
        for rec in self:
            if rec.state != "in_progress":
                raise UserError("El ticket debe estar en diagnóstico antes de cerrarse.")
            rec.state = "done"
