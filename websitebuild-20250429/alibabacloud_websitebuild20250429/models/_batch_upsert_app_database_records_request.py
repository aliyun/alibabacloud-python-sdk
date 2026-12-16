# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class BatchUpsertAppDatabaseRecordsRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        conflict_key: str = None,
        limit: int = None,
        on_existing: str = None,
        records: List[Dict[str, Any]] = None,
        table: str = None,
    ):
        # The business ID of the target site. Specify a site that the current account has permissions to manage and for which the standard CMS is initialized.
        self.biz_id = biz_id
        # The key used to determine whether a record already exists. Use external_sync_key for products, articles, cases, blogs, and media, type_slug for categories, and relation_edge for content associations.
        self.conflict_key = conflict_key
        # The maximum number of records to process in this request. The maximum value is 200.
        self.limit = limit
        # The action to take when an active record is matched. require_revision updates the record based on the version, and skip skips existing versioned records.
        self.on_existing = on_existing
        # Each element represents a record and contains the fields that correspond to the conflict key. To update an existing versioned record that matches the conflict key, specify ExpectedRevision in the element.
        self.records = records
        # The name of the site content table. Use lowercase letters for the table name. The valid values depend on the operation. For example, products refers to products.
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

        if self.conflict_key is not None:
            result['ConflictKey'] = self.conflict_key

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.on_existing is not None:
            result['OnExisting'] = self.on_existing

        if self.records is not None:
            result['Records'] = self.records

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('ConflictKey') is not None:
            self.conflict_key = m.get('ConflictKey')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('OnExisting') is not None:
            self.on_existing = m.get('OnExisting')

        if m.get('Records') is not None:
            self.records = m.get('Records')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

