from odoo import fields, models


class TodoTask(models.Model):
    _name = "todo.task"
    _description = "To-Do Task"
    _order = "is_done, deadline, id desc"

    name = fields.Char(required=True, string="Task")
    description = fields.Text()
    deadline = fields.Date()
    is_done = fields.Boolean(string="Completed", default=False)
