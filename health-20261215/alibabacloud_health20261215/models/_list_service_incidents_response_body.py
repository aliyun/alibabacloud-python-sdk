# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_health20261215 import models as main_models
from darabonba.model import DaraModel

class ListServiceIncidentsResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: main_models.ListServiceIncidentsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # 分页的服务异常事件列表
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
            temp_model = main_models.ListServiceIncidentsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListServiceIncidentsResponseBodyData(DaraModel):
    def __init__(
        self,
        api_pagination: main_models.ListServiceIncidentsResponseBodyDataApiPagination = None,
        data: List[main_models.ListServiceIncidentsResponseBodyDataData] = None,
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
            temp_model = main_models.ListServiceIncidentsResponseBodyDataApiPagination()
            self.api_pagination = temp_model.from_map(m.get('ApiPagination'))

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListServiceIncidentsResponseBodyDataData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class ListServiceIncidentsResponseBodyDataData(DaraModel):
    def __init__(
        self,
        gmt_create_time_stamp: int = None,
        impact_products: List[main_models.ListServiceIncidentsResponseBodyDataDataImpactProducts] = None,
        impact_regions: List[main_models.ListServiceIncidentsResponseBodyDataDataImpactRegions] = None,
        last_update_time_stamp: int = None,
        phd_type: str = None,
        start_time_stamp: int = None,
        status: int = None,
        title: main_models.ListServiceIncidentsResponseBodyDataDataTitle = None,
        vid: str = None,
    ):
        self.gmt_create_time_stamp = gmt_create_time_stamp
        self.impact_products = impact_products
        self.impact_regions = impact_regions
        self.last_update_time_stamp = last_update_time_stamp
        # 事件类型，service_failure为服务异常
        self.phd_type = phd_type
        self.start_time_stamp = start_time_stamp
        # 状态，1处理中，2已完成
        self.status = status
        self.title = title
        # 事件单号
        self.vid = vid

    def validate(self):
        if self.impact_products:
            for v1 in self.impact_products:
                 if v1:
                    v1.validate()
        if self.impact_regions:
            for v1 in self.impact_regions:
                 if v1:
                    v1.validate()
        if self.title:
            self.title.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gmt_create_time_stamp is not None:
            result['GmtCreateTimeStamp'] = self.gmt_create_time_stamp

        result['ImpactProducts'] = []
        if self.impact_products is not None:
            for k1 in self.impact_products:
                result['ImpactProducts'].append(k1.to_map() if k1 else None)

        result['ImpactRegions'] = []
        if self.impact_regions is not None:
            for k1 in self.impact_regions:
                result['ImpactRegions'].append(k1.to_map() if k1 else None)

        if self.last_update_time_stamp is not None:
            result['LastUpdateTimeStamp'] = self.last_update_time_stamp

        if self.phd_type is not None:
            result['PhdType'] = self.phd_type

        if self.start_time_stamp is not None:
            result['StartTimeStamp'] = self.start_time_stamp

        if self.status is not None:
            result['Status'] = self.status

        if self.title is not None:
            result['Title'] = self.title.to_map()

        if self.vid is not None:
            result['Vid'] = self.vid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GmtCreateTimeStamp') is not None:
            self.gmt_create_time_stamp = m.get('GmtCreateTimeStamp')

        self.impact_products = []
        if m.get('ImpactProducts') is not None:
            for k1 in m.get('ImpactProducts'):
                temp_model = main_models.ListServiceIncidentsResponseBodyDataDataImpactProducts()
                self.impact_products.append(temp_model.from_map(k1))

        self.impact_regions = []
        if m.get('ImpactRegions') is not None:
            for k1 in m.get('ImpactRegions'):
                temp_model = main_models.ListServiceIncidentsResponseBodyDataDataImpactRegions()
                self.impact_regions.append(temp_model.from_map(k1))

        if m.get('LastUpdateTimeStamp') is not None:
            self.last_update_time_stamp = m.get('LastUpdateTimeStamp')

        if m.get('PhdType') is not None:
            self.phd_type = m.get('PhdType')

        if m.get('StartTimeStamp') is not None:
            self.start_time_stamp = m.get('StartTimeStamp')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Title') is not None:
            temp_model = main_models.ListServiceIncidentsResponseBodyDataDataTitle()
            self.title = temp_model.from_map(m.get('Title'))

        if m.get('Vid') is not None:
            self.vid = m.get('Vid')

        return self

class ListServiceIncidentsResponseBodyDataDataTitle(DaraModel):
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

class ListServiceIncidentsResponseBodyDataDataImpactRegions(DaraModel):
    def __init__(
        self,
        region_code: str = None,
        region_name: main_models.ListServiceIncidentsResponseBodyDataDataImpactRegionsRegionName = None,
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
            temp_model = main_models.ListServiceIncidentsResponseBodyDataDataImpactRegionsRegionName()
            self.region_name = temp_model.from_map(m.get('RegionName'))

        return self

class ListServiceIncidentsResponseBodyDataDataImpactRegionsRegionName(DaraModel):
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

class ListServiceIncidentsResponseBodyDataDataImpactProducts(DaraModel):
    def __init__(
        self,
        product_code: str = None,
        product_name: main_models.ListServiceIncidentsResponseBodyDataDataImpactProductsProductName = None,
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
            temp_model = main_models.ListServiceIncidentsResponseBodyDataDataImpactProductsProductName()
            self.product_name = temp_model.from_map(m.get('ProductName'))

        return self

class ListServiceIncidentsResponseBodyDataDataImpactProductsProductName(DaraModel):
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

class ListServiceIncidentsResponseBodyDataApiPagination(DaraModel):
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

