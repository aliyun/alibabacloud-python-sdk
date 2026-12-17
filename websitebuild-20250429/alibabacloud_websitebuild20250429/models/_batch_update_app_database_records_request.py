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
        # The business ID of the target site. Specify a site that the current account has permissions to manage and that has standard CMS initialized.
        self.biz_id = biz_id
        # The mapping from primary keys to expected versions.
        self.expected_revisions = expected_revisions
        # The filter conditions in JSON format. This parameter is mutually exclusive with ids. All matched records are updated.
        self.filters = filters
        # The primary keys of the records to update. This parameter is mutually exclusive with filters.
        self.ids = ids
        # The maximum number of records to process in this request. Maximum value: 200.
        self.limit = limit
        # The unified update payload in JSON format. The fields must be included in the write whitelist.
        self.patch = patch
        # The name of the site content table. Use lowercase letters for the table name. The valid values depend on the operation. For example, products indicates commodities.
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

