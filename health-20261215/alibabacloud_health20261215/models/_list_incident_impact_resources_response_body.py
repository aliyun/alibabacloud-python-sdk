# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_health20261215 import models as main_models
from darabonba.model import DaraModel

class ListIncidentImpactResourcesResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: main_models.ListIncidentImpactResourcesResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # 分页的影响资源列表
        self.data = data
        self.message = message
        self.request_id = request_id
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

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

        if m.get('Data') is not None:
            temp_model = main_models.ListIncidentImpactResourcesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListIncidentImpactResourcesResponseBodyData(DaraModel):
    def __init__(
        self,
        api_pagination: main_models.ListIncidentImpactResourcesResponseBodyDataApiPagination = None,
        data: List[main_models.ListIncidentImpactResourcesResponseBodyDataData] = None,
        total: int = None,
    ):
        self.api_pagination = api_pagination
        self.data = data
        self.total = total

    def validate(self):
        if self.api_pagination:
            self.api_pagination.validate()
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_pagination is not None:
            result['ApiPagination'] = self.api_pagination.to_map()

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiPagination') is not None:
            temp_model = main_models.ListIncidentImpactResourcesResponseBodyDataApiPagination()
            self.api_pagination = temp_model.from_map(m.get('ApiPagination'))

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListIncidentImpactResourcesResponseBodyDataData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class ListIncidentImpactResourcesResponseBodyDataData(DaraModel):
    def __init__(
        self,
        product: main_models.ListIncidentImpactResourcesResponseBodyDataDataProduct = None,
        region: main_models.ListIncidentImpactResourcesResponseBodyDataDataRegion = None,
        resource_id: str = None,
    ):
        self.product = product
        self.region = region
        self.resource_id = resource_id

    def validate(self):
        if self.product:
            self.product.validate()
        if self.region:
            self.region.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.product is not None:
            result['Product'] = self.product.to_map()

        if self.region is not None:
            result['Region'] = self.region.to_map()

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Product') is not None:
            temp_model = main_models.ListIncidentImpactResourcesResponseBodyDataDataProduct()
            self.product = temp_model.from_map(m.get('Product'))

        if m.get('Region') is not None:
            temp_model = main_models.ListIncidentImpactResourcesResponseBodyDataDataRegion()
            self.region = temp_model.from_map(m.get('Region'))

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        return self

class ListIncidentImpactResourcesResponseBodyDataDataRegion(DaraModel):
    def __init__(
        self,
        region_code: str = None,
        region_name: main_models.ListIncidentImpactResourcesResponseBodyDataDataRegionRegionName = None,
    ):
        self.region_code = region_code
        self.region_name = region_name

    def validate(self):
        if self.region_name:
            self.region_name.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_code is not None:
            result['RegionCode'] = self.region_code

        if self.region_name is not None:
            result['RegionName'] = self.region_name.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionCode') is not None:
            self.region_code = m.get('RegionCode')

        if m.get('RegionName') is not None:
            temp_model = main_models.ListIncidentImpactResourcesResponseBodyDataDataRegionRegionName()
            self.region_name = temp_model.from_map(m.get('RegionName'))

        return self

class ListIncidentImpactResourcesResponseBodyDataDataRegionRegionName(DaraModel):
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

class ListIncidentImpactResourcesResponseBodyDataDataProduct(DaraModel):
    def __init__(
        self,
        product_code: str = None,
        product_name: main_models.ListIncidentImpactResourcesResponseBodyDataDataProductProductName = None,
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
            temp_model = main_models.ListIncidentImpactResourcesResponseBodyDataDataProductProductName()
            self.product_name = temp_model.from_map(m.get('ProductName'))

        return self

class ListIncidentImpactResourcesResponseBodyDataDataProductProductName(DaraModel):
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

class ListIncidentImpactResourcesResponseBodyDataApiPagination(DaraModel):
    def __init__(
        self,
        limit: int = None,
        page: int = None,
    ):
        self.limit = limit
        self.page = page

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.limit is not None:
            result['Limit'] = self.limit

        if self.page is not None:
            result['Page'] = self.page

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        return self

