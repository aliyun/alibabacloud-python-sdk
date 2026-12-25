# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpListDashboardBucketsResponseBody(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        items: List[main_models.SddpListDashboardBucketsResponseBodyItems] = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        self.current_page = current_page
        self.items = items
        self.page_size = page_size
        self.request_id = request_id
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.SddpListDashboardBucketsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class SddpListDashboardBucketsResponseBodyItems(DaraModel):
    def __init__(
        self,
        count_details: str = None,
        id: str = None,
        last_finish_time: int = None,
        model_tags: List[main_models.SddpListDashboardBucketsResponseBodyItemsModelTags] = None,
        name: str = None,
        product_code: str = None,
        region_id: str = None,
        region_name: str = None,
        risk_level_id: int = None,
        sensitive_count: int = None,
        template_id: int = None,
        total_count: int = None,
    ):
        self.count_details = count_details
        self.id = id
        self.last_finish_time = last_finish_time
        self.model_tags = model_tags
        self.name = name
        self.product_code = product_code
        self.region_id = region_id
        self.region_name = region_name
        self.risk_level_id = risk_level_id
        self.sensitive_count = sensitive_count
        self.template_id = template_id
        self.total_count = total_count

    def validate(self):
        if self.model_tags:
            for v1 in self.model_tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count_details is not None:
            result['CountDetails'] = self.count_details

        if self.id is not None:
            result['Id'] = self.id

        if self.last_finish_time is not None:
            result['LastFinishTime'] = self.last_finish_time

        result['ModelTags'] = []
        if self.model_tags is not None:
            for k1 in self.model_tags:
                result['ModelTags'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.region_name is not None:
            result['RegionName'] = self.region_name

        if self.risk_level_id is not None:
            result['RiskLevelId'] = self.risk_level_id

        if self.sensitive_count is not None:
            result['SensitiveCount'] = self.sensitive_count

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CountDetails') is not None:
            self.count_details = m.get('CountDetails')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastFinishTime') is not None:
            self.last_finish_time = m.get('LastFinishTime')

        self.model_tags = []
        if m.get('ModelTags') is not None:
            for k1 in m.get('ModelTags'):
                temp_model = main_models.SddpListDashboardBucketsResponseBodyItemsModelTags()
                self.model_tags.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RegionName') is not None:
            self.region_name = m.get('RegionName')

        if m.get('RiskLevelId') is not None:
            self.risk_level_id = m.get('RiskLevelId')

        if m.get('SensitiveCount') is not None:
            self.sensitive_count = m.get('SensitiveCount')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class SddpListDashboardBucketsResponseBodyItemsModelTags(DaraModel):
    def __init__(
        self,
        id: int = None,
        name: str = None,
    ):
        self.id = id
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

