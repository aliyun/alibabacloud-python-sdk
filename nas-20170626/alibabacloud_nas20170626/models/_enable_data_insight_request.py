# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EnableDataInsightRequest(DaraModel):
    def __init__(
        self,
        file_system_id: str = None,
    ):
        # The ID of the file system. The ID must start with `bmcpfs-`, such as bmcpfs-125487****. You can obtain the ID by purchasing a file system through the NAS console or by calling the [DescribeFileSystems](https://www.alibabacloud.com/help/en/nas/developer-reference/api-nas-2017-06-26-describefilesystems) operation and setting FileSystemType to bmcpfs.
        # 
        # > This feature is supported only by CPFS for Lingjun file systems.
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
        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        return self

