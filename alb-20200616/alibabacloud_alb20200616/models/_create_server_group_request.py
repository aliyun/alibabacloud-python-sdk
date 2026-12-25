# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class CreateServerGroupRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        connection_drain_config: main_models.CreateServerGroupRequestConnectionDrainConfig = None,
        connection_settings: List[main_models.CreateServerGroupRequestConnectionSettings] = None,
        cross_zone_enabled: bool = None,
        dry_run: bool = None,
        health_check_config: main_models.CreateServerGroupRequestHealthCheckConfig = None,
        ip_version_affinity_mode: str = None,
        ipv_6enabled: bool = None,
        protocol: str = None,
        resource_group_id: str = None,
        scheduler: str = None,
        server_group_name: str = None,
        server_group_type: str = None,
        service_name: str = None,
        slow_start_config: main_models.CreateServerGroupRequestSlowStartConfig = None,
        sticky_session_config: main_models.CreateServerGroupRequestStickySessionConfig = None,
        tag: List[main_models.CreateServerGroupRequestTag] = None,
        uch_config: main_models.CreateServerGroupRequestUchConfig = None,
        upstream_keepalive_enabled: bool = None,
        vpc_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must ensure that it is unique among different requests. The client token can contain only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** of each API request may be different.
        self.client_token = client_token
        # The graceful connection break configuration.
        # 
        # After graceful connection break is enabled, load balancing allows existing connections to be transmitted normally within a specified period of time after a backend server is removed or a health check failed.
        # 
        # >
        # > - Basic Edition instances do not support graceful connection break. Only Standard Edition and WAF-enhanced Edition instances support this feature.
        # > - Server type and IP type server groups support graceful connection break. Function Compute type server groups do not support this feature.
        self.connection_drain_config = connection_drain_config
        # The connection settings of the server group.
        self.connection_settings = connection_settings
        # Specifies whether to enable cross-zone load balancing for the server group. Valid values:
        # 
        # - **true**: enables cross-zone load balancing (default).
        # 
        # - **false**: disables cross-zone load balancing.
        # 
        # > 
        # > - Basic Edition instances do not support associating with server groups that have cross-zone load balancing disabled. Only Standard Edition and WAF-enhanced Edition instances support this feature.
        # > - Server type and IP type server groups support disabling cross-zone load balancing. Function Compute type server groups do not support this feature.
        # > - Session persistence cannot be enabled when cross-zone load balancing is disabled.
        self.cross_zone_enabled = cross_zone_enabled
        # Specifies whether to only precheck this request. Valid values:
        # - **true**: Sends a check request without creating the server group. Check items include required parameters, request format, and service limits. If the check fails, the corresponding error is returned. If the check succeeds, the `DryRunOperation` error code is returned.
        # - **false** (default): Sends a normal request. If the check succeeds, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The health check configuration.
        # 
        # This parameter is required.
        self.health_check_config = health_check_config
        # The IP version affinity mode. Valid values:
        # - NonAffinity: non-affinity mode. This is the default value.
        # - Affinity: affinity mode.  
        # 
        # This parameter takes effect only when Ipv6Enabled is set to true.
        self.ip_version_affinity_mode = ip_version_affinity_mode
        # Specifies whether the IP protocol version used by load balancing to forward traffic to the backend server group supports IPv6. Valid values:
        # - **false** (default): IPv6 is not supported. The IPv4 type supports adding only IPv4 backend servers.
        # - **true**: the dual-stack type is used. Both IPv4 and IPv6 backend servers can be added.
        self.ipv_6enabled = ipv_6enabled
        # The backend protocol. Valid values:
        # 
        # - **HTTP** (default): supports associating with HTTPS, HTTP, and QUIC listeners.
        # 
        # - **HTTPS**: supports associating with HTTP and HTTPS listeners.
        # 
        # - **gRPC**: associates with HTTPS listeners.
        # 
        # > You do not need to configure the backend protocol when **ServerGroupType** is set to **Fc**.
        self.protocol = protocol
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The scheduling algorithm. Valid values:
        # 
        # - **Wrr** (default): weighted round-robin. Backend servers with higher weights are more likely to be polled.
        # 
        # - **Wlc**: weighted least connections. In addition to polling based on the weight of each backend server, this algorithm also considers the actual load (number of connections) of the backend servers. When the weights are the same, backend servers with fewer current connections are more likely to be polled.
        # 
        # - **Sch**: consistent hashing. Requests with the same hash factor calculation result are scheduled to the same backend server. If the **UchConfig** parameter is not configured, the default hash factor is the source IP address, and requests from the same source IP address are distributed to the same backend server. If the **UchConfig** parameter is configured, the hash factor is the URL parameter, and requests with the same URL parameter are distributed to the same backend server.
        # 
        # 
        # > This parameter takes effect only when **ServerGroupType** is set to **Instance** or **Ip**.
        self.scheduler = scheduler
        # The name of the server group. The name must be 2 to 128 characters in length, and must start with a letter, Chinese character, or digit. It can contain digits, periods (.), underscores (_), hyphens (-), and spaces.
        # 
        # This parameter is required.
        self.server_group_name = server_group_name
        # The type of the server group. Valid values:
        # 
        # - **Instance** (default): server type. This type of server group supports adding **Ecs**, **Eni**, and **Eci** instances.
        # 
        # - **Ip**: IP address type. This type of server group supports adding backend servers by IP address.
        # 
        # - **Fc**: Function Compute type. This type of server group supports adding Function Compute backend servers.
        self.server_group_type = server_group_type
        # The name of the `K8s Service` that corresponds to the server group. This parameter is applicable only to ALB Ingress scenarios.
        self.service_name = service_name
        # The slow start configuration.
        # 
        # After slow start is enabled, newly added backend servers in the server group are warmed up within the specified time period, and the number of requests forwarded to the servers increases linearly.
        # 
        # > 
        # > - Basic Edition instances do not support slow start. Only Standard Edition and WAF-enhanced Edition instances support this feature.
        # > - Server type and IP backend server groups support slow start. Function Compute backend server groups do not support this feature.
        # > - Slow start can be enabled only when the backend scheduling algorithm is weighted round-robin.
        self.slow_start_config = slow_start_config
        # The session persistence configuration.
        # 
        # > This parameter takes effect only when **ServerGroupType** is set to **Instance** or **Ip**.
        self.sticky_session_config = sticky_session_config
        # The tags.
        self.tag = tag
        # The URL consistent hashing parameter settings.
        self.uch_config = uch_config
        # Specifies whether to enable backend keep-alive. Valid values:
        # 
        # - **true**: enables backend keep-alive.
        # - **false** (default): disables backend keep-alive.
        self.upstream_keepalive_enabled = upstream_keepalive_enabled
        # The VPC-connected instance ID. Only servers in this VPC can be added to the server group.
        # 
        # > This parameter takes effect only when **ServerGroupType** is set to **Instance** or **Ip**.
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
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()
        if self.uch_config:
            self.uch_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.connection_drain_config is not None:
            result['ConnectionDrainConfig'] = self.connection_drain_config.to_map()

        result['ConnectionSettings'] = []
        if self.connection_settings is not None:
            for k1 in self.connection_settings:
                result['ConnectionSettings'].append(k1.to_map() if k1 else None)

        if self.cross_zone_enabled is not None:
            result['CrossZoneEnabled'] = self.cross_zone_enabled

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.health_check_config is not None:
            result['HealthCheckConfig'] = self.health_check_config.to_map()

        if self.ip_version_affinity_mode is not None:
            result['IpVersionAffinityMode'] = self.ip_version_affinity_mode

        if self.ipv_6enabled is not None:
            result['Ipv6Enabled'] = self.ipv_6enabled

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler

        if self.server_group_name is not None:
            result['ServerGroupName'] = self.server_group_name

        if self.server_group_type is not None:
            result['ServerGroupType'] = self.server_group_type

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.slow_start_config is not None:
            result['SlowStartConfig'] = self.slow_start_config.to_map()

        if self.sticky_session_config is not None:
            result['StickySessionConfig'] = self.sticky_session_config.to_map()

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.uch_config is not None:
            result['UchConfig'] = self.uch_config.to_map()

        if self.upstream_keepalive_enabled is not None:
            result['UpstreamKeepaliveEnabled'] = self.upstream_keepalive_enabled

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConnectionDrainConfig') is not None:
            temp_model = main_models.CreateServerGroupRequestConnectionDrainConfig()
            self.connection_drain_config = temp_model.from_map(m.get('ConnectionDrainConfig'))

        self.connection_settings = []
        if m.get('ConnectionSettings') is not None:
            for k1 in m.get('ConnectionSettings'):
                temp_model = main_models.CreateServerGroupRequestConnectionSettings()
                self.connection_settings.append(temp_model.from_map(k1))

        if m.get('CrossZoneEnabled') is not None:
            self.cross_zone_enabled = m.get('CrossZoneEnabled')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('HealthCheckConfig') is not None:
            temp_model = main_models.CreateServerGroupRequestHealthCheckConfig()
            self.health_check_config = temp_model.from_map(m.get('HealthCheckConfig'))

        if m.get('IpVersionAffinityMode') is not None:
            self.ip_version_affinity_mode = m.get('IpVersionAffinityMode')

        if m.get('Ipv6Enabled') is not None:
            self.ipv_6enabled = m.get('Ipv6Enabled')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Scheduler') is not None:
            self.scheduler = m.get('Scheduler')

        if m.get('ServerGroupName') is not None:
            self.server_group_name = m.get('ServerGroupName')

        if m.get('ServerGroupType') is not None:
            self.server_group_type = m.get('ServerGroupType')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('SlowStartConfig') is not None:
            temp_model = main_models.CreateServerGroupRequestSlowStartConfig()
            self.slow_start_config = temp_model.from_map(m.get('SlowStartConfig'))

        if m.get('StickySessionConfig') is not None:
            temp_model = main_models.CreateServerGroupRequestStickySessionConfig()
            self.sticky_session_config = temp_model.from_map(m.get('StickySessionConfig'))

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateServerGroupRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('UchConfig') is not None:
            temp_model = main_models.CreateServerGroupRequestUchConfig()
            self.uch_config = temp_model.from_map(m.get('UchConfig'))

        if m.get('UpstreamKeepaliveEnabled') is not None:
            self.upstream_keepalive_enabled = m.get('UpstreamKeepaliveEnabled')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class CreateServerGroupRequestUchConfig(DaraModel):
    def __init__(
        self,
        type: str = None,
        value: str = None,
    ):
        # The parameter type. Set the value to **QueryString**.
        # 
        # This parameter is required.
        self.type = type
        # The consistent hashing parameter value.
        # 
        # This parameter is required.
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

class CreateServerGroupRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The key can be up to 128 characters in length, and cannot start with `aliyun` or `acs:`, or contain `http://` or `https://`.
        self.key = key
        # The tag value. The value can be up to 128 characters in length, and cannot start with `aliyun` or `acs:`, or contain `http://` or `https://`.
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

class CreateServerGroupRequestStickySessionConfig(DaraModel):
    def __init__(
        self,
        cookie: str = None,
        cookie_timeout: int = None,
        sticky_session_enabled: bool = None,
        sticky_session_type: str = None,
    ):
        # The cookie configured on the server.
        # 
        # The cookie must be 1 to 200 characters in length, and can contain only ASCII letters and digits. It cannot contain commas (,), semicolons (;), or spaces, and cannot start with a dollar sign ($).
        # 
        # > This parameter takes effect only when **StickySessionEnabled** is set to **true** and **StickySessionType** is set to **server**.
        self.cookie = cookie
        # The timeout period of the cookie. Unit: seconds.
        # 
        # Valid values: **1** to **86400**.
        # 
        # Default value: **1000**.
        # 
        # > This parameter takes effect only when **StickySessionEnabled** is set to **true** and **StickySessionType** is set to **Insert**.
        self.cookie_timeout = cookie_timeout
        # Specifies whether to enable session persistence. Valid values:
        # 
        # - **true**: enables session persistence.
        # - **false**: disables session persistence.
        # 
        # > This parameter takes effect only when **ServerGroupType** is set to **Instance** or **Ip**.
        self.sticky_session_enabled = sticky_session_enabled
        # The method used to handle cookies. Valid values:
        # 
        # - **Insert** (default): inserts a cookie.
        # When a client accesses the server for the first time, load balancing inserts a cookie (that is, inserts SERVERID into the HTTP or HTTPS response message). The next time the client accesses the server with this cookie, load balancing forwards the request to the previously recorded backend server.
        # 
        # - **Server**: rewrites a cookie.
        # When load balancing detects a user-defined cookie, it rewrites the original cookie. The next time the client accesses the server with the new cookie, load balancing forwards the request to the previously recorded backend server.
        # 
        # > This parameter takes effect only when **StickySessionEnabled** is set to **true**.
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

class CreateServerGroupRequestSlowStartConfig(DaraModel):
    def __init__(
        self,
        slow_start_duration: int = None,
        slow_start_enabled: bool = None,
    ):
        # The slow start duration.
        # 
        # Valid values: **30** to **900**.
        # 
        # Default value: **30**.
        self.slow_start_duration = slow_start_duration
        # Specifies whether to enable slow start. Valid values:
        # 
        # - **true**: enables slow start.
        # - **false**: disables slow start (default).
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

class CreateServerGroupRequestHealthCheckConfig(DaraModel):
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
        # The port of the backend server used for health checks.
        # 
        # Valid values: **0** to **65535**.
        # 
        # Default value: **0**, which indicates that the port of the backend server is used for health checks.
        self.health_check_connect_port = health_check_connect_port
        # Specifies whether to enable health checks. Valid values:
        # 
        # - **true**: enables health checks.
        # 
        # - **false**: disables health checks.
        # 
        # > By default, health checks are enabled when **ServerGroupType** is set to **Instance** or **Ip**, and disabled when **ServerGroupType** is set to **Fc**.
        # 
        # This parameter is required.
        self.health_check_enabled = health_check_enabled
        # The domain name used for health checks. Valid values:
        # 
        # - **Internal IP address of the backend server** (default): uses the internal IP address of the backend server as the domain name for health checks.
        # 
        # - **Custom domain name**: specifies a domain name.
        # 
        #   - The domain name must be 1 to 80 characters in length.
        # 
        #   - It can contain lowercase letters, digits, hyphens (-), and periods (.).
        # 
        #   - It must contain at least one period (.), and the period (.) cannot be at the beginning or end.
        # 
        #   - The rightmost domain label can contain only letters, and cannot contain digits or hyphens (-).
        # 
        #   - The hyphen (-) cannot be at the beginning or end.
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP**, **HTTPS**, or **gRPC**.
        self.health_check_host = health_check_host
        # The HTTP version used for health checks. Valid values: **HTTP1.0** and **HTTP1.1** (default).
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP** or **HTTPS**.
        self.health_check_http_version = health_check_http_version
        # The interval between two consecutive health checks. Unit: seconds.
        # 
        # Valid values: **1** to **50**.
        # 
        # Default value: **2**.
        self.health_check_interval = health_check_interval
        # The HTTP method used for health checks. Valid values:
        # 
        # - **GET**: if the length of the response message exceeds 8 KB, it is truncated, but this does not affect the health check result.
        # 
        # - **POST**: the default method for gRPC listener health checks.
        # 
        # - **HEAD** (default): the default method for HTTP and HTTPS listener health checks.
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP**, **HTTPS**, or **gRPC**.
        self.health_check_method = health_check_method
        # The path used for health checks.
        # 
        # The path must be 1 to 80 characters in length, and can contain only letters, digits, and the following special characters: `-/.%?#&=` and extended characters `_;~!()*[]@$^:\",+`. The URL must start with a forward slash (/).
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP** or **HTTPS**.
        self.health_check_path = health_check_path
        # The protocol used for health checks. Valid values:
        # 
        # - **HTTP**: sends HEAD or GET requests to perform impersonation of browser access and check whether the server application is healthy.
        # 
        # - **HTTPS**: sends HEAD or GET requests to perform impersonation of browser access and check whether the server application is healthy (data encryption, which makes it more secure than HTTP).
        # 
        # - **TCP**: sends SYN handshake messages to check whether the server port is alive.
        # 
        # - **gRPC**: sends POST or GET requests to check whether the server application is healthy.
        self.health_check_protocol = health_check_protocol
        # The timeout period for a health check response. If the backend server does not respond within the specified timeout period, the health check fails. Unit: seconds.
        # 
        # Valid values: **1** to **300**.
        # 
        # Default value: **5**.
        self.health_check_timeout = health_check_timeout
        # The number of consecutive successful health checks required to change the health check status of a backend server from **Failed** to **Successful**.
        # 
        # Valid values: **2** to **10**.
        # 
        # Default value: **3**.
        self.healthy_threshold = healthy_threshold
        # The number of consecutive failed health checks required to change the health check status of a backend server from **Successful** to **Failed**.
        # 
        # Valid values: **2** to **10**.
        # 
        # Default value: **3**.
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

class CreateServerGroupRequestConnectionSettings(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the supported setting. Maximum length: 256 characters. Valid values: 
        # - **RequestTimeout**: The request timeout period. This specifies the timeout period for ALB to read a response from the backend server. This timeout period applies only between two consecutive read operations, not the entire response transmission process. If the backend server does not respond within the timeout period, the load balancer stops waiting and returns an HTTP 504 error code to the client.
        # 
        # > You can apply for a quota increase to extend the maximum request timeout period to 3,600 seconds.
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

class CreateServerGroupRequestConnectionDrainConfig(DaraModel):
    def __init__(
        self,
        connection_drain_enabled: bool = None,
        connection_drain_timeout: int = None,
    ):
        # Specifies whether to enable connection draining. Valid values:
        # 
        # - **true**: enables connection draining.
        # - **false**: disables connection draining (default).
        self.connection_drain_enabled = connection_drain_enabled
        # The connection draining timeout period.
        # 
        # Valid values: **0** to **900**.
        # 
        # Default value: **300**.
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

