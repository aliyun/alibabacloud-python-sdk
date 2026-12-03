# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListWorkspacesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListWorkspacesResponseBodyData = None,
        request_id: str = None,
    ):
        # 本次操作返回的业务数据，字段含义见下级参数。
        # 
        # This parameter is required.
        self.data = data
        # 请求的唯一标识，可用于定位本次调用。
        # 
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListWorkspacesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListWorkspacesResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[main_models.ListWorkspacesResponseBodyDataItems] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # 是否还有下一页。为 true 时使用返回的 NextToken 继续查询。
        # 
        # This parameter is required.
        self.has_more = has_more
        # 本页查询返回的记录列表。
        # 
        # This parameter is required.
        self.items = items
        # 单页最多返回的记录数。
        # 
        # This parameter is required.
        self.max_results = max_results
        # 分页令牌。继续查询时沿用上一页返回的值，并保持筛选条件一致。
        self.next_token = next_token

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
        if self.has_more is not None:
            result['HasMore'] = self.has_more

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListWorkspacesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListWorkspacesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        customer_vpc_id: str = None,
        customer_vpc_region: str = None,
        description: str = None,
        name: str = None,
        region_id: str = None,
        workspace_id: str = None,
    ):
        # 客户VPC ID。
        self.customer_vpc_id = customer_vpc_id
        # 客户VPC地域。
        self.customer_vpc_region = customer_vpc_region
        # 对该条目内容或用途的说明。
        self.description = description
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 地域 ID。
        # 
        # This parameter is required.
        self.region_id = region_id
        # 工作空间的唯一标识，可用于查询该空间下的测试资源。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_vpc_id is not None:
            result['CustomerVpcId'] = self.customer_vpc_id

        if self.customer_vpc_region is not None:
            result['CustomerVpcRegion'] = self.customer_vpc_region

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerVpcId') is not None:
            self.customer_vpc_id = m.get('CustomerVpcId')

        if m.get('CustomerVpcRegion') is not None:
            self.customer_vpc_region = m.get('CustomerVpcRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

