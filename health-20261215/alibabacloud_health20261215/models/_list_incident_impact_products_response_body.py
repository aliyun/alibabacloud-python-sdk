# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_health20261215 import models as main_models
from darabonba.model import DaraModel

class ListIncidentImpactProductsResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: List[main_models.ListIncidentImpactProductsResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # 影响产品列表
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
                temp_model = main_models.ListIncidentImpactProductsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListIncidentImpactProductsResponseBodyData(DaraModel):
    def __init__(
        self,
        product_code: str = None,
        product_name: main_models.ListIncidentImpactProductsResponseBodyDataProductName = None,
    ):
        self.product_code = product_code
        self.product_name = product_name

    def validate(self):
        if self.product_name:
            self.product_name.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.product_name is not None:
            result['ProductName'] = self.product_name.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('ProductName') is not None:
            temp_model = main_models.ListIncidentImpactProductsResponseBodyDataProductName()
            self.product_name = temp_model.from_map(m.get('ProductName'))

        return self

class ListIncidentImpactProductsResponseBodyDataProductName(DaraModel):
    def __init__(
        self,
        en: str = None,
        zh: str = None,
    ):
        self.en = en
        self.zh = zh

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.en is not None:
            result['En'] = self.en

        if self.zh is not None:
            result['Zh'] = self.zh

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('En') is not None:
            self.en = m.get('En')

        if m.get('Zh') is not None:
            self.zh = m.get('Zh')

        return self

