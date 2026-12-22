# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyLogRetrievalStatusRequest(DaraModel):
    def __init__(
        self,
        domain: str = None,
        enabled: int = None,
        instance_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The name of the added domain name.
        # 
        # > You can call the [DescribeDomainNames](https://help.aliyun.com/document_detail/86373.html) operation to query all added domain names.
        # 
        # This parameter is required.
        self.domain = domain
        # Specifies whether to enable the log search feature. Valid values:
        # 
        # - **0**: disables the feature.
        # 
        # - **1**: enables the feature.
        # 
        # > WAF records access request logs for a domain name only after the log search feature is enabled for the domain name. If you disable the log search feature, access request logs during the disabled period are not recorded. Even if you re-enable the log search feature, you cannot query the access request logs generated during the disabled period.
        # 
        # This parameter is required.
        self.enabled = enabled
        # Instance ID of the WAF instance.
        # 
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query instance ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides.
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management.
        # 
        # If you do not specify this parameter, the default resource group is used.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

