# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class ListServerGroupsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        server_groups: List[main_models.ListServerGroupsResponseBodyServerGroups] = None,
        total_count: int = None,
    ):
        # The number of entries returned per request in a paginated query.
        self.max_results = max_results
        # The token used to retrieve the next page of results. Valid values:
        # - If **NextToken** is empty, no more results are available.
        # - If **NextToken** is returned, the value is the token for the next query.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The list of backend server groups.
        self.server_groups = server_groups
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.server_groups:
            for v1 in self.server_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['ServerGroups'] = []
        if self.server_groups is not None:
            for k1 in self.server_groups:
                result['ServerGroups'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.server_groups = []
        if m.get('ServerGroups') is not None:
            for k1 in m.get('ServerGroups'):
                temp_model = main_models.ListServerGroupsResponseBodyServerGroups()
                self.server_groups.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListServerGroupsResponseBodyServerGroups(DaraModel):
    def __init__(
        self,
        config_managed_enabled: bool = None,
        connection_drain_config: main_models.ListServerGroupsResponseBodyServerGroupsConnectionDrainConfig = None,
        connection_settings: List[main_models.ListServerGroupsResponseBodyServerGroupsConnectionSettings] = None,
        create_time: str = None,
        cross_zone_enabled: bool = None,
        health_check_config: main_models.ListServerGroupsResponseBodyServerGroupsHealthCheckConfig = None,
        ip_version_affinity_mode: str = None,
        ipv_6enabled: bool = None,
        protocol: str = None,
        related_load_balancer_ids: List[str] = None,
        resource_group_id: str = None,
        scheduler: str = None,
        server_count: int = None,
        server_group_id: str = None,
        server_group_name: str = None,
        server_group_status: str = None,
        server_group_type: str = None,
        service_name: str = None,
        slow_start_config: main_models.ListServerGroupsResponseBodyServerGroupsSlowStartConfig = None,
        sticky_session_config: main_models.ListServerGroupsResponseBodyServerGroupsStickySessionConfig = None,
        tags: List[main_models.ListServerGroupsResponseBodyServerGroupsTags] = None,
        uch_config: main_models.ListServerGroupsResponseBodyServerGroupsUchConfig = None,
        upstream_keepalive_enabled: bool = None,
        vpc_id: str = None,
    ):
        # Indicates whether configuration management is enabled. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.config_managed_enabled = config_managed_enabled
        # The graceful connection break configuration.
        # 
        # When graceful connection break is enabled, load balancing allows existing connections to be transmitted normally within a specified period after a backend server is removed or a health check failed.
        # >
        # > - Graceful connection break is not supported by Basic Edition instances. Only Standard Edition and WAF Enhanced Edition instances support this feature.
        # > - Graceful connection break is supported by server groups of the server type and IP type, but not by server groups of the Function Compute type.
        self.connection_drain_config = connection_drain_config
        # The connection settings of the server group.
        self.connection_settings = connection_settings
        # The time when the resource was created. The time is displayed in UTC and follows the ISO 8601 standard in the YYYY-MM-DDTHH:mm:ssZ format.
        self.create_time = create_time
        # Specifies whether to enable cross-zone load balancing for the server group. Valid values:
        # 
        # - **true**: Enabled. This is the default value.
        # 
        # - **false**: Disabled.
        self.cross_zone_enabled = cross_zone_enabled
        # The health check configuration.
        self.health_check_config = health_check_config
        # The IP version affinity mode. Valid values:
        # - NonAffinity: No affinity mode. This is the default value.
        # - Affinity: Affinity mode.  
        # 
        # This parameter takes effect only when Ipv6Enabled is set to true.
        self.ip_version_affinity_mode = ip_version_affinity_mode
        # Indicates whether the IP protocol version used by the load balancing to forward traffic to the backend server group supports IPv6. Valid values:
        # - **false** (default): IPv6 is not supported. For the IPv4 type, only IPv4 backend servers can be added.
        # - **true**: Dual-stack type. Both IPv4 and IPv6 backend servers can be added.
        self.ipv_6enabled = ipv_6enabled
        # The backend protocol type. Valid values:
        # 
        # - **HTTP**: Supports association with HTTPS, HTTP, and QUIC listeners.
        # - **HTTPS**: Supports association with HTTPS listeners.
        # 
        # - **GRPC**: Supports association with HTTPS and QUIC listeners.
        self.protocol = protocol
        # The IDs of the associated instances.
        self.related_load_balancer_ids = related_load_balancer_ids
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The scheduling algorithm. Valid values:
        # 
        # - **Wrr**: Weighted round-robin. Backend servers with higher weights are more likely to be polled.
        # - **Wlc**: Weighted least connections. In addition to the weight of each backend server, the actual load (number of connections) is also considered. When weights are the same, backend servers with fewer current connections are more likely to be polled.
        # - **Sch**: Consistent hashing. Requests with the same hash factor calculation result are scheduled to the same backend server. If the UchConfig parameter is not configured, the default hash factor is the source IP address, and requests from the same source IP address are distributed to the same backend server. If the UchConfig parameter is configured, the hash factor is the URL parameter, and requests with the same URL parameter are distributed to the same backend server.
        self.scheduler = scheduler
        # The number of servers in the server group.
        self.server_count = server_count
        # The ID of the server group.
        self.server_group_id = server_group_id
        # The name of the server group.
        self.server_group_name = server_group_name
        # The status of the server group. Valid values:
        # - **Creating**: The server group is being created.
        # 
        # - **Available**: The server group is available.
        # 
        # - **Configuring**: The server group is being reconfigured.
        self.server_group_status = server_group_status
        # The type of the server group. Valid values:
        # 
        # - **Instance**: Server type, including ECS, ENI, and ECI instances.
        # 
        # - **Ip**: IP address type.
        # 
        # - **Fc**: Function Compute type.
        self.server_group_type = server_group_type
        # The service name.
        self.service_name = service_name
        # The slow start configuration.
        # 
        # After slow start is enabled, newly added backend servers in the backend server group are warmed up within a specified period, and the number of requests forwarded to the servers increases linearly.
        # >
        # > - Slow start is not supported by Basic Edition instances. Only Standard Edition and WAF Enhanced Edition instances support this feature.
        # > - Slow start can be configured for server groups of the server type and IP type, but not for server groups of the Function Compute type.
        # > - Slow start can be enabled only when the backend scheduling algorithm is set to the weighted polling algorithm.
        self.slow_start_config = slow_start_config
        # The session persistence configuration.
        self.sticky_session_config = sticky_session_config
        # The list of tags bound to the server group.
        self.tags = tags
        # The URL consistent hash parameter settings.
        self.uch_config = uch_config
        # Indicates whether upstream keep-alive is enabled. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.upstream_keepalive_enabled = upstream_keepalive_enabled
        # The VPC-connected instance ID.
        self.vpc_id = vpc_id

    def validate(self):
        if self.connection_drain_config:
            self.connection_drain_config.validate()
        if self.connection_settings:
            for v1 in self.connection_settings:
                 if v1:
                    v1.validate()
        if self.health_check_config:
            self.health_check_config.validate()
        if self.slow_start_config:
            self.slow_start_config.validate()
        if self.sticky_session_config:
            self.sticky_session_config.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.uch_config:
            self.uch_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_managed_enabled is not None:
            result['ConfigManagedEnabled'] = self.config_managed_enabled

        if self.connection_drain_config is not None:
            result['ConnectionDrainConfig'] = self.connection_drain_config.to_map()

        result['ConnectionSettings'] = []
        if self.connection_settings is not None:
            for k1 in self.connection_settings:
                result['ConnectionSettings'].append(k1.to_map() if k1 else None)

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.cross_zone_enabled is not None:
            result['CrossZoneEnabled'] = self.cross_zone_enabled

        if self.health_check_config is not None:
            result['HealthCheckConfig'] = self.health_check_config.to_map()

        if self.ip_version_affinity_mode is not None:
            result['IpVersionAffinityMode'] = self.ip_version_affinity_mode

        if self.ipv_6enabled is not None:
            result['Ipv6Enabled'] = self.ipv_6enabled

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.related_load_balancer_ids is not None:
            result['RelatedLoadBalancerIds'] = self.related_load_balancer_ids

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler

        if self.server_count is not None:
            result['ServerCount'] = self.server_count

        if self.server_group_id is not None:
            result['ServerGroupId'] = self.server_group_id

        if self.server_group_name is not None:
            result['ServerGroupName'] = self.server_group_name

        if self.server_group_status is not None:
            result['ServerGroupStatus'] = self.server_group_status

        if self.server_group_type is not None:
            result['ServerGroupType'] = self.server_group_type

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.slow_start_config is not None:
            result['SlowStartConfig'] = self.slow_start_config.to_map()

        if self.sticky_session_config is not None:
            result['StickySessionConfig'] = self.sticky_session_config.to_map()

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.uch_config is not None:
            result['UchConfig'] = self.uch_config.to_map()

        if self.upstream_keepalive_enabled is not None:
            result['UpstreamKeepaliveEnabled'] = self.upstream_keepalive_enabled

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigManagedEnabled') is not None:
            self.config_managed_enabled = m.get('ConfigManagedEnabled')

        if m.get('ConnectionDrainConfig') is not None:
            temp_model = main_models.ListServerGroupsResponseBodyServerGroupsConnectionDrainConfig()
            self.connection_drain_config = temp_model.from_map(m.get('ConnectionDrainConfig'))

        self.connection_settings = []
        if m.get('ConnectionSettings') is not None:
            for k1 in m.get('ConnectionSettings'):
                temp_model = main_models.ListServerGroupsResponseBodyServerGroupsConnectionSettings()
                self.connection_settings.append(temp_model.from_map(k1))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CrossZoneEnabled') is not None:
            self.cross_zone_enabled = m.get('CrossZoneEnabled')

        if m.get('HealthCheckConfig') is not None:
            temp_model = main_models.ListServerGroupsResponseBodyServerGroupsHealthCheckConfig()
            self.health_check_config = temp_model.from_map(m.get('HealthCheckConfig'))

        if m.get('IpVersionAffinityMode') is not None:
            self.ip_version_affinity_mode = m.get('IpVersionAffinityMode')

        if m.get('Ipv6Enabled') is not None:
            self.ipv_6enabled = m.get('Ipv6Enabled')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('RelatedLoadBalancerIds') is not None:
            self.related_load_balancer_ids = m.get('RelatedLoadBalancerIds')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Scheduler') is not None:
            self.scheduler = m.get('Scheduler')

        if m.get('ServerCount') is not None:
            self.server_count = m.get('ServerCount')

        if m.get('ServerGroupId') is not None:
            self.server_group_id = m.get('ServerGroupId')

        if m.get('ServerGroupName') is not None:
            self.server_group_name = m.get('ServerGroupName')

        if m.get('ServerGroupStatus') is not None:
            self.server_group_status = m.get('ServerGroupStatus')

        if m.get('ServerGroupType') is not None:
            self.server_group_type = m.get('ServerGroupType')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('SlowStartConfig') is not None:
            temp_model = main_models.ListServerGroupsResponseBodyServerGroupsSlowStartConfig()
            self.slow_start_config = temp_model.from_map(m.get('SlowStartConfig'))

        if m.get('StickySessionConfig') is not None:
            temp_model = main_models.ListServerGroupsResponseBodyServerGroupsStickySessionConfig()
            self.sticky_session_config = temp_model.from_map(m.get('StickySessionConfig'))

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.ListServerGroupsResponseBodyServerGroupsTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('UchConfig') is not None:
            temp_model = main_models.ListServerGroupsResponseBodyServerGroupsUchConfig()
            self.uch_config = temp_model.from_map(m.get('UchConfig'))

        if m.get('UpstreamKeepaliveEnabled') is not None:
            self.upstream_keepalive_enabled = m.get('UpstreamKeepaliveEnabled')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class ListServerGroupsResponseBodyServerGroupsUchConfig(DaraModel):
    def __init__(
        self,
        type: str = None,
        value: str = None,
    ):
        # The parameter type. Only QueryString is supported.
        self.type = type
        # The consistent hash parameter value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.type is not None:
            result['Type'] = self.type

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class ListServerGroupsResponseBodyServerGroupsTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class ListServerGroupsResponseBodyServerGroupsStickySessionConfig(DaraModel):
    def __init__(
        self,
        cookie: str = None,
        cookie_timeout: int = None,
        sticky_session_enabled: bool = None,
        sticky_session_type: str = None,
    ):
        # The cookie configured on the server.
        self.cookie = cookie
        # The timeout period of the cookie. Unit: seconds. Valid values: **1** to **86400**.
        # 
        # > This parameter takes effect only when **StickySessionEnabled** is set to **true** and **StickySessionType** is set to **Insert**.
        self.cookie_timeout = cookie_timeout
        # Indicates whether session persistence is enabled. Valid values:
        # 
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.sticky_session_enabled = sticky_session_enabled
        # The method used to handle cookies. Valid values:
        # 
        # - **Insert**: Insert a cookie. When a client accesses the service for the first time, the load balancing inserts a cookie (that is, inserts SERVERID into the HTTP or HTTPS response message). The next time the client accesses the service with this cookie, the load balancing service forwards the request to the previously recorded backend server.
        # - **Server**: Rewrite a cookie. When the load balancing detects a user-defined cookie, it rewrites the original cookie. The next time the client accesses the service with the new cookie, the load balancing service forwards the request to the previously recorded backend server.
        self.sticky_session_type = sticky_session_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cookie is not None:
            result['Cookie'] = self.cookie

        if self.cookie_timeout is not None:
            result['CookieTimeout'] = self.cookie_timeout

        if self.sticky_session_enabled is not None:
            result['StickySessionEnabled'] = self.sticky_session_enabled

        if self.sticky_session_type is not None:
            result['StickySessionType'] = self.sticky_session_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cookie') is not None:
            self.cookie = m.get('Cookie')

        if m.get('CookieTimeout') is not None:
            self.cookie_timeout = m.get('CookieTimeout')

        if m.get('StickySessionEnabled') is not None:
            self.sticky_session_enabled = m.get('StickySessionEnabled')

        if m.get('StickySessionType') is not None:
            self.sticky_session_type = m.get('StickySessionType')

        return self

class ListServerGroupsResponseBodyServerGroupsSlowStartConfig(DaraModel):
    def __init__(
        self,
        slow_start_duration: int = None,
        slow_start_enabled: bool = None,
    ):
        # The duration of slow start.
        self.slow_start_duration = slow_start_duration
        # Specifies whether to enable slow start.
        # 
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.slow_start_enabled = slow_start_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.slow_start_duration is not None:
            result['SlowStartDuration'] = self.slow_start_duration

        if self.slow_start_enabled is not None:
            result['SlowStartEnabled'] = self.slow_start_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SlowStartDuration') is not None:
            self.slow_start_duration = m.get('SlowStartDuration')

        if m.get('SlowStartEnabled') is not None:
            self.slow_start_enabled = m.get('SlowStartEnabled')

        return self

class ListServerGroupsResponseBodyServerGroupsHealthCheckConfig(DaraModel):
    def __init__(
        self,
        health_check_codes: List[str] = None,
        health_check_connect_port: int = None,
        health_check_enabled: bool = None,
        health_check_host: str = None,
        health_check_http_version: str = None,
        health_check_interval: int = None,
        health_check_method: str = None,
        health_check_path: str = None,
        health_check_protocol: str = None,
        health_check_timeout: int = None,
        healthy_threshold: int = None,
        unhealthy_threshold: int = None,
    ):
        # The list of status codes that indicate a successful health check.
        self.health_check_codes = health_check_codes
        # The port of the backend server used for health checks. Valid values: **0** to **65535**. A value of **0** indicates that the port of the backend server is used for health checks.
        self.health_check_connect_port = health_check_connect_port
        # Indicates whether health checks are enabled. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.health_check_enabled = health_check_enabled
        # The domain name used for health checks.
        # 
        # - **Use the internal IP address of the backend server** (default): The internal IP address of the backend server is used as the domain name for health checks.
        # 
        # - **Specify a domain name**: Enter a domain name.
        # 
        #   - The domain name must be 1 to 80 characters in length.
        # 
        #   - It can contain lowercase letters, digits, hyphens (-), and periods (.).
        # 
        #   - It must contain at least one period (.), and the period (.) cannot be at the beginning or end.
        # 
        #   - The rightmost domain label can contain only letters, and cannot contain digits or hyphens (-).
        # 
        #   - A hyphen (-) cannot be at the beginning or end.
        # 
        # > 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP**, **HTTPS**, or **gRPC**.
        self.health_check_host = health_check_host
        # The HTTP version for health checks. Valid values: **HTTP1.0** and **HTTP1.1**.
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP** or **HTTPS**.
        self.health_check_http_version = health_check_http_version
        # The interval between two consecutive health checks. Unit: seconds. Valid values: **1** to **50**.
        self.health_check_interval = health_check_interval
        # The HTTP method used for health checks. Valid values:
        # 
        # - **GET**: If the response message exceeds 8 KB, it is truncated. However, this does not affect the health check result.
        # 
        # - **POST**: The POST method is used by default for gRPC listener health checks.
        # 
        # - **HEAD**: The HEAD method is used by default for HTTP and HTTPS listener health checks.
        # 
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP**, **HTTPS**, or **gRPC**.
        self.health_check_method = health_check_method
        # The path used for health checks.
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP** or **HTTPS**.
        self.health_check_path = health_check_path
        # The protocol used for health checks. Valid values:
        # 
        # - **HTTP**: Sends HEAD or GET requests for browser impersonation to check whether the server application is healthy.
        # 
        # - **HTTPS**: Sends HEAD or GET requests for browser impersonation to check whether the server application is healthy. (Data encryption, more secure than HTTP.)
        # 
        # - **TCP**: Sends SYN handshake messages to check whether the server port is alive.
        # 
        # - **gRPC**: Sends POST or GET requests to check whether the server application is healthy.
        self.health_check_protocol = health_check_protocol
        # The timeout period for a health check response. If the backend server does not respond within the specified timeout period, the health check fails. Unit: seconds.
        self.health_check_timeout = health_check_timeout
        # The number of consecutive successful health checks required to change the health check status of a backend server from **Failed** to **Successful**.
        self.healthy_threshold = healthy_threshold
        # The number of consecutive failed health checks required to change the health check status of a backend server from **Successful** to **Failed**.
        self.unhealthy_threshold = unhealthy_threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.health_check_codes is not None:
            result['HealthCheckCodes'] = self.health_check_codes

        if self.health_check_connect_port is not None:
            result['HealthCheckConnectPort'] = self.health_check_connect_port

        if self.health_check_enabled is not None:
            result['HealthCheckEnabled'] = self.health_check_enabled

        if self.health_check_host is not None:
            result['HealthCheckHost'] = self.health_check_host

        if self.health_check_http_version is not None:
            result['HealthCheckHttpVersion'] = self.health_check_http_version

        if self.health_check_interval is not None:
            result['HealthCheckInterval'] = self.health_check_interval

        if self.health_check_method is not None:
            result['HealthCheckMethod'] = self.health_check_method

        if self.health_check_path is not None:
            result['HealthCheckPath'] = self.health_check_path

        if self.health_check_protocol is not None:
            result['HealthCheckProtocol'] = self.health_check_protocol

        if self.health_check_timeout is not None:
            result['HealthCheckTimeout'] = self.health_check_timeout

        if self.healthy_threshold is not None:
            result['HealthyThreshold'] = self.healthy_threshold

        if self.unhealthy_threshold is not None:
            result['UnhealthyThreshold'] = self.unhealthy_threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HealthCheckCodes') is not None:
            self.health_check_codes = m.get('HealthCheckCodes')

        if m.get('HealthCheckConnectPort') is not None:
            self.health_check_connect_port = m.get('HealthCheckConnectPort')

        if m.get('HealthCheckEnabled') is not None:
            self.health_check_enabled = m.get('HealthCheckEnabled')

        if m.get('HealthCheckHost') is not None:
            self.health_check_host = m.get('HealthCheckHost')

        if m.get('HealthCheckHttpVersion') is not None:
            self.health_check_http_version = m.get('HealthCheckHttpVersion')

        if m.get('HealthCheckInterval') is not None:
            self.health_check_interval = m.get('HealthCheckInterval')

        if m.get('HealthCheckMethod') is not None:
            self.health_check_method = m.get('HealthCheckMethod')

        if m.get('HealthCheckPath') is not None:
            self.health_check_path = m.get('HealthCheckPath')

        if m.get('HealthCheckProtocol') is not None:
            self.health_check_protocol = m.get('HealthCheckProtocol')

        if m.get('HealthCheckTimeout') is not None:
            self.health_check_timeout = m.get('HealthCheckTimeout')

        if m.get('HealthyThreshold') is not None:
            self.healthy_threshold = m.get('HealthyThreshold')

        if m.get('UnhealthyThreshold') is not None:
            self.unhealthy_threshold = m.get('UnhealthyThreshold')

        return self

class ListServerGroupsResponseBodyServerGroupsConnectionSettings(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the supported setting. Maximum length: 256 characters. Valid values: 
        # - **RequestTimeout**: The request timeout period. This specifies the timeout period for Application Load Balancer (ALB) to read a response from the backend server. This timeout period applies only between two consecutive read operations, not the entire response transmission procedure. If the backend server does not respond within the timeout period, load balancing stops waiting and returns an HTTP 504 error code to the client.
        # 
        # > You can apply to increase the quota to extend the maximum request timeout period to 3,600 seconds.
        self.key = key
        # The value of the setting. Maximum length: 1,024 characters. Valid values: 
        # - **RequestTimeout**: 1 to 600. Unit: seconds. Default value: the request timeout period configured at the listener level.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class ListServerGroupsResponseBodyServerGroupsConnectionDrainConfig(DaraModel):
    def __init__(
        self,
        connection_drain_enabled: bool = None,
        connection_drain_timeout: int = None,
    ):
        # Specifies whether to enable connection draining.
        # 
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.connection_drain_enabled = connection_drain_enabled
        # The timeout period for connection draining.
        self.connection_drain_timeout = connection_drain_timeout

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_drain_enabled is not None:
            result['ConnectionDrainEnabled'] = self.connection_drain_enabled

        if self.connection_drain_timeout is not None:
            result['ConnectionDrainTimeout'] = self.connection_drain_timeout

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectionDrainEnabled') is not None:
            self.connection_drain_enabled = m.get('ConnectionDrainEnabled')

        if m.get('ConnectionDrainTimeout') is not None:
            self.connection_drain_timeout = m.get('ConnectionDrainTimeout')

        return self

