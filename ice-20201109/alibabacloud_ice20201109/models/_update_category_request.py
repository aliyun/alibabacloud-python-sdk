# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCategoryRequest(DaraModel):
    def __init__(
        self,
        cate_id: int = None,
        cate_name: str = None,
    ):
        # The category ID. You can obtain the ID by using one of the following methods:
        # - Log on to the [IMS console](https://ims.console.aliyun.com) and choose **Media assets** > **Categories** to view the category ID.
        # - When you create a category by calling the create category operation, the category ID is the value of the CateId response parameter.
        # - When you query a category by calling the get category operation, the category ID is the value of the CateId response parameter.
        # 
        # This parameter is required.
        self.cate_id = cate_id
        # The name of the category.
        # 
        # This parameter is required.
        self.cate_name = cate_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cate_id is not None:
            result['CateId'] = self.cate_id

        if self.cate_name is not None:
            result['CateName'] = self.cate_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CateId') is not None:
            self.cate_id = m.get('CateId')

        if m.get('CateName') is not None:
            self.cate_name = m.get('CateName')

        return self

