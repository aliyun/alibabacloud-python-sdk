# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_mhub20170825 import models as main_models
from darabonba.model import DaraModel

class ListProductsResponseBody(DaraModel):
    def __init__(
        self,
        product_infos: main_models.ListProductsResponseBodyProductInfos = None,
        request_id: str = None,
        total: int = None,
        ubsms_status: str = None,
    ):
        self.product_infos = product_infos
        # The ID of the request.
        self.request_id = request_id
        # The total number of query results.
        self.total = total
        # The current account status. Valid values:
        #     
        # - enabled: The account is activated.
        # - disabled: The account is disabled.
        # - inDebt: The account is suspended due to overdue payments for 24 hours or less.
        # - inDebt24h: The account is suspended due to overdue payments for more than 24 hours.
        self.ubsms_status = ubsms_status

    def validate(self):
        if self.product_infos:
            self.product_infos.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.product_infos is not None:
            result['ProductInfos'] = self.product_infos.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total is not None:
            result['Total'] = self.total

        if self.ubsms_status is not None:
            result['UbsmsStatus'] = self.ubsms_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProductInfos') is not None:
            temp_model = main_models.ListProductsResponseBodyProductInfos()
            self.product_infos = temp_model.from_map(m.get('ProductInfos'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        if m.get('UbsmsStatus') is not None:
            self.ubsms_status = m.get('UbsmsStatus')

        return self

class ListProductsResponseBodyProductInfos(DaraModel):
    def __init__(
        self,
        product_info: List[main_models.ListProductsResponseBodyProductInfosProductInfo] = None,
    ):
        self.product_info = product_info

    def validate(self):
        if self.product_info:
            for v1 in self.product_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ProductInfo'] = []
        if self.product_info is not None:
            for k1 in self.product_info:
                result['ProductInfo'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.product_info = []
        if m.get('ProductInfo') is not None:
            for k1 in m.get('ProductInfo'):
                temp_model = main_models.ListProductsResponseBodyProductInfosProductInfo()
                self.product_info.append(temp_model.from_map(k1))

        return self

class ListProductsResponseBodyProductInfosProductInfo(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        encoded_icon: str = None,
        industry_id: int = None,
        name: str = None,
        platforms: str = None,
        product_id: int = None,
        readonly: bool = None,
    ):
        self.create_time = create_time
        self.description = description
        self.encoded_icon = encoded_icon
        self.industry_id = industry_id
        self.name = name
        self.platforms = platforms
        self.product_id = product_id
        self.readonly = readonly

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.encoded_icon is not None:
            result['EncodedIcon'] = self.encoded_icon

        if self.industry_id is not None:
            result['IndustryId'] = self.industry_id

        if self.name is not None:
            result['Name'] = self.name

        if self.platforms is not None:
            result['Platforms'] = self.platforms

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.readonly is not None:
            result['Readonly'] = self.readonly

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EncodedIcon') is not None:
            self.encoded_icon = m.get('EncodedIcon')

        if m.get('IndustryId') is not None:
            self.industry_id = m.get('IndustryId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Platforms') is not None:
            self.platforms = m.get('Platforms')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('Readonly') is not None:
            self.readonly = m.get('Readonly')

        return self

