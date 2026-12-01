# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteCategoryRequest(DaraModel):
    def __init__(
        self,
        cate_id: int = None,
    ):
        # The category ID. You can obtain the category ID by using the following methods:
        # - Log on to the [IMS console](https://ims.console.aliyun.com), and choose **Media Asset Management** > **Category Management** to view the category ID.
        # - When you create a category by calling the create category operation, the category ID is the value of CateId in the response.
        # - When you query a category by calling the get category operation, the category ID is the value of CateId in the response.
        # 
        # This parameter is required.
        self.cate_id = cate_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cate_id is not None:
            result['CateId'] = self.cate_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CateId') is not None:
            self.cate_id = m.get('CateId')

        return self

