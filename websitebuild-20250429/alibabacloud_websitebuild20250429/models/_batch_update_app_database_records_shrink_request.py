# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BatchUpdateAppDatabaseRecordsShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        expected_revisions_shrink: str = None,
        filters_shrink: str = None,
        ids_shrink: str = None,
        limit: int = None,
        patch_shrink: str = None,
        table: str = None,
    ):
        # The business ID of the target site. Specify a site that the current account has permissions to manage and for which standard CMS is initialized.
        self.biz_id = biz_id
        # The mapping of record UUIDs to expected version numbers. When updating versioned records by using Ids, you must provide a version for each record.
        self.expected_revisions_shrink = expected_revisions_shrink
        # Used only to clear placeholder data. Only one condition is allowed: is_sample equals true. In this case, set is_deleted to true in Patch and omit Ids.
        self.filters_shrink = filters_shrink
        # The UUIDs of the records to be updated. This parameter is mutually exclusive with Filters.
        self.ids_shrink = ids_shrink
        # The maximum number of records to process in this request. The maximum value is 200.
        self.limit = limit
        # Contains only the writable columns to be modified. Fields not specified retain their original values.
        self.patch_shrink = patch_shrink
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

        if self.expected_revisions_shrink is not None:
            result['ExpectedRevisions'] = self.expected_revisions_shrink

        if self.filters_shrink is not None:
            result['Filters'] = self.filters_shrink

        if self.ids_shrink is not None:
            result['Ids'] = self.ids_shrink

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.patch_shrink is not None:
            result['Patch'] = self.patch_shrink

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('ExpectedRevisions') is not None:
            self.expected_revisions_shrink = m.get('ExpectedRevisions')

        if m.get('Filters') is not None:
            self.filters_shrink = m.get('Filters')

        if m.get('Ids') is not None:
            self.ids_shrink = m.get('Ids')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('Patch') is not None:
            self.patch_shrink = m.get('Patch')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

