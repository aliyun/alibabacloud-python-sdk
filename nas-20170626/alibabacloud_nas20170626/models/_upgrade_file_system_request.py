# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpgradeFileSystemRequest(DaraModel):
    def __init__(
        self,
        capacity: int = None,
        client_token: str = None,
        dry_run: bool = None,
        file_system_id: str = None,
        read_cache_capacity: int = None,
    ):
        # The capacity of the file system after the expansion.
        # 
        # The new capacity must be greater than the original capacity of the file system. Unit: GiB.
        self.capacity = capacity
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, and you must make sure that the value is unique among different requests.
        # 
        # The client token can contain only ASCII characters and cannot exceed 64 characters in length. For more information, see [How to ensure idempotence](https://help.aliyun.com/document_detail/25693.html).
        # 
        # > If you do not specify this parameter, the system automatically uses the RequestId of the API request as the client token. The RequestId of each API request may be different.
        self.client_token = client_token
        # Specifies whether to perform a dry run on the request.
        # 
        # A dry run checks whether the parameters are valid and whether resources are available. The system does not actually perform the operation or generate fees.
        # 
        # Valid values:  
        # - true: performs a dry run. The system checks the required parameters, request format, service limits, and NAS resource availability. If the request fails the dry run, an error message is returned. If the request passes the dry run, the HTTP status code 200 is returned and the FileSystemId parameter is empty.  
        # - false (default): sends a normal request and directly creates the instance after the request passes the check.
        self.dry_run = dry_run
        # The ID of the file system.
        # 
        # - Extreme NAS: The ID must start with `extreme-`, such as extreme-0015\*\*\*\*.
        # - CPFS: The ID must start with `cpfs-`, such as cpfs-125487\*\*\*\*.
        # 
        # This parameter is required.
        self.file_system_id = file_system_id
        # The read cache capacity.
        self.read_cache_capacity = read_cache_capacity

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.capacity is not None:
            result['Capacity'] = self.capacity

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.read_cache_capacity is not None:
            result['ReadCacheCapacity'] = self.read_cache_capacity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Capacity') is not None:
            self.capacity = m.get('Capacity')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('ReadCacheCapacity') is not None:
            self.read_cache_capacity = m.get('ReadCacheCapacity')

        return self

