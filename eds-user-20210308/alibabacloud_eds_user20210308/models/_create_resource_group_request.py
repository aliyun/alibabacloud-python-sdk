# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateResourceGroupRequest(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        business_channel: str = None,
        enable_aliyun_resource_group: bool = None,
        is_resource_group_with_office_site: int = None,
        platform: str = None,
        resource_classification: str = None,
        resource_group_description: str = None,
        resource_group_name: str = None,
    ):
        # The agent subtype of the DesktopAgent resource group. Valid values: JVSClaw and HermesAgent.
        self.agent_type = agent_type
        # The channel.
        self.business_channel = business_channel
        # Specifies whether to create an Alibaba Cloud resource group at the same time. This is supported only for resource groups in the Default category.
        self.enable_aliyun_resource_group = enable_aliyun_resource_group
        # > This parameter is not publicly available.
        self.is_resource_group_with_office_site = is_resource_group_with_office_site
        # For Elastic Desktop Service Enterprise Edition, set the value to `AliyunConsole`. Other platforms are not supported.
        self.platform = platform
        # The category of the resource.
        self.resource_classification = resource_classification
        # The description of the resource group. This parameter is optional. The description can be up to 500 characters in length and is saved as the original value.
        self.resource_group_description = resource_group_description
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

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.enable_aliyun_resource_group is not None:
            result['EnableAliyunResourceGroup'] = self.enable_aliyun_resource_group

        if self.is_resource_group_with_office_site is not None:
            result['IsResourceGroupWithOfficeSite'] = self.is_resource_group_with_office_site

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.resource_classification is not None:
            result['ResourceClassification'] = self.resource_classification

        if self.resource_group_description is not None:
            result['ResourceGroupDescription'] = self.resource_group_description

        if self.resource_group_name is not None:
            result['ResourceGroupName'] = self.resource_group_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentType') is not None:
            self.agent_type = m.get('AgentType')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('EnableAliyunResourceGroup') is not None:
            self.enable_aliyun_resource_group = m.get('EnableAliyunResourceGroup')

        if m.get('IsResourceGroupWithOfficeSite') is not None:
            self.is_resource_group_with_office_site = m.get('IsResourceGroupWithOfficeSite')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('ResourceClassification') is not None:
            self.resource_classification = m.get('ResourceClassification')

        if m.get('ResourceGroupDescription') is not None:
            self.resource_group_description = m.get('ResourceGroupDescription')

        if m.get('ResourceGroupName') is not None:
            self.resource_group_name = m.get('ResourceGroupName')

        return self

