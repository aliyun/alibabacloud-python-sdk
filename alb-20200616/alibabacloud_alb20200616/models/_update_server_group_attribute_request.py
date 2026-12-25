# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class UpdateServerGroupAttributeRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        connection_drain_config: main_models.UpdateServerGroupAttributeRequestConnectionDrainConfig = None,
        connection_settings: List[main_models.UpdateServerGroupAttributeRequestConnectionSettings] = None,
        cross_zone_enabled: bool = None,
        dry_run: bool = None,
        health_check_config: main_models.UpdateServerGroupAttributeRequestHealthCheckConfig = None,
        ip_version_affinity_mode: str = None,
        ipv_6enabled: bool = None,
        scheduler: str = None,
        server_group_id: str = None,
        server_group_name: str = None,
        service_name: str = None,
        slow_start_config: main_models.UpdateServerGroupAttributeRequestSlowStartConfig = None,
        sticky_session_config: main_models.UpdateServerGroupAttributeRequestStickySessionConfig = None,
        uch_config: main_models.UpdateServerGroupAttributeRequestUchConfig = None,
        upstream_keepalive_enabled: bool = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must make sure that the value is unique among different requests. The client token can contain only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the RequestId of the API request as the client token. The RequestId of each API request may be different.
        self.client_token = client_token
        # The connection draining configuration.
        # 
        # After you enable connection draining, load balancing enables normal transmission of existing connections within a specified period of time after a backend server is removed or a health check fails.
        # > 
        # > - Basic Edition instances do not support connection draining. Only Standard Edition and WAF-enhanced Edition instances support it.
        # > - Server groups of the server type and IP type support connection draining. Function Compute types do not support it.
        self.connection_drain_config = connection_drain_config
        # The server group connection settings.
        self.connection_settings = connection_settings
        # Specifies whether to enable cross-AZ load balancing for the server group. Valid values:
        # 
        # - **true**: enables cross-AZ load balancing (default).
        # 
        # - **false**: disables cross-AZ load balancing.
        # 
        # > 
        # > - Basic Edition instances do not support attaching server groups with cross-AZ load balancing disabled. Only Standard Edition and WAF-enhanced Edition instances support it.
        # > - Server groups of the server type and IP type support disabling cross-AZ load balancing. Function Compute types do not support it.
        # > - When cross-AZ load balancing is disabled, session persistence cannot be enabled.
        self.cross_zone_enabled = cross_zone_enabled
        # Specifies whether to only precheck the request. Valid values:
        # - **true**: prechecks the request without modifying the resources. The system checks whether the required parameters are specified, the request format, and the service limits. If the request fails the precheck, the corresponding error is returned. If the request passes the precheck, the `DryRunOperation` error code is returned.
        # - **false** (default): sends the request. If the request passes the precheck, the HTTP `2xx` status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The health check configuration struct.
        self.health_check_config = health_check_config
        # The IP version affinity mode. Valid values:
        # - NonAffinity (default): non-affinity mode.
        # - Affinity: affinity mode.  
        # 
        # This parameter takes effect only when Ipv6Enabled is set to true.
        self.ip_version_affinity_mode = ip_version_affinity_mode
        # Specifies whether to enable IPv6.
        self.ipv_6enabled = ipv_6enabled
        # The scheduling algorithm. Valid values:
        # 
        # - **Wrr**: weighted round-robin. Backend servers with higher weights receive more requests.
        # - **Wlc**: weighted least connections. Requests are distributed based on the weights and actual loads (number of connections) of backend servers. If the weights are the same, backend servers with fewer connections receive more requests.
        # - **Sch**: consistent hashing. Requests with the same hash factor are scheduled to the same backend server. If the UchConfig parameter is not configured, the default hash factor is the source IP address, and requests from the same source IP address are distributed to the same backend server. If the UchConfig parameter is configured, the hash factor is the URL parameter, and requests with the same URL parameter are distributed to the same backend server.
        self.scheduler = scheduler
        # The ID of the server group.
        # 
        # This parameter is required.
        self.server_group_id = server_group_id
        # The name of the server group. The name must be 2 to 128 characters in length and can contain letters, digits, periods (.), underscores (_), hyphens (-), and spaces. It must start with a letter, a Chinese character, or a digit.
        self.server_group_name = server_group_name
        # The name of the `K8s Service` that corresponds to the server group. This parameter applies only to ALB Ingress scenarios.
        self.service_name = service_name
        # The slow start configuration.
        # 
        # After you enable slow start, the number of requests forwarded to newly added backend servers in the backend server group linearly increases within the specified warm-up period.
        # >
        # > - Basic Edition instances do not support slow start. Only Standard Edition and WAF-enhanced Edition instances support it.
        # > - Server groups of the server type and IP type support slow start. Function Compute types do not support it.
        # > - Slow start can only be enabled when the backend scheduling algorithm is the weighted round-robin algorithm.
        self.slow_start_config = slow_start_config
        # The session persistence configuration struct.
        self.sticky_session_config = sticky_session_config
        # The URL consistent hashing parameter settings.
        self.uch_config = uch_config
        # Specifies whether to enable backend keep-alive.
        # 
        # - **true**: enables backend keep-alive.
        # 
        # - **false**: disables backend keep-alive.
        self.upstream_keepalive_enabled = upstream_keepalive_enabled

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

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler

        if self.server_group_id is not None:
            result['ServerGroupId'] = self.server_group_id

        if self.server_group_name is not None:
            result['ServerGroupName'] = self.server_group_name

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.slow_start_config is not None:
            result['SlowStartConfig'] = self.slow_start_config.to_map()

        if self.sticky_session_config is not None:
            result['StickySessionConfig'] = self.sticky_session_config.to_map()

        if self.uch_config is not None:
            result['UchConfig'] = self.uch_config.to_map()

        if self.upstream_keepalive_enabled is not None:
            result['UpstreamKeepaliveEnabled'] = self.upstream_keepalive_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConnectionDrainConfig') is not None:
            temp_model = main_models.UpdateServerGroupAttributeRequestConnectionDrainConfig()
            self.connection_drain_config = temp_model.from_map(m.get('ConnectionDrainConfig'))

        self.connection_settings = []
        if m.get('ConnectionSettings') is not None:
            for k1 in m.get('ConnectionSettings'):
                temp_model = main_models.UpdateServerGroupAttributeRequestConnectionSettings()
                self.connection_settings.append(temp_model.from_map(k1))

        if m.get('CrossZoneEnabled') is not None:
            self.cross_zone_enabled = m.get('CrossZoneEnabled')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('HealthCheckConfig') is not None:
            temp_model = main_models.UpdateServerGroupAttributeRequestHealthCheckConfig()
            self.health_check_config = temp_model.from_map(m.get('HealthCheckConfig'))

        if m.get('IpVersionAffinityMode') is not None:
            self.ip_version_affinity_mode = m.get('IpVersionAffinityMode')

        if m.get('Ipv6Enabled') is not None:
            self.ipv_6enabled = m.get('Ipv6Enabled')

        if m.get('Scheduler') is not None:
            self.scheduler = m.get('Scheduler')

        if m.get('ServerGroupId') is not None:
            self.server_group_id = m.get('ServerGroupId')

        if m.get('ServerGroupName') is not None:
            self.server_group_name = m.get('ServerGroupName')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('SlowStartConfig') is not None:
            temp_model = main_models.UpdateServerGroupAttributeRequestSlowStartConfig()
            self.slow_start_config = temp_model.from_map(m.get('SlowStartConfig'))

        if m.get('StickySessionConfig') is not None:
            temp_model = main_models.UpdateServerGroupAttributeRequestStickySessionConfig()
            self.sticky_session_config = temp_model.from_map(m.get('StickySessionConfig'))

        if m.get('UchConfig') is not None:
            temp_model = main_models.UpdateServerGroupAttributeRequestUchConfig()
            self.uch_config = temp_model.from_map(m.get('UchConfig'))

        if m.get('UpstreamKeepaliveEnabled') is not None:
            self.upstream_keepalive_enabled = m.get('UpstreamKeepaliveEnabled')

        return self

class UpdateServerGroupAttributeRequestUchConfig(DaraModel):
    def __init__(
        self,
        type: str = None,
        value: str = None,
    ):
        # The parameter type. Only QueryString is supported.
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

class UpdateServerGroupAttributeRequestStickySessionConfig(DaraModel):
    def __init__(
        self,
        cookie: str = None,
        cookie_timeout: int = None,
        sticky_session_enabled: bool = None,
        sticky_session_type: str = None,
    ):
        # The cookie that is configured on the server.
        # 
        # The cookie must be 1 to 200 characters in length, and can contain only ASCII letters and digits. It cannot contain commas (,), semicolons (;), or spaces, and cannot start with a dollar sign ($).
        # 
        # > This parameter takes effect only when **StickySessionEnabled** is set to **true** and **StickySessionType** is set to **Server** for the server group.
        self.cookie = cookie
        # The timeout period of the cookie. Unit: seconds.
        # 
        # Valid values: **1** to **86400**.
        # 
        # > This parameter takes effect only when **StickySessionEnabled** is set to **true** and **StickySessionType** is set to **Insert** for the server group.
        self.cookie_timeout = cookie_timeout
        # Specifies whether to enable session persistence. Valid values:
        # 
        # - **true**: yes.
        # - **false**: no.
        self.sticky_session_enabled = sticky_session_enabled
        # The processing method for the Cookie. Valid values:
        # 
        # - **Insert**: inserts a Cookie.
        # When a client accesses for the first time, load balancing inserts a Cookie into the returned request (that is, inserts SERVERID into the HTTP or HTTPS response packet). The next time the client accesses with this Cookie, load balancing forwards the request to the previously recorded backend server.
        # - **Server**: rewrites a Cookie.
        # When load balancing detects a user-defined Cookie, it rewrites the original Cookie. The next time the client accesses with the new Cookie, load balancing forwards the request to the previously recorded backend server.
        # 
        # > This parameter takes effect only when **StickySessionEnabled** is **true** for the current server group.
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

class UpdateServerGroupAttributeRequestSlowStartConfig(DaraModel):
    def __init__(
        self,
        slow_start_duration: int = None,
        slow_start_enabled: bool = None,
    ):
        # The slow start duration.
        # 
        # Valid values: **30** to **900**.
        self.slow_start_duration = slow_start_duration
        # Specifies whether to enable slow start.
        # 
        # - **true**: enables slow start.
        # - **false**: disables slow start.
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

class UpdateServerGroupAttributeRequestHealthCheckConfig(DaraModel):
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
        # The list of normal status codes for health checks.
        self.health_check_codes = health_check_codes
        # The port of the backend server for the health check.
        # 
        # Valid values: **0** to **65535**.
        # 
        # A value of **0** indicates that the port of the backend server is used for the health check.
        # 
        # > The parameter settings take effect only when **HealthCheckEnabled** is **true** for the current server group.
        self.health_check_connect_port = health_check_connect_port
        # Specifies whether to enable health checks. Valid values:
        # - **true**: enables health checks.
        # - **false**: disables health checks.
        self.health_check_enabled = health_check_enabled
        # The domain name that is used for health checks.
        # 
        # - **Use the internal IP address of the backend server** (default): The internal IP address of the backend server is used as the domain name for health checks.
        # 
        # - **Specify a domain name**: Enter a domain name.
        # 
        #   - The domain name must be 1 to 80 characters in length.
        # 
        #   - It can contain lowercase letters, digits, hyphens (-), and periods (.).
        # 
        #   - It must contain at least one period (.), and cannot start or end with a period (.).
        # 
        #   - The rightmost domain label can contain only letters, and cannot contain digits or hyphens (-).
        # 
        #   - It cannot start or end with a hyphen (-).
        # 
        # > This parameter takes effect only when **HealthCheckProtocol** is set to **HTTP**, **HTTPS**, or **gRPC**.
        self.health_check_host = health_check_host
        # The HTTP version for health checks. Valid values:
        # 
        # - **HTTP1.0**
        # - **HTTP1.1**
        # 
        # > This parameter takes effect only when **HealthCheckEnabled** is set to true and **HealthCheckProtocol** is set to **HTTP** or **HTTPS** for the server group.
        self.health_check_http_version = health_check_http_version
        # The time interval for the health check. Unit: seconds. 
        # 
        # Valid values: **1** to **50**.
        # 
        # > The parameter settings take effect only when **HealthCheckEnabled** is **true** for the current server group.
        self.health_check_interval = health_check_interval
        # The HTTP method that is used for health checks. Valid values:
        # 
        # - **GET**: If the length of the response packet exceeds 8 KB, the packet is truncated. However, the truncation does not affect the health check result.
        # 
        # - **POST**: By default, gRPC listeners use the POST method for health checks.
        # 
        # - **HEAD**: By default, HTTP and HTTPS listeners use the HEAD method for health checks.
        # 
        # > This parameter takes effect only when **HealthCheckEnabled** is set to true and **HealthCheckProtocol** is set to **HTTP**, **HTTPS**, or **gRPC** for the server group.
        self.health_check_method = health_check_method
        # The path of the forwarding rule for the health check.
        # 
        # The value must be 1 to 80 characters in length and can contain only letters, digits, and the following special characters: `-/.%?#&=` and `_;~!()*[]@$^:\",+`. The URL must start with `/`.
        # 
        # > This parameter takes effect only when **HealthCheckEnabled** is **true** and **HealthCheckProtocol** is set to **HTTP** or **HTTPS** for the current server group.
        self.health_check_path = health_check_path
        # The health check protocol. Valid values:
        # 
        # - **HTTP**: sends HEAD or GET requests for impersonation of browser access behavior to check whether the server application is healthy.
        # 
        # - **HTTPS**: sends HEAD or GET requests for impersonation of browser access behavior to check whether the server application is healthy. (Data is encrypted, making it more secure than HTTP.)
        # 
        # - **TCP**: sends SYN handshake packets to check whether the server port is alive.
        # 
        # - **gRPC**: sends POST or GET requests to check whether the server application is healthy.
        self.health_check_protocol = health_check_protocol
        # The timeout period to accept a response from a health check. If the backend ECS instance does not respond correctly within the specified time, the health check is determined as failed. Unit: seconds.
        # 
        # Valid values: **1** to **300**.
        # 
        # > The parameter settings take effect only when **HealthCheckEnabled** is **true** for the current server group.
        self.health_check_timeout = health_check_timeout
        # The number of consecutive successful health checks that must occur before the health check status of a backend server changes from **fail** to **success**.
        # 
        # Valid values: **2** to **10**.
        self.healthy_threshold = healthy_threshold
        # The number of consecutive failed health checks that must occur before the health check status of a backend server changes from **success** to **fail**.
        # 
        # Valid values: **2** to **10**.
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

class UpdateServerGroupAttributeRequestConnectionSettings(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the supported setting. Maximum length: 256 characters. Valid values: 
        # - **RequestTimeout**: The request timeout period. This specifies the timeout period for Application Load Balancer (ALB) to read a response from the backend server. This timeout period applies only between two consecutive read operations, not the entire response transmission procedure. If the backend server does not respond within the timeout period, the load balancer stops waiting and returns an HTTP 504 error code to the client.
        # 
        # > You can apply for a quota increase to extend the request timeout period to a maximum of 3,600 seconds.
        self.key = key
        # The value of the setting. Maximum length: 1,024 characters. Valid values: 
        # - **RequestTimeout**: 1 to 600. Unit: seconds. Default value: the request timeout period at the listener level.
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

class UpdateServerGroupAttributeRequestConnectionDrainConfig(DaraModel):
    def __init__(
        self,
        connection_drain_enabled: bool = None,
        connection_drain_timeout: int = None,
    ):
        # Specifies whether to enable connection draining.
        # 
        # - **true**: enables connection draining.
        # - **false**: disables connection draining.
        self.connection_drain_enabled = connection_drain_enabled
        # The connection draining timeout period.
        # 
        # Valid values: **0** to **900**.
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

