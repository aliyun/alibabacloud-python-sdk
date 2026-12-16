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
        self.biz_id = biz_id
        self.check_references = check_references
        self.expected_revision = expected_revision
        self.id = id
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

