# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeRiskCheckResultRequest(DaraModel):
    def __init__(
        self,
        asset_type: str = None,
        current_page: int = None,
        group_id: int = None,
        item_ids: List[str] = None,
        lang: str = None,
        name: str = None,
        page_size: int = None,
        query_flag: str = None,
        resource_owner_id: int = None,
        risk_level: str = None,
        source_ip: str = None,
        status: str = None,
    ):
        # Specifies the type of the Alibaba Cloud service to query. For more information about the risk check items corresponding to each service type, see the risk check item table after the response parameters in this topic.
        self.asset_type = asset_type
        # Specifies the page number of the returned page. Default value: **1**.
        self.current_page = current_page
        # Specifies the type of the check item to query. Valid values:
        # - **1**: Identity authentication and permissions
        # - **2**: Network access control
        # - **3**: Log audit
        # - **4**: Data security
        # - **5**: Monitoring and alerting
        # - **6**: Basic security protection
        # 
        # > If you do not specify the check item type, all check item types are queried by default.
        self.group_id = group_id
        # The IDs of the check items. For more information about the risk check items corresponding to the IDs, see the risk check item table after the response parameters in this topic.
        self.item_ids = item_ids
        # Specifies the language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The name of the check item. For more information about the check item names and the corresponding risk check items, see the risk check item table after the response parameters in this topic.
        self.name = name
        # The number of check results to display on each page during a paged query. Default value: **20**, which indicates that 20 check results are displayed on each page.
        self.page_size = page_size
        # Specifies the enabling status of the check item. Valid values:
        # 
        # - **enabled**: Enabled
        # - **disabled**: Disabled
        self.query_flag = query_flag
        self.resource_owner_id = resource_owner_id
        # Specifies the risk level of the check item to query. Valid values:
        # 
        # - **high**: High
        # - **medium**: Medium
        # - **low**: Low
        self.risk_level = risk_level
        # The IP address of the access source.
        self.source_ip = source_ip
        # Specifies the status of the check result. Valid values:
        # - **pass**: Passed  
        # - **failed**: Failed 
        # - **running**: Running  
        # - **waiting**: Waiting 
        # - **ignored**: Ignored  
        # - **falsePositive**: Marked as false positive
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.item_ids is not None:
            result['ItemIds'] = self.item_ids

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.name is not None:
            result['Name'] = self.name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.query_flag is not None:
            result['QueryFlag'] = self.query_flag

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('ItemIds') is not None:
            self.item_ids = m.get('ItemIds')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('QueryFlag') is not None:
            self.query_flag = m.get('QueryFlag')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

