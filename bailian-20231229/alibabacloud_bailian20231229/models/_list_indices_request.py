# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIndicesRequest(DaraModel):
    def __init__(
        self,
        index_id: str = None,
        index_name: str = None,
        page_number: str = None,
        page_size: str = None,
    ):
        # The ID of the knowledge base, which is the `Data.Id` value returned by the CreateIndex operation.
        self.index_id = index_id
        # The name of the knowledge base. You can search for a knowledge base by name. The name must be 1 to 20 characters in length and can contain Unicode letters, including English letters, Chinese characters, and digits. It can also contain colons (:), underscores (_), periods (.), and hyphens (-).
        # 
        # Default value: empty. An empty value indicates that all knowledge bases in the specified workspace are queried.
        self.index_name = index_name
        # The page number to query. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of knowledge bases to return on each page in a paged query. There is no maximum limit for paging.
        # Default value: 10.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.index_name is not None:
            result['IndexName'] = self.index_name

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('IndexName') is not None:
            self.index_name = m.get('IndexName')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

