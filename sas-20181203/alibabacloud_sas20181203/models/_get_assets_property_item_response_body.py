# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class GetAssetsPropertyItemResponseBody(DaraModel):
    def __init__(
        self,
        page_info: main_models.GetAssetsPropertyItemResponseBodyPageInfo = None,
        property_items: List[main_models.GetAssetsPropertyItemResponseBodyPropertyItems] = None,
        request_id: str = None,
    ):
        # The paging information for a paged query.
        self.page_info = page_info
        # The collection of Asset Fingerprints aggregation entries.
        self.property_items = property_items
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.page_info:
            self.page_info.validate()
        if self.property_items:
            for v1 in self.property_items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        result['PropertyItems'] = []
        if self.property_items is not None:
            for k1 in self.property_items:
                result['PropertyItems'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageInfo') is not None:
            temp_model = main_models.GetAssetsPropertyItemResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        self.property_items = []
        if m.get('PropertyItems') is not None:
            for k1 in m.get('PropertyItems'):
                temp_model = main_models.GetAssetsPropertyItemResponseBodyPropertyItems()
                self.property_items.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAssetsPropertyItemResponseBodyPropertyItems(DaraModel):
    def __init__(
        self,
        count: int = None,
        domain: str = None,
        middleware_name: str = None,
        model_name: str = None,
        module_name: str = None,
        path: str = None,
    ):
        # The number of servers that correspond to the Asset Fingerprints aggregation item.
        self.count = count
        # The domain name.
        # > This parameter is returned only when **Biz** is set to **web_server**.
        self.domain = domain
        # The name of the AI tool.
        self.middleware_name = middleware_name
        # The large model service name.
        self.model_name = model_name
        # The name of the module.
        # > This parameter is returned only when **Biz** is set to **lkm**.
        self.module_name = module_name
        # The path of the startup item.
        # > This parameter is returned only when **Biz** is set to **autorun**.
        self.path = path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.middleware_name is not None:
            result['MiddlewareName'] = self.middleware_name

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.module_name is not None:
            result['ModuleName'] = self.module_name

        if self.path is not None:
            result['Path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('MiddlewareName') is not None:
            self.middleware_name = m.get('MiddlewareName')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModuleName') is not None:
            self.module_name = m.get('ModuleName')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        return self

class GetAssetsPropertyItemResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of Asset Fingerprints aggregation entries displayed on the current page.
        self.count = count
        # The current page number during paging in a paged query.
        self.current_page = current_page
        # The number of Asset Fingerprints aggregation entries returned per page during paging in a paged query.
        self.page_size = page_size
        # The total number of Asset Fingerprints aggregation entries returned.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

