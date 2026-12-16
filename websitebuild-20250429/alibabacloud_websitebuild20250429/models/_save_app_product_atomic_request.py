# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class SaveAppProductAtomicRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        category_ids: List[str] = None,
        client_token: str = None,
        expected_revision: int = None,
        external_sync_key: str = None,
        product: Dict[str, Any] = None,
        product_id: str = None,
        skus: List[Dict[str, Any]] = None,
        sync_mode: str = None,
    ):
        # The business ID of the target site. Use a site that the current account has permissions to manage and where the standard CMS is initialized.
        self.biz_id = biz_id
        # The list of category UUIDs to associate with the product.
        self.category_ids = category_ids
        # The idempotency token used to identify the same creation request. Keep the token and request content unchanged during retries.
        self.client_token = client_token
        # Required when modifying a versioned record. Use the revision returned when reading the record. If a version conflict occurs, re-read the record first.
        self.expected_revision = expected_revision
        # The synchronization identifier of the product in the external system, used for subsequent lookups by business key.
        self.external_sync_key = external_sync_key
        # The writable fields of the product primary record. When creating a product, provide at least the title and slug.
        self.product = product
        # The UUID of the product to update. Provide this parameter along with ExpectedRevision when updating a product. Omit both parameters when creating a product.
        self.product_id = product_id
        # The product specification details. Each object describes a SKU and uses fields such as sku_code, spec_key, and price.
        self.skus = skus
        # The synchronization mode for child items. Use patch_children for partial updates and replace_children for full replacements. Provide all child items when performing a full replacement.
        self.sync_mode = sync_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.category_ids is not None:
            result['CategoryIds'] = self.category_ids

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.expected_revision is not None:
            result['ExpectedRevision'] = self.expected_revision

        if self.external_sync_key is not None:
            result['ExternalSyncKey'] = self.external_sync_key

        if self.product is not None:
            result['Product'] = self.product

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.skus is not None:
            result['Skus'] = self.skus

        if self.sync_mode is not None:
            result['SyncMode'] = self.sync_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('CategoryIds') is not None:
            self.category_ids = m.get('CategoryIds')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ExpectedRevision') is not None:
            self.expected_revision = m.get('ExpectedRevision')

        if m.get('ExternalSyncKey') is not None:
            self.external_sync_key = m.get('ExternalSyncKey')

        if m.get('Product') is not None:
            self.product = m.get('Product')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Skus') is not None:
            self.skus = m.get('Skus')

        if m.get('SyncMode') is not None:
            self.sync_mode = m.get('SyncMode')

        return self

