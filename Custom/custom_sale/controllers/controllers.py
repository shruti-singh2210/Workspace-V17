from odoo import http
from odoo.http import request


class PickupOrderController(http.Controller):

    @http.route(
        "/api/pickup_orders",
        type="http",
        auth="user",
        methods=["GET"],
        csrf=False,
    )
    def get_pickup_orders(self, manager_id=None, **kwargs):
        if not manager_id or not str(manager_id).isdigit():
            return request.make_json_response(
                {"error": "Valid integer manager_id parameter is required."},
                status=400,
            )

        manager_id = int(manager_id)
        orders = request.env["sale.order"].search(
            [("pickup_point_id.manager_id", "=", manager_id)]
        )

        data = [
            {
                "id": order.id,
                "name": order.name,
                "customer": order.partner_id.name,
                "pickup_point": order.pickup_point_id.name,
                "pickup_code": order.pickup_point_id.code,
                "is_priority": order.is_priority,
                "amount_total": order.amount_total,
                "state": order.state,
            }
            for order in orders
        ]
        return request.make_json_response({"count": len(data), "orders": data})
