# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyAccessPointRequest(DaraModel):
    def __init__(
        self,
        access_group: str = None,
        access_point_id: str = None,
        access_point_name: str = None,
        enabled_ram: bool = None,
        file_system_id: str = None,
    ):
        # The name of the permission group.
        # 
        # This parameter is required when the target file system is a General-purpose NAS file system.
        # 
        # Default permission group: DEFAULT_VPC_GROUP_NAME (the default permission group for VPCs).
        # > Not supported by Agentic file systems.
        self.access_group = access_group
        # The access point ID.
        # 
        # This parameter is required.
        self.access_point_id = access_point_id
        # The access point name.
        self.access_point_name = access_point_name
        # Specifies whether to enable the RAM policy. Valid values:
        # 
        # - true: Enabled.
        # - false: Disabled. This is the default value.
        # 
        # > After you enable the RAM policy for the access point, all Resource Access Management (RAM) users are denied from using the access point to mount and access data by default. You must grant authorization to the accounts to enable the corresponding access permissions, and mount the file system through the access point. If this feature is disabled, the access point allows anonymous mounting.
        # 
        # > Not supported by Agentic file systems.
        self.enabled_ram = enabled_ram
        # The file system ID.
        # 
        # This parameter is required.
        self.file_system_id = file_system_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_group is not None:
            result['AccessGroup'] = self.access_group

        if self.access_point_id is not None:
            result['AccessPointId'] = self.access_point_id

        if self.access_point_name is not None:
            result['AccessPointName'] = self.access_point_name

        if self.enabled_ram is not None:
            result['EnabledRam'] = self.enabled_ram

        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessGroup') is not None:
            self.access_group = m.get('AccessGroup')

        if m.get('AccessPointId') is not None:
            self.access_point_id = m.get('AccessPointId')

        if m.get('AccessPointName') is not None:
            self.access_point_name = m.get('AccessPointName')

        if m.get('EnabledRam') is not None:
            self.enabled_ram = m.get('EnabledRam')

        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        return self

