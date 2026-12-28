from odoo import http


class StudentController(http.Controller):

    @http.route(
        '/student/hello',
        type='http',
        auth='public'
    )
    def Student_hello(self, **kwargs):
        return "helllllooo"


class ExtendStudentController(StudentController):

    @http.route()
    def Student_hello(self, **kwargs):
        result = super().Student_hello(**kwargs)
        result_text = result.get_data(as_text=True)

        return result_text + " shruti"
