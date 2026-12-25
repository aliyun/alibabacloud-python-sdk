# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCategoryMountedTablesRequest(DaraModel):
    def __init__(
        self,
        category_id: int = None,
        db_id: int = None,
        offset: int = None,
        size: int = None,
        tid: int = None,
    ):
        # The category ID. Typically, set this parameter to L1. The response recursively includes all mounted tables under this category and its descendant categories.
        # 
        # This parameter is required.
        self.category_id = category_id
        # The database ID used to filter results. This parameter is optional.
        self.db_id = db_id
        # The pagination offset. Default value: 0.
        self.offset = offset
        # The number of entries per page. Default value: 100. Maximum value: 500.
        self.size = size
        # The tenant ID.
        # > Move the pointer over the profile picture in the upper-right corner of the console to view the tenant ID. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.offset is not None:
            result['Offset'] = self.offset

        if self.size is not None:
            result['Size'] = self.size

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

