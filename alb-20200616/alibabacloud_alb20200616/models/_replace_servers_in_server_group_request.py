# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class ReplaceServersInServerGroupRequest(DaraModel):
    def __init__(
        self,
        added_servers: List[main_models.ReplaceServersInServerGroupRequestAddedServers] = None,
        client_token: str = None,
        dry_run: bool = None,
        removed_servers: List[main_models.ReplaceServersInServerGroupRequestRemovedServers] = None,
        server_group_id: str = None,
    ):
        # The list of backend servers to add. You can specify up to 200 servers in a single request.
        # 
        # This parameter is required.
        self.added_servers = added_servers
        # The client token that is used to ensure the idempotence of the request.
        # 
        # Generate a parameter value from your client to ensure uniqueness across different requests. ClientToken supports only ASCII characters.
        # 
        # > If you do not specify this parameter, the system uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** may differ for each API request.
        self.client_token = client_token
        # Specifies whether to perform a dry run. Valid values:
        # 
        # - **true**: performs a dry run without replacing backend servers in the server group. The system checks the required parameters, request syntax, and business limitations. If the check fails, the corresponding error is returned. If the check succeeds, the error code `DryRunOperation` is returned.
        # - **false** (default): performs a dry run and sends the request. If the check succeeds, an `HTTP 2xx` status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The backend servers to remove.
        # 
        # This parameter is required.
        self.removed_servers = removed_servers
        # The server group ID.
        # 
        # >Server groups of the Function Compute type do not support replacing backend servers.
        # 
        # This parameter is required.
        self.server_group_id = server_group_id

    def validate(self):
        if self.added_servers:
            for v1 in self.added_servers:
                 if v1:
                    v1.validate()
        if self.removed_servers:
            for v1 in self.removed_servers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AddedServers'] = []
        if self.added_servers is not None:
            for k1 in self.added_servers:
                result['AddedServers'].append(k1.to_map() if k1 else None)

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        result['RemovedServers'] = []
        if self.removed_servers is not None:
            for k1 in self.removed_servers:
                result['RemovedServers'].append(k1.to_map() if k1 else None)

        if self.server_group_id is not None:
            result['ServerGroupId'] = self.server_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.added_servers = []
        if m.get('AddedServers') is not None:
            for k1 in m.get('AddedServers'):
                temp_model = main_models.ReplaceServersInServerGroupRequestAddedServers()
                self.added_servers.append(temp_model.from_map(k1))

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        self.removed_servers = []
        if m.get('RemovedServers') is not None:
            for k1 in m.get('RemovedServers'):
                temp_model = main_models.ReplaceServersInServerGroupRequestRemovedServers()
                self.removed_servers.append(temp_model.from_map(k1))

        if m.get('ServerGroupId') is not None:
            self.server_group_id = m.get('ServerGroupId')

        return self

class ReplaceServersInServerGroupRequestRemovedServers(DaraModel):
    def __init__(
        self,
        port: int = None,
        server_id: str = None,
        server_ip: str = None,
        server_type: str = None,
    ):
        # The port used by the backend server. Valid values: **1** to **65535**. You can specify up to 200 servers in a single request.
        self.port = port
        # The backend server ID. You can specify up to 200 servers in a single request.
        # 
        # - If the server group type is **Instance**, set this parameter to the ID of an **Ecs**, **Eni**, or **Eci** resource.
        # 
        # - If the server group type is **Ip**, set this parameter to an IP address.
        # 
        # >Server groups of the Function Compute type do not support replacing backend servers. You can call [ListServerGroups](https://help.aliyun.com/document_detail/213627.html) to query the server group type.
        # 
        # This parameter is required.
        self.server_id = server_id
        # The IP address.
        # 
        # If **ServerType** is set to **Eni**, you can specify the primary private IP address or a secondary private IP address of the ENI.
        self.server_ip = server_ip
        # The backend server type. You can specify up to 200 servers in a single call. Valid values:
        # 
        # - **Ecs**: ECS instance.
        # - **Eni**: ENI network interface controller (NIC) instance.
        # - **Eci**: ECI elastic container.
        # - **Ip**: IP address.
        self.server_type = server_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.port is not None:
            result['Port'] = self.port

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.server_ip is not None:
            result['ServerIp'] = self.server_ip

        if self.server_type is not None:
            result['ServerType'] = self.server_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('ServerIp') is not None:
            self.server_ip = m.get('ServerIp')

        if m.get('ServerType') is not None:
            self.server_type = m.get('ServerType')

        return self

class ReplaceServersInServerGroupRequestAddedServers(DaraModel):
    def __init__(
        self,
        description: str = None,
        port: int = None,
        server_id: str = None,
        server_ip: str = None,
        server_type: str = None,
        weight: int = None,
    ):
        # The description of the backend server. The description must be 2 to 256 characters in length and cannot start with http:// or https://.
        self.description = description
        # The port used by the backend server group. Valid values: **1** to **65535**. You can specify up to 200 servers in a single request.
        self.port = port
        # The backend server ID. You can specify up to 200 servers in a single request.
        # 
        # - If the server group type is **Instance**, set this parameter to the ID of an **Ecs**, **Eni**, or **Eci** resource.
        # 
        # - If the server group type is **Ip**, set this parameter to an IP address.
        # 
        # >Server groups of the Function Compute type do not support replacing backend servers. You can call [ListServerGroups](https://help.aliyun.com/document_detail/213627.html) to query the server group type.
        self.server_id = server_id
        # The IP address.
        # 
        # If **ServerType** is set to **Eni**, you can specify the primary private IP address or a secondary private IP address of the ENI.
        self.server_ip = server_ip
        # The backend server type. You can specify up to 200 servers in a single call. Valid values:
        # - **Ecs**: ECS instance.
        # - **Eni**: ENI network interface controller (NIC) instance.
        # - **Eci**: ECI elastic container.
        # - **Ip**: IP address.
        # - **Fc**: Function Compute.
        self.server_type = server_type
        # The weight of the backend server. You can specify up to 200 servers in a single request.
        # 
        # Valid values: **0** to **100**. Default value: **100**. If the weight is set to **0**, no requests are forwarded to the backend server.
        self.weight = weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.port is not None:
            result['Port'] = self.port

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.server_ip is not None:
            result['ServerIp'] = self.server_ip

        if self.server_type is not None:
            result['ServerType'] = self.server_type

        if self.weight is not None:
            result['Weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('ServerIp') is not None:
            self.server_ip = m.get('ServerIp')

        if m.get('ServerType') is not None:
            self.server_type = m.get('ServerType')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

