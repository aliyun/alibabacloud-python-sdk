# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAppDatabaseRecordShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        id: str = None,
        include_shrink: str = None,
        include_deleted: bool = None,
        include_deleted_children: bool = None,
        lookup_key_shrink: str = None,
        table: str = None,
    ):
        # The business ID of the target site. Use a site that the current account has permissions to manage and that has been initialized with the standard CMS.
        self.biz_id = biz_id
        # The UUID of the record. If you specify Id, you cannot specify LookupKey at the same time.
        self.id = id
        # The associated data to return at the same time. For products, you can expand product_skus and product_category_links.
        self.include_shrink = include_shrink
        # Specifies whether to include soft-deleted primary records. Default value: false.
        self.include_deleted = include_deleted
        # Specifies whether to include soft-deleted child records when expanding associated data. Default value: false.
        self.include_deleted_children = include_deleted_children
        # Looks up a record by business key. You can query products by Slug or ExternalSyncKey. For categories, you must specify both CategoryType and Slug. You cannot specify this parameter and Id at the same time.
        self.lookup_key_shrink = lookup_key_shrink
        # The name of the site content table. Use lowercase table names. The valid values depend on the operation. For example, products represents products.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.id is not None:
            result['Id'] = self.id

        if self.include_shrink is not None:
            result['Include'] = self.include_shrink

        if self.include_deleted is not None:
            result['IncludeDeleted'] = self.include_deleted

        if self.include_deleted_children is not None:
            result['IncludeDeletedChildren'] = self.include_deleted_children

        if self.lookup_key_shrink is not None:
            result['LookupKey'] = self.lookup_key_shrink

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Include') is not None:
            self.include_shrink = m.get('Include')

        if m.get('IncludeDeleted') is not None:
            self.include_deleted = m.get('IncludeDeleted')

        if m.get('IncludeDeletedChildren') is not None:
            self.include_deleted_children = m.get('IncludeDeletedChildren')

        if m.get('LookupKey') is not None:
            self.lookup_key_shrink = m.get('LookupKey')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

