# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSqlFilesRequest(DaraModel):
    def __init__(
        self,
        fuzzy_sql_file_name: str = None,
        parent_id: str = None,
    ):
        # The name of the query script for fuzzy matching.
        self.fuzzy_sql_file_name = fuzzy_sql_file_name
        # The ID of the parent folder.
        self.parent_id = parent_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fuzzy_sql_file_name is not None:
            result['fuzzySqlFileName'] = self.fuzzy_sql_file_name

        if self.parent_id is not None:
            result['parentId'] = self.parent_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fuzzySqlFileName') is not None:
            self.fuzzy_sql_file_name = m.get('fuzzySqlFileName')

        if m.get('parentId') is not None:
            self.parent_id = m.get('parentId')

        return self

