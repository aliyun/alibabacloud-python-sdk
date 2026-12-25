# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAssetCategoriesRequest(DaraModel):
    def __init__(
        self,
        parent_category_id: int = None,
        tid: int = None,
    ):
        # The parent folder ID to start from. Leave this parameter empty to start from the root folder.
        self.parent_category_id = parent_category_id
        # The tenant ID.
        # > You can view the tenant ID by hovering over the profile icon in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.parent_category_id is not None:
            result['ParentCategoryId'] = self.parent_category_id

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ParentCategoryId') is not None:
            self.parent_category_id = m.get('ParentCategoryId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

