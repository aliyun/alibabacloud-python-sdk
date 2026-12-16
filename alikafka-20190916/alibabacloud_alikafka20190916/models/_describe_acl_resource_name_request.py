# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAclResourceNameRequest(DaraModel):
    def __init__(
        self,
        acl_resource_pattern_type: str = None,
        acl_resource_type: str = None,
        instance_id: str = None,
        region_id: str = None,
    ):
        # The matching pattern. Valid values:
        # 
        # - LITERAL: Exact match.
        # 
        # - PREFIXED: Prefix match.
        # 
        # This parameter is required.
        self.acl_resource_pattern_type = acl_resource_pattern_type
        # The resource type. Valid values:
        # 
        # - **Topic**: Message topic.
        # 
        # - **Group**: Consumer group.
        # 
        # - **Cluster**: Instance.
        # - **TransactionalId**: Transaction ID.
        # 
        # This parameter is required.
        self.acl_resource_type = acl_resource_type
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_resource_pattern_type is not None:
            result['AclResourcePatternType'] = self.acl_resource_pattern_type

        if self.acl_resource_type is not None:
            result['AclResourceType'] = self.acl_resource_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AclResourcePatternType') is not None:
            self.acl_resource_pattern_type = m.get('AclResourcePatternType')

        if m.get('AclResourceType') is not None:
            self.acl_resource_type = m.get('AclResourceType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

