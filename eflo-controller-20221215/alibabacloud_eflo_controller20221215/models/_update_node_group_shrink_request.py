# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateNodeGroupShrinkRequest(DaraModel):
    def __init__(
        self,
        file_system_mount_enabled: bool = None,
        image_id: str = None,
        key_pair_name: str = None,
        login_password: str = None,
        network_options_shrink: str = None,
        new_node_group_name: str = None,
        node_group_id: str = None,
        ram_role_name: str = None,
        system_disk_shrink: str = None,
        user_data: str = None,
    ):
        # Specifies whether file storage mounting is supported.
        self.file_system_mount_enabled = file_system_mount_enabled
        # The default image ID of the node group. If you do not specify this parameter, the image ID remains unchanged.
        self.image_id = image_id
        # The name of the key pair.
        self.key_pair_name = key_pair_name
        # The logon password for the machines in the node group.
        self.login_password = login_password
        # The network property settings.
        self.network_options_shrink = network_options_shrink
        # The name of the node group.
        self.new_node_group_name = new_node_group_name
        # The ID of the node group.
        self.node_group_id = node_group_id
        # The name of the RAM role for the node. You can call the ListRoles operation of RAM to query the RAM roles that you have created. The trusted entity of the role must be Lingjun Intelligent Computing.
        # <warning>Submitting an empty string "" clears the RAM role of the node group.</warning>
        self.ram_role_name = ram_role_name
        # The system cloud disk configuration.
        self.system_disk_shrink = system_disk_shrink
        # The custom executable shell script. The script must be Base64-encoded. The maximum size of the raw data is 16 KB.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_system_mount_enabled is not None:
            result['FileSystemMountEnabled'] = self.file_system_mount_enabled

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.key_pair_name is not None:
            result['KeyPairName'] = self.key_pair_name

        if self.login_password is not None:
            result['LoginPassword'] = self.login_password

        if self.network_options_shrink is not None:
            result['NetworkOptions'] = self.network_options_shrink

        if self.new_node_group_name is not None:
            result['NewNodeGroupName'] = self.new_node_group_name

        if self.node_group_id is not None:
            result['NodeGroupId'] = self.node_group_id

        if self.ram_role_name is not None:
            result['RamRoleName'] = self.ram_role_name

        if self.system_disk_shrink is not None:
            result['SystemDisk'] = self.system_disk_shrink

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemMountEnabled') is not None:
            self.file_system_mount_enabled = m.get('FileSystemMountEnabled')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('KeyPairName') is not None:
            self.key_pair_name = m.get('KeyPairName')

        if m.get('LoginPassword') is not None:
            self.login_password = m.get('LoginPassword')

        if m.get('NetworkOptions') is not None:
            self.network_options_shrink = m.get('NetworkOptions')

        if m.get('NewNodeGroupName') is not None:
            self.new_node_group_name = m.get('NewNodeGroupName')

        if m.get('NodeGroupId') is not None:
            self.node_group_id = m.get('NodeGroupId')

        if m.get('RamRoleName') is not None:
            self.ram_role_name = m.get('RamRoleName')

        if m.get('SystemDisk') is not None:
            self.system_disk_shrink = m.get('SystemDisk')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

