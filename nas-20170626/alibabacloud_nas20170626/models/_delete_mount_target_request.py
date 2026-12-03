# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteMountTargetRequest(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        file_system_id: str = None,
        mount_target_domain: str = None,
    ):
        # Specifies whether to perform a dry run on the request.
        self.dry_run = dry_run
        # The ID of the file system.
        # - General-purpose NAS: 31a8e4\*\*\*\*.
        # 
        # - Extreme NAS: must start with `extreme-`, such as extreme-0015\*\*\*\*.
        # 
        # - CPFS: must start with `cpfs-`, such as cpfs-125487\*\*\*\*.
        # 
        # This parameter is required.
        self.file_system_id = file_system_id
        # The mount target.
        # 
        # This parameter is required.
        self.mount_target_domain = mount_target_domain

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.mount_target_domain is not None:
            result['MountTargetDomain'] = self.mount_target_domain

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('MountTargetDomain') is not None:
            self.mount_target_domain = m.get('MountTargetDomain')

        return self

