# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetInstanceInspectionsRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        engine: str = None,
        instance_area: str = None,
        page_no: str = None,
        page_size: str = None,
        resource_group_id: str = None,
        search_map: str = None,
        start_time: str = None,
    ):
        # The end time of the task. The value is a UNIX timestamp in milliseconds.
        # > The end time must be later than the start time.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The database engine. Valid values:
        # 
        # - **MySQL**
        # - **Redis**
        # - **PolarDB MySQL**
        # 
        # This parameter is required.
        self.engine = engine
        # The database service to which the instance belongs. Valid values:
        # 
        # * **RDS**: cloud instances.
        # * **ECS**: self-managed instances on ECS instances.
        # * **IDC**: self-managed instances in data centers.
        # 
        # > IDC refers to a user data center.
        # 
        # This parameter is required.
        self.instance_area = instance_area
        # The page number. The value must be an integer greater than 0 and less than or equal to the maximum value of the Integer data type. Default value: 1.
        # 
        # This parameter is required.
        self.page_no = page_no
        # The maximum number of entries per page. Default value: 10.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The filter conditions. You can filter data based on the following conditions:
        # 
        # - To filter by a single instance ID, use the following format: {"InstanceId":"Instance ID"}.
        # - To filter by multiple instance IDs, use the following format: {"InstanceIds":["Instance ID 1","Instance ID 2"]}. Separate multiple instance IDs with commas (,).
        # - To filter by the region where the instance is located, use the following format: {"region":"Region ID"}.
        self.search_map = search_map
        # The start time of the task. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.instance_area is not None:
            result['InstanceArea'] = self.instance_area

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.search_map is not None:
            result['SearchMap'] = self.search_map

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('InstanceArea') is not None:
            self.instance_area = m.get('InstanceArea')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SearchMap') is not None:
            self.search_map = m.get('SearchMap')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

