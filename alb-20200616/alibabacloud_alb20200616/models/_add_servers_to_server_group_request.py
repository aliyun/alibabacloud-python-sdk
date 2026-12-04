# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class AddServersToServerGroupRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        server_group_id: str = None,
        servers: List[main_models.AddServersToServerGroupRequestServers] = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must ensure that it is unique among different requests. The client token can contain only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** of each API request is unique.
        self.client_token = client_token
        # Specifies whether to only precheck the request. Valid values:
        # - **true**: sends a check request and does not add the backend servers to the server group. The system checks whether the required parameters are specified, the request format, and the service limits. If the request fails the check, the corresponding error is returned. If the request passes the check, the `DryRunOperation` error code is returned.
        # - **false** (default): sends a normal request. After the request passes the check, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the server group.
        # 
        # This parameter is required.
        self.server_group_id = server_group_id
        # The list of backend servers. You can add up to 200 servers in a single call.
        # 
        # This parameter is required.
        self.servers = servers

    def validate(self):
        if self.servers:
            for v1 in self.servers:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.server_group_id is not None:
            result['ServerGroupId'] = self.server_group_id

        result['Servers'] = []
        if self.servers is not None:
            for k1 in self.servers:
                result['Servers'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('ServerGroupId') is not None:
            self.server_group_id = m.get('ServerGroupId')

        self.servers = []
        if m.get('Servers') is not None:
            for k1 in m.get('Servers'):
                temp_model = main_models.AddServersToServerGroupRequestServers()
                self.servers.append(temp_model.from_map(k1))

        return self

class AddServersToServerGroupRequestServers(DaraModel):
    def __init__(
        self,
        description: str = None,
        port: int = None,
        remote_ip_enabled: bool = None,
        server_id: str = None,
        server_ip: str = None,
        server_type: str = None,
        weight: int = None,
    ):
        # The description of the backend server. The description must be 2 to 256 characters in length, and cannot start with http:// or https://.
        self.description = description
        # The port used by the backend server. Valid values: **1** to **65535**. You can add up to 200 servers in a single call.
        # 
        # > This parameter is required when **ServerType** is set to **Ecs**, **Eni**, **Eci**, or **Ip**. This parameter is not required when **ServerType** is set to **Fc**.
        self.port = port
        # Specifies whether to enable the remote IP address feature. You can add up to 200 servers in a single call. Valid values:
        # 
        # - **true**: enables the feature.
        # 
        # - **false**: disables the feature.
        # 
        # 
        # > This parameter takes effect only when **ServerType** is set to **Ip**.
        self.remote_ip_enabled = remote_ip_enabled
        # The ID of the backend server. You can add up to 200 servers in a single call.
        # 
        # - If the server group is of the **Instance** type, this parameter specifies the ID of an **Ecs**, **Eni**, or **Eci** resource.
        # 
        # - If the server group is of the **Ip** type, this parameter specifies an IP address.
        # 
        # - If the server group is of the **Fc** type, this parameter specifies the ARN of the Function Compute resource.
        self.server_id = server_id
        # The specified IP address. You can add up to 200 servers in a single call.
        # 
        # If **ServerType** is set to **Eni**, you can specify the primary or secondary private IP address of the ENI.
        # 
        # > This parameter is not required when **ServerType** is set to **Fc**.
        self.server_ip = server_ip
        # The backend server type. You can add up to 200 servers each time you invoke the operation. Valid values:
        # - **Ecs**: ECS instance.
        # - **Eni**: elastic network interfaces (ENIs) or network interface controller (NIC).
        # - **Eci**: Elastic Container Instance (ECI).
        # - **Ip**: IP address.
        # - **Fc**: Function Compute.
        # 
        # This parameter is required.
        self.server_type = server_type
        # The weight of the backend server. Valid values: **0** to **100**. Default value: **100**. If the weight is set to **0**, no requests are forwarded to the backend server. You can add up to 200 servers in a single call.
        # 
        # > This parameter is not required when **ServerType** is set to **Fc**.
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

        if self.remote_ip_enabled is not None:
            result['RemoteIpEnabled'] = self.remote_ip_enabled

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

        if m.get('RemoteIpEnabled') is not None:
            self.remote_ip_enabled = m.get('RemoteIpEnabled')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('ServerIp') is not None:
            self.server_ip = m.get('ServerIp')

        if m.get('ServerType') is not None:
            self.server_type = m.get('ServerType')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

