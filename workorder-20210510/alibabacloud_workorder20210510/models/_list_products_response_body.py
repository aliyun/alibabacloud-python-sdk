# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_workorder20210510 import models as main_models
from darabonba.model import DaraModel

class ListProductsResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: List[main_models.ListProductsResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        self.data = data
        self.message = message
        self.request_id = request_id
        self.success = success

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListProductsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListProductsResponseBodyData(DaraModel):
    def __init__(
        self,
        order_number: int = None,
        roots: List[main_models.ListProductsResponseBodyDataRoots] = None,
        top_category_id: int = None,
        top_category_name: str = None,
    ):
        self.order_number = order_number
        self.roots = roots
        self.top_category_id = top_category_id
        self.top_category_name = top_category_name

    def validate(self):
        if self.roots:
            for v1 in self.roots:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order_number is not None:
            result['OrderNumber'] = self.order_number

        result['Roots'] = []
        if self.roots is not None:
            for k1 in self.roots:
                result['Roots'].append(k1.to_map() if k1 else None)

        if self.top_category_id is not None:
            result['TopCategoryId'] = self.top_category_id

        if self.top_category_name is not None:
            result['TopCategoryName'] = self.top_category_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OrderNumber') is not None:
            self.order_number = m.get('OrderNumber')

        self.roots = []
        if m.get('Roots') is not None:
            for k1 in m.get('Roots'):
                temp_model = main_models.ListProductsResponseBodyDataRoots()
                self.roots.append(temp_model.from_map(k1))

        if m.get('TopCategoryId') is not None:
            self.top_category_id = m.get('TopCategoryId')

        if m.get('TopCategoryName') is not None:
            self.top_category_name = m.get('TopCategoryName')

        return self

class ListProductsResponseBodyDataRoots(DaraModel):
    def __init__(
        self,
        category_id: int = None,
        category_name: str = None,
    ):
        self.category_id = category_id
        self.category_name = category_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.category_name is not None:
            result['CategoryName'] = self.category_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('CategoryName') is not None:
            self.category_name = m.get('CategoryName')

        return self

