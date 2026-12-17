# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAppDatabaseRecordRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        check_references: bool = None,
        expected_revision: int = None,
        id: str = None,
        table: str = None,
    ):
        # The business ID of the target site. Use a site that the current account has permissions to manage and that has been initialized with the standard CMS.
        self.biz_id = biz_id
        # Specifies whether to check reference relationships. This parameter must be set to true when you delete categories or single pages.
        self.check_references = check_references
        # Required when modifying a record that has a version number. Use the revision returned when you read the record. If a version conflict occurs, re-read the record first.
        self.expected_revision = expected_revision
        # The UUID of the target record.
        self.id = id
        # The name of the site content table. Use lowercase table names. The valid values depend on the operation. For example, products represents commodities.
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

        if self.check_references is not None:
            result['CheckReferences'] = self.check_references

        if self.expected_revision is not None:
            result['ExpectedRevision'] = self.expected_revision

        if self.id is not None:
            result['Id'] = self.id

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('CheckReferences') is not None:
            self.check_references = m.get('CheckReferences')

        if m.get('ExpectedRevision') is not None:
            self.expected_revision = m.get('ExpectedRevision')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

