# odoo-17



Assessment: Rug purchase module
Module name: surya_purchase_enhancement
Surya’s procurement team buys rugs packed in cartons. They need packing details on
purchase orders and a quality check on large orders before confirmation. Extend the
existing Purchase app to do this.
Do not use AI for this assessment.
Must have
1. A product can be marked as a rug, with a standard number of pieces per carton.
2. Choosing a product on a purchase line brings in its pieces per carton. The user can
change it and enters the number of cartons.
3. Each line shows its total pieces. On rug lines, the order quantity equals cartons ×
pieces per carton. The order shows the total pieces of all rug lines and can be filtered
on it.
4. The order shows the vendor’s country without anyone typing it, and orders can be
grouped by it.
5. A rug line cannot be saved with zero or negative cartons or pieces per carton. Other
products are not affected.
6. An order above 100 pieces cannot be confirmed until a purchase manager clears its
quality check. The check status is visible on the order. If a cleared order’s lines
change, it needs a quality check again.
7. Maintain a list of weaving mills (name, code). No two mills may share a code. A
product can belong to one mill. Each mill shows its products.
8. A product can carry several quality certificates.
9. Purchase users can only view mills. Purchase managers can manage them.
10. Provide the screens and menus needed, including search, a Pending inspection filter
and grouping.
Stretch goals
• Each order needing a check gets its own inspection number automatically, including
when many orders are imported together.
• Add a Pending Inspection button at the top of the purchase order list, built with OWL,
that opens those orders.
• A manager can select several orders and pass or fail them in one popup, giving a
reason.
• A mill that still has products cannot be deleted.
• A manager can see which orders are waiting for their decision. Other users see that
none are waiting for them.