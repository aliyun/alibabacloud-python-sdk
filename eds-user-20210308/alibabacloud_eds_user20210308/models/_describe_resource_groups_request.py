# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeResourceGroupsRequest(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        aliyun_resource_group_ids: List[str] = None,
        business_channel: str = None,
        need_contain_resource_group_with_office_site: int = None,
        page_number: int = None,
        page_size: int = None,
        platform: str = None,
        resource_classification: str = None,
        resource_group_ids: List[str] = None,
        resource_group_name: str = None,
    ):
        # The agent subtype of the DesktopAgent resource group. Valid values: JVSClaw and HermesAgent.
        self.agent_type = agent_type
        # The cloud platform resource group IDs.
        self.aliyun_resource_group_ids = aliyun_resource_group_ids
        # The channel tag.
        self.business_channel = business_channel
        # > This parameter is not available for public use.
        self.need_contain_resource_group_with_office_site = need_contain_resource_group_with_office_site
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # > Fixed value: AliyunConsole.
        # > - For Wuying Workspace Enterprise Edition, always pass AliyunConsole. Other platforms are not currently available for public use.
        self.platform = platform
        # The resource classification in the resource group.
        self.resource_classification = resource_classification
        # The list of resource group IDs.
        self.resource_group_ids = resource_group_ids
        # The name of the resource group.
        self.resource_group_name = resource_group_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_type is not None:
            result['AgentType'] = self.agent_type

        if self.aliyun_resource_group_ids is not None:
            result['AliyunResourceGroupIds'] = self.aliyun_resource_group_ids

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.need_contain_resource_group_with_office_site is not None:
            result['NeedContainResourceGroupWithOfficeSite'] = self.need_contain_resource_group_with_office_site

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.resource_classification is not None:
            result['ResourceClassification'] = self.resource_classification

        if self.resource_group_ids is not None:
            result['ResourceGroupIds'] = self.resource_group_ids

        if self.resource_group_name is not None:
            result['ResourceGroupName'] = self.resource_group_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentType') is not None:
            self.agent_type = m.get('AgentType')

        if m.get('AliyunResourceGroupIds') is not None:
            self.aliyun_resource_group_ids = m.get('AliyunResourceGroupIds')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('NeedContainResourceGroupWithOfficeSite') is not None:
            self.need_contain_resource_group_with_office_site = m.get('NeedContainResourceGroupWithOfficeSite')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('ResourceClassification') is not None:
            self.resource_classification = m.get('ResourceClassification')

        if m.get('ResourceGroupIds') is not None:
            self.resource_group_ids = m.get('ResourceGroupIds')

        if m.get('ResourceGroupName') is not None:
            self.resource_group_name = m.get('ResourceGroupName')

        return self

