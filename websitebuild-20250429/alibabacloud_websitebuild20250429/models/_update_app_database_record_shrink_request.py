# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAppDatabaseRecordShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        expected_revision: int = None,
        id: str = None,
        patch_shrink: str = None,
        table: str = None,
    ):
        # The business ID of the target site. Specify a site that the current account has permissions to manage and that is initialized with standard CMS.
        self.biz_id = biz_id
        # Required when modifying a record with a revision number. Use the revision returned when you read the record. If a version conflict occurs, re-read the record first.
        self.expected_revision = expected_revision
        # The UUID of the target record.
        self.id = id
        # Contains only the writable columns that need to be modified. Fields that are not specified retain their original values.
        self.patch_shrink = patch_shrink
        # The name of the site content table. Use a lowercase table name. The available options depend on the operation. For example, products represents products.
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

        if self.expected_revision is not None:
            result['ExpectedRevision'] = self.expected_revision

        if self.id is not None:
            result['Id'] = self.id

        if self.patch_shrink is not None:
            result['Patch'] = self.patch_shrink

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('ExpectedRevision') is not None:
            self.expected_revision = m.get('ExpectedRevision')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Patch') is not None:
            self.patch_shrink = m.get('Patch')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

