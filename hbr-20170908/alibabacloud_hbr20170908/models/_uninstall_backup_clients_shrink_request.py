# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UninstallBackupClientsShrinkRequest(DaraModel):
    def __init__(
        self,
        client_ids_shrink: str = None,
        cross_account_role_name: str = None,
        cross_account_type: str = None,
        cross_account_user_id: int = None,
        instance_ids_shrink: str = None,
    ):
        # The list of backup client IDs. The total number of client IDs and ECS instance IDs cannot exceed 20. Otherwise, an error is reported. The actual data type of this parameter is a list of strings. Pass the value in JSON array format, such as ["c-xxx1","c-xxx2"]. If you pass the value in object format, a BadRequest error is returned.
        self.client_ids_shrink = client_ids_shrink
        # The name of the RAM role created in the source account for cross-account backup.
        self.cross_account_role_name = cross_account_role_name
        # The cross-account backup type. Valid values: 
        # - SELF_ACCOUNT: current account backup
        # - CROSS_ACCOUNT: cross-account backup
        self.cross_account_type = cross_account_type
        # The ID of the source account used for cross-account backup.
        self.cross_account_user_id = cross_account_user_id
        # The list of ECS instance IDs. The total number of ECS instance IDs and backup client IDs cannot exceed 20. Otherwise, an error is reported. The actual data type of this parameter is a list of strings. Pass the value in JSON array format, such as ["i-xxx1","i-xxx2"]. If you pass the value in object format, a BadRequest error is returned.
        self.instance_ids_shrink = instance_ids_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_ids_shrink is not None:
            result['ClientIds'] = self.client_ids_shrink

        if self.cross_account_role_name is not None:
            result['CrossAccountRoleName'] = self.cross_account_role_name

        if self.cross_account_type is not None:
            result['CrossAccountType'] = self.cross_account_type

        if self.cross_account_user_id is not None:
            result['CrossAccountUserId'] = self.cross_account_user_id

        if self.instance_ids_shrink is not None:
            result['InstanceIds'] = self.instance_ids_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientIds') is not None:
            self.client_ids_shrink = m.get('ClientIds')

        if m.get('CrossAccountRoleName') is not None:
            self.cross_account_role_name = m.get('CrossAccountRoleName')

        if m.get('CrossAccountType') is not None:
            self.cross_account_type = m.get('CrossAccountType')

        if m.get('CrossAccountUserId') is not None:
            self.cross_account_user_id = m.get('CrossAccountUserId')

        if m.get('InstanceIds') is not None:
            self.instance_ids_shrink = m.get('InstanceIds')

        return self

