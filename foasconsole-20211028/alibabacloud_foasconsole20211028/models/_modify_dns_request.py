# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_foasconsole20211028 import models as main_models
from darabonba.model import DaraModel

class ModifyDnsRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        host_aliases: List[main_models.ModifyDnsRequestHostAliases] = None,
        instance_id: str = None,
        region_id: str = None,
    ):
        # The cluster ID.
        self.cluster_id = cluster_id
        # The list of mappings between hostnames and IP addresses.
        # 
        # This parameter is required.
        self.host_aliases = host_aliases
        # The workspace ID.
        self.instance_id = instance_id
        # The region ID of the workspace.
        self.region_id = region_id

    def validate(self):
        if self.host_aliases:
            for v1 in self.host_aliases:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        result['HostAliases'] = []
        if self.host_aliases is not None:
            for k1 in self.host_aliases:
                result['HostAliases'].append(k1.to_map() if k1 else None)

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        self.host_aliases = []
        if m.get('HostAliases') is not None:
            for k1 in m.get('HostAliases'):
                temp_model = main_models.ModifyDnsRequestHostAliases()
                self.host_aliases.append(temp_model.from_map(k1))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

class ModifyDnsRequestHostAliases(DaraModel):
    def __init__(
        self,
        host_names: List[str] = None,
        ip: str = None,
    ):
        # The list of hostnames mapped to the IP address.
        self.host_names = host_names
        # The IP address corresponding to the hostname.
        self.ip = ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.host_names is not None:
            result['HostNames'] = self.host_names

        if self.ip is not None:
            result['Ip'] = self.ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HostNames') is not None:
            self.host_names = m.get('HostNames')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        return self

