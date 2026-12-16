# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List, Any

from darabonba.model import DaraModel

class BatchUpdateAppDatabaseRecordsRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        expected_revisions: Dict[str, int] = None,
        filters: List[Dict[str, Any]] = None,
        ids: List[str] = None,
        limit: int = None,
        patch: Dict[str, Any] = None,
        table: str = None,
    ):
        # The business ID of the target site. Specify a site that the current account has permissions to manage and for which standard CMS is initialized.
        self.biz_id = biz_id
        # The mapping of record UUIDs to expected version numbers. When updating versioned records by using Ids, you must provide a version for each record.
        self.expected_revisions = expected_revisions
        # Used only to clear placeholder data. Only one condition is allowed: is_sample equals true. In this case, set is_deleted to true in Patch and omit Ids.
        self.filters = filters
        # The UUIDs of the records to be updated. This parameter is mutually exclusive with Filters.
        self.ids = ids
        # The maximum number of records to process in this request. The maximum value is 200.
        self.limit = limit
        # Contains only the writable columns to be modified. Fields not specified retain their original values.
        self.patch = patch
        # The name of the site content table in lowercase. The valid values depend on the operation. For example, products indicates commodities.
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

        if self.expected_revisions is not None:
            result['ExpectedRevisions'] = self.expected_revisions

        if self.filters is not None:
            result['Filters'] = self.filters

        if self.ids is not None:
            result['Ids'] = self.ids

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.patch is not None:
            result['Patch'] = self.patch

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('ExpectedRevisions') is not None:
            self.expected_revisions = m.get('ExpectedRevisions')

        if m.get('Filters') is not None:
            self.filters = m.get('Filters')

        if m.get('Ids') is not None:
            self.ids = m.get('Ids')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('Patch') is not None:
            self.patch = m.get('Patch')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

