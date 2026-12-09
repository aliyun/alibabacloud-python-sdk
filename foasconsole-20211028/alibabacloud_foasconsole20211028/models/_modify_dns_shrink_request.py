# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDnsShrinkRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        host_aliases_shrink: str = None,
        instance_id: str = None,
        region_id: str = None,
    ):
        # The cluster ID.
        self.cluster_id = cluster_id
        # The list of mappings between hostnames and IP addresses.
        # 
        # This parameter is required.
        self.host_aliases_shrink = host_aliases_shrink
        # The workspace ID.
        self.instance_id = instance_id
        # The region ID of the workspace.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.host_aliases_shrink is not None:
            result['HostAliases'] = self.host_aliases_shrink

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('HostAliases') is not None:
            self.host_aliases_shrink = m.get('HostAliases')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

