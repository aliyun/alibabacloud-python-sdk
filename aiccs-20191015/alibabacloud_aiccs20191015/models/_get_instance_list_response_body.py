# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiccs20191015 import models as main_models
from darabonba.model import DaraModel

class GetInstanceListResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        commodity_instances: List[main_models.GetInstanceListResponseBodyCommodityInstances] = None,
        http_status_code: int = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The status code. A value of 200 indicates that the request is successful.
        self.code = code
        # The commodity instances.
        self.commodity_instances = commodity_instances
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The status code description.
        self.message = message
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # Indicates whether the API operation is successful.
        self.success = success
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.commodity_instances:
            for v1 in self.commodity_instances:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['CommodityInstances'] = []
        if self.commodity_instances is not None:
            for k1 in self.commodity_instances:
                result['CommodityInstances'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.commodity_instances = []
        if m.get('CommodityInstances') is not None:
            for k1 in m.get('CommodityInstances'):
                temp_model = main_models.GetInstanceListResponseBodyCommodityInstances()
                self.commodity_instances.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class GetInstanceListResponseBodyCommodityInstances(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        name: str = None,
    ):
        # The instance ID.
        self.instance_id = instance_id
        # The instance name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

