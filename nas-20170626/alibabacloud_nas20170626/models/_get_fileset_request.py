# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFilesetRequest(DaraModel):
    def __init__(
        self,
        file_system_id: str = None,
        fset_id: str = None,
    ):
        # The ID of the file system.
        # 
        # - CPFS: The ID must start with `cpfs-`, such as cpfs-125487\*\*\*\*.
        # 
        # - CPFS for Lingjun: The ID must start with `bmcpfs-`, such as bmcpfs-0015\*\*\*\*.
        # 
        # This parameter is required.
        self.file_system_id = file_system_id
        # The ID of the Fileset.
        # > This parameter is required when the file system type is CPFS.
        # 
        # This parameter is required.
        self.fset_id = fset_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.fset_id is not None:
            result['FsetId'] = self.fset_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('FsetId') is not None:
            self.fset_id = m.get('FsetId')

        return self

