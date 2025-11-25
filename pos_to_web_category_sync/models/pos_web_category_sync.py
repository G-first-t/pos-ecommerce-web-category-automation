# -*- coding: utf-8 -*-
from odoo import api, models

class PosWebCategorySync(models.Model):
    _name = 'pos.web.category.sync'
    _description = 'POS → Website Category Sync'

    def _get_or_create_web_category(self, pos_cat, parent_web_cat=False):
        """
        Recursively create the full parent chain of POS categories
        inside Website categories, matching by BOTH name + parent.
        """
        WebCat = self.env['product.public.category']

        # Build search domain: name + parent match
        domain = [('name', '=', pos_cat.name)]
        if parent_web_cat:
            domain.append(('parent_id', '=', parent_web_cat.id))
        else:
            domain.append(('parent_id', '=', False))

        # Check if it exists
        web_cat = WebCat.search(domain, limit=1)

        if not web_cat:
            # Create this category (after parent)
            web_cat = WebCat.create({
                'name': pos_cat.name,
                'parent_id': parent_web_cat.id if parent_web_cat else False,
            })

        return web_cat

    def _sync_category_chain(self, pos_cat):
        """
        Builds the full chain like:
            All → Clothes → Jeans
        """
        parent_web = False
        chain = []

        # Build the POS chain upward:
        current = pos_cat
        while current:
            chain.insert(0, current)  # insert at beginning
            current = current.parent_id

        # Convert POS chain → Website chain
        for c in chain:
            parent_web = self._get_or_create_web_category(c, parent_web_cat=parent_web)

        return parent_web

    @api.model
    def sync_pos_to_web_categories(self):
        Product = self.env['product.template']

        for product in Product.search([]):
            for pos_cat in product.pos_categ_ids:

                final_web_cat = self._sync_category_chain(pos_cat)

                # Assign product to the final category only
                if final_web_cat.id not in product.public_categ_ids.ids:
                    product.write({
                        'public_categ_ids': [(4, final_web_cat.id)]
                    })

        return True
