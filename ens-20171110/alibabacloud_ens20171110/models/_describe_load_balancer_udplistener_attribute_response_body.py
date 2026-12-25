# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeLoadBalancerUDPListenerAttributeResponseBody(DaraModel):
    def __init__(
        self,
        acl_ids: List[str] = None,
        acl_op_status: str = None,
        acl_status: str = None,
        acl_type: str = None,
        backend_server_port: int = None,
        bandwidth: int = None,
        description: str = None,
        eip_transmit: str = None,
        established_timeout: int = None,
        health_check: str = None,
        health_check_connect_port: int = None,
        health_check_connect_timeout: int = None,
        health_check_exp: str = None,
        health_check_interval: int = None,
        health_check_req: str = None,
        healthy_threshold: int = None,
        listener_port: int = None,
        request_id: str = None,
        scheduler: str = None,
        status: str = None,
        unhealthy_threshold: int = None,
    ):
        # The list of access control policy group IDs associated with the listener. Each element is a policy group ID that starts with `lbacl-`.
        self.acl_ids = acl_ids
        # The synchronization status of the ACL entries associated with the listener. `success`: synchronized. `pending`: pending synchronization. `failed`: synchronization failed. This field does not indicate the result of starting or stopping the listener, or enabling or disabling access control.
        self.acl_op_status = acl_op_status
        # Specifies whether access control is enabled for the listener. `on`: enabled. `off`: disabled.
        self.acl_status = acl_status
        # The access control type. `white`: whitelist, which allows only access from sources that match the ACL entries. `black`: blacklist, which denies access from sources that match the ACL entries. This parameter is empty if access control is not configured.
        self.acl_type = acl_type
        # The port used by the backend server of the load balancing instance. Valid values: **1** to **65535**.
        self.backend_server_port = backend_server_port
        # The peak bandwidth of the load balancing instance. Default value: -1, which indicates that no bandwidth limit is applied.
        self.bandwidth = bandwidth
        # The name of the listener.
        self.description = description
        # Specifies whether to enable EIP pass-through. Valid values:
        # 
        # - **on**: enabled.
        # - **off** (default): disabled.
        self.eip_transmit = eip_transmit
        # The connection timeout period. Valid values: **10** to **900**. Unit: seconds.
        self.established_timeout = established_timeout
        # Specifies whether to enable the health check. Valid values:
        # 
        # - **on**: enabled.
        # - **off**: disabled.
        self.health_check = health_check
        # The port used for health checks. Valid values: **1** to **65535**. If this parameter is not specified in Settings, the backend service port (BackendServerPort) is used.
        self.health_check_connect_port = health_check_connect_port
        # The timeout period for a health check response. If a backend server does not respond within the specified timeout period, the health check fails.
        # - Default value: 5.
        # - Valid values: **1** to **300**.
        # - Unit: seconds.
        # > - This parameter takes effect only when HealthCheck is set to on.
        # > - If the value of HealthCheckConnectTimeout is less than the value of HealthCheckInterval, HealthCheckConnectTimeout is ignored and the timeout period is the value of HealthCheckInterval.
        self.health_check_connect_timeout = health_check_connect_timeout
        # The response string for UDP listener health checks. The string can contain only letters and digits, and can be up to 64 characters in length.
        self.health_check_exp = health_check_exp
        # The interval between two consecutive health checks. Valid values: **1** to **50**. Unit: seconds.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.health_check_interval = health_check_interval
        # The request string for UDP listener health checks. The string can contain only letters and digits, and can be up to 64 characters in length.
        self.health_check_req = health_check_req
        # The number of consecutive successful health checks that must occur before the health check status of a backend server changes from fail to success. Valid values: **2** to **10**.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.healthy_threshold = healthy_threshold
        # The listener port.
        self.listener_port = listener_port
        # The request ID.
        self.request_id = request_id
        # The scheduling algorithm. Valid values:
        # - **wrr**: Backend servers with higher weights receive more requests.
        # - **wlc**: Requests are distributed based on the weights and actual loads (connections) of backend servers. If the weights are the same, backend servers with fewer connections receive more requests.
        # - **rr**: Requests are evenly and sequentially distributed to backend servers.
        # - **sch**: Consistent hashing based on source IP addresses. Requests from the same source IP address are distributed to the same backend server.
        # - **tch**: Consistent hashing based on a 4-tuple (source IP address, destination IP address, source port, and destination port). Requests from the same stream are distributed to the same backend server.
        # - **qch**: Consistent hashing based on QUIC connection IDs. Requests with the same QUIC connection ID are distributed to the same backend server.
        # - **iqch**: Consistent hashing based on specific three bytes of the iQUIC connection ID. Requests with the same second to fourth bytes are distributed to the same backend server.
        self.scheduler = scheduler
        # The status of the listener. Valid values:
        # 
        # - **Running**: The listener is running.
        # - **Stopped**: The listener is stopped.
        # - **Starting**: The listener is starting.
        # - **Configuring**: The listener is being configured.
        # - **Stopping**: The listener is being stopped.
        self.status = status
        # The number of consecutive failed health checks that must occur before the health check status of a backend server changes from success to fail. Valid values: **2** to **10**.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.unhealthy_threshold = unhealthy_threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_ids is not None:
            result['AclIds'] = self.acl_ids

        if self.acl_op_status is not None:
            result['AclOpStatus'] = self.acl_op_status

        if self.acl_status is not None:
            result['AclStatus'] = self.acl_status

        if self.acl_type is not None:
            result['AclType'] = self.acl_type

        if self.backend_server_port is not None:
            result['BackendServerPort'] = self.backend_server_port

        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.description is not None:
            result['Description'] = self.description

        if self.eip_transmit is not None:
            result['EipTransmit'] = self.eip_transmit

        if self.established_timeout is not None:
            result['EstablishedTimeout'] = self.established_timeout

        if self.health_check is not None:
            result['HealthCheck'] = self.health_check

        if self.health_check_connect_port is not None:
            result['HealthCheckConnectPort'] = self.health_check_connect_port

        if self.health_check_connect_timeout is not None:
            result['HealthCheckConnectTimeout'] = self.health_check_connect_timeout

        if self.health_check_exp is not None:
            result['HealthCheckExp'] = self.health_check_exp

        if self.health_check_interval is not None:
            result['HealthCheckInterval'] = self.health_check_interval

        if self.health_check_req is not None:
            result['HealthCheckReq'] = self.health_check_req

        if self.healthy_threshold is not None:
            result['HealthyThreshold'] = self.healthy_threshold

        if self.listener_port is not None:
            result['ListenerPort'] = self.listener_port

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler

        if self.status is not None:
            result['Status'] = self.status

        if self.unhealthy_threshold is not None:
            result['UnhealthyThreshold'] = self.unhealthy_threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AclIds') is not None:
            self.acl_ids = m.get('AclIds')

        if m.get('AclOpStatus') is not None:
            self.acl_op_status = m.get('AclOpStatus')

        if m.get('AclStatus') is not None:
            self.acl_status = m.get('AclStatus')

        if m.get('AclType') is not None:
            self.acl_type = m.get('AclType')

        if m.get('BackendServerPort') is not None:
            self.backend_server_port = m.get('BackendServerPort')

        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EipTransmit') is not None:
            self.eip_transmit = m.get('EipTransmit')

        if m.get('EstablishedTimeout') is not None:
            self.established_timeout = m.get('EstablishedTimeout')

        if m.get('HealthCheck') is not None:
            self.health_check = m.get('HealthCheck')

        if m.get('HealthCheckConnectPort') is not None:
            self.health_check_connect_port = m.get('HealthCheckConnectPort')

        if m.get('HealthCheckConnectTimeout') is not None:
            self.health_check_connect_timeout = m.get('HealthCheckConnectTimeout')

        if m.get('HealthCheckExp') is not None:
            self.health_check_exp = m.get('HealthCheckExp')

        if m.get('HealthCheckInterval') is not None:
            self.health_check_interval = m.get('HealthCheckInterval')

        if m.get('HealthCheckReq') is not None:
            self.health_check_req = m.get('HealthCheckReq')

        if m.get('HealthyThreshold') is not None:
            self.healthy_threshold = m.get('HealthyThreshold')

        if m.get('ListenerPort') is not None:
            self.listener_port = m.get('ListenerPort')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Scheduler') is not None:
            self.scheduler = m.get('Scheduler')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UnhealthyThreshold') is not None:
            self.unhealthy_threshold = m.get('UnhealthyThreshold')

        return self

