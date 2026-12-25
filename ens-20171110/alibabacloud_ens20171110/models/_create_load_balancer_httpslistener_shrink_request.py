# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateLoadBalancerHTTPSListenerShrinkRequest(DaraModel):
    def __init__(
        self,
        acl_ids_shrink: str = None,
        acl_status: str = None,
        acl_type: str = None,
        backend_server_port: int = None,
        cookie: str = None,
        cookie_timeout: int = None,
        description: str = None,
        forward_port: int = None,
        health_check: str = None,
        health_check_connect_port: int = None,
        health_check_domain: str = None,
        health_check_http_code: str = None,
        health_check_interval: int = None,
        health_check_method: str = None,
        health_check_timeout: int = None,
        health_check_uri: str = None,
        healthy_threshold: int = None,
        idle_timeout: int = None,
        listener_forward: str = None,
        listener_port: int = None,
        load_balancer_id: str = None,
        request_timeout: int = None,
        scheduler: str = None,
        server_certificate_id: str = None,
        sticky_session_type: str = None,
        unhealthy_threshold: int = None,
    ):
        # The IDs of the access control policy groups to be associated. This parameter is required when AclStatus is set to on. You must specify 1 to 3 different policy group IDs.
        self.acl_ids_shrink = acl_ids_shrink
        # Specifies whether to enable access control. Valid values: on: enables access control. You must also specify AclType and AclIds. off: disables access control. This is the default value.
        self.acl_status = acl_status
        # The type of access control. Valid values: white: whitelist. Only requests from sources that match the entries in the policy group are allowed. black: blacklist. Requests from sources that match the entries in the policy group are denied. This parameter is required when AclStatus is set to on.
        self.acl_type = acl_type
        # The backend port used by the load balancing instance. Valid values: **1** to **65535**.
        self.backend_server_port = backend_server_port
        # The cookie configured on the server. The cookie must be **1** to **200** characters in length and can contain only ASCII letters and digits.
        # > This parameter is required when StickySession is set to on and StickySessionType is set to server.
        self.cookie = cookie
        # The timeout period of the cookie. Valid values: **1** to **86400**. Unit: seconds.
        # > This parameter is required when StickySession is set to on and StickySessionType is set to insert.
        self.cookie_timeout = cookie_timeout
        # The description of the listener. The description must be **1** to **80** characters in length.
        # > The description cannot start with `http://` or `https://`.
        self.description = description
        # The redirection port used to forward HTTP requests to HTTPS.
        self.forward_port = forward_port
        # Specifies whether to enable the health check. Valid values:
        # - **on**: enables the health check.
        # - **off**: disables the health check.
        # 
        # This parameter is required.
        self.health_check = health_check
        # The port used for the health check. Valid values: **1** to **65535**. If you do not set this parameter, the backend service port (BackendServerPort) is used.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.health_check_connect_port = health_check_connect_port
        # The domain name used for the health check.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.health_check_domain = health_check_domain
        # The HTTP status codes that indicate a successful health check. Valid values:
        # 
        # - **http_2xx** (default).
        # - **http_3xx**.
        # - **http_4xx**.
        # - **http_5xx**.
        # 
        # > This parameter takes effect only when HealthCheck is set to on.
        self.health_check_http_code = health_check_http_code
        # The interval between two consecutive health checks. Valid values: **1** to **50**. Default value: **2**. Unit: seconds.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.health_check_interval = health_check_interval
        # The health check method used for HTTP health checks. Valid values:
        # 
        # - **head**: requests only the header of the page. This is the default value.
        # - **get**: requests the specified page information and returns the entity body.
        # 
        # > This parameter takes effect only when HealthCheck is set to on.
        self.health_check_method = health_check_method
        # The timeout period for receiving a response from a health check. If a backend ENS instance does not respond within the specified timeout period, the health check fails.
        # - Default value: 5 seconds.
        # - Valid values: **1** to **300**.
        # - Unit: seconds.
        # > - This parameter takes effect only when HealthCheck is set to on.
        # > - If the value of HealthCheckTimeout is less than the value of HealthCheckInterval, HealthCheckTimeout is invalid and the timeout period is the value of HealthCheckInterval.
        self.health_check_timeout = health_check_timeout
        # The URI used for the health check. The URI must be **1** to **80** characters in length.
        # > The URI cannot be only `/`, but must start with `/`.
        self.health_check_uri = health_check_uri
        # The number of consecutive successful health checks required to change the health check status of a backend server from fail (unreachable) to success (reachable). Valid values: **2** to **10**. Default value: **3**.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.healthy_threshold = healthy_threshold
        # The idle connection timeout period. Default value: 15 seconds. Valid values: **1** to **60**. Unit: seconds.
        # > If there is no access request within the timeout period, load balancing temporarily breaks the current connection and establishes a new connection when the next request arrives.
        self.idle_timeout = idle_timeout
        # Specifies whether to enable HTTP-to-HTTPS forwarding. Valid values:
        # 
        # - **on**: enables HTTP-to-HTTPS forwarding.
        # - **off**: disables HTTP-to-HTTPS forwarding. This is the default value.
        self.listener_forward = listener_forward
        # The listening port that receives requests and forwards them to backend servers. Valid values: **1** to **65535**.
        # > Port 443 is recommended for HTTPS.
        # 
        # This parameter is required.
        self.listener_port = listener_port
        # The ID of the load balancing instance.
        # 
        # This parameter is required.
        self.load_balancer_id = load_balancer_id
        # The request timeout period. Default value: 60 seconds. Valid values: **1** to **180**. Unit: seconds.
        # > If there is no response from the backend server within the timeout period, load balancing stops waiting and returns an HTTP 504 error code to the client.
        self.request_timeout = request_timeout
        # The scheduling algorithm. Valid values:
        # - **wrr** (default): Backend servers with higher weights receive more requests.
        # - **wlc**: Requests are distributed based on the weights and actual loads (connections) of backend servers. If weights are the same, backend servers with fewer connections receive more requests.
        # - **rr**: Requests are evenly and sequentially distributed to backend servers.
        # - **sch**: Consistent hashing based on source IP addresses. Requests from the same source IP address are distributed to the same backend server.
        # - **qch**: Consistent hashing based on QUIC Connection IDs. Requests with the same QUIC Connection ID are distributed to the same backend server.
        # - **iqch**: Consistent hashing based on specific three bytes of the iQUIC CID. Requests with the same second to fourth bytes are distributed to the same backend server.
        self.scheduler = scheduler
        # The ID of the server certificate.
        # 
        # The certificate must be uploaded to a service that supports certificate management to obtain the ID. You can upload the server certificate by calling UploadServerCertificate in the load balancing (SLB) console, or upload the certificate in Certificate Management Service (CAS) to obtain the CertId. ENS does not provide certificate management operations.
        # 
        # This parameter is required.
        self.server_certificate_id = server_certificate_id
        # The method used to handle cookies. Valid values:
        # 
        # - **insert**: inserts a cookie. When a client accesses load balancing for the first time, load balancing inserts a cookie (SERVERID) into the HTTP or HTTPS response. When the client accesses load balancing again with this cookie, load balancing forwards the request to the previously recorded backend server.
        # - **server**: rewrites a cookie. When load balancing detects a user-defined cookie, it rewrites the original cookie. When the client accesses load balancing again with the new cookie, load balancing forwards the request to the previously recorded backend server.
        # 
        # > This parameter is required when StickySession is set to on.
        self.sticky_session_type = sticky_session_type
        # The number of consecutive failed health checks required to change the health check status of a backend server from success (reachable) to fail (unreachable). Valid values: **2** to **10**. Default value: **3**.
        # > This parameter takes effect only when HealthCheck is set to on.
        self.unhealthy_threshold = unhealthy_threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl_ids_shrink is not None:
            result['AclIds'] = self.acl_ids_shrink

        if self.acl_status is not None:
            result['AclStatus'] = self.acl_status

        if self.acl_type is not None:
            result['AclType'] = self.acl_type

        if self.backend_server_port is not None:
            result['BackendServerPort'] = self.backend_server_port

        if self.cookie is not None:
            result['Cookie'] = self.cookie

        if self.cookie_timeout is not None:
            result['CookieTimeout'] = self.cookie_timeout

        if self.description is not None:
            result['Description'] = self.description

        if self.forward_port is not None:
            result['ForwardPort'] = self.forward_port

        if self.health_check is not None:
            result['HealthCheck'] = self.health_check

        if self.health_check_connect_port is not None:
            result['HealthCheckConnectPort'] = self.health_check_connect_port

        if self.health_check_domain is not None:
            result['HealthCheckDomain'] = self.health_check_domain

        if self.health_check_http_code is not None:
            result['HealthCheckHttpCode'] = self.health_check_http_code

        if self.health_check_interval is not None:
            result['HealthCheckInterval'] = self.health_check_interval

        if self.health_check_method is not None:
            result['HealthCheckMethod'] = self.health_check_method

        if self.health_check_timeout is not None:
            result['HealthCheckTimeout'] = self.health_check_timeout

        if self.health_check_uri is not None:
            result['HealthCheckURI'] = self.health_check_uri

        if self.healthy_threshold is not None:
            result['HealthyThreshold'] = self.healthy_threshold

        if self.idle_timeout is not None:
            result['IdleTimeout'] = self.idle_timeout

        if self.listener_forward is not None:
            result['ListenerForward'] = self.listener_forward

        if self.listener_port is not None:
            result['ListenerPort'] = self.listener_port

        if self.load_balancer_id is not None:
            result['LoadBalancerId'] = self.load_balancer_id

        if self.request_timeout is not None:
            result['RequestTimeout'] = self.request_timeout

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler

        if self.server_certificate_id is not None:
            result['ServerCertificateId'] = self.server_certificate_id

        if self.sticky_session_type is not None:
            result['StickySessionType'] = self.sticky_session_type

        if self.unhealthy_threshold is not None:
            result['UnhealthyThreshold'] = self.unhealthy_threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AclIds') is not None:
            self.acl_ids_shrink = m.get('AclIds')

        if m.get('AclStatus') is not None:
            self.acl_status = m.get('AclStatus')

        if m.get('AclType') is not None:
            self.acl_type = m.get('AclType')

        if m.get('BackendServerPort') is not None:
            self.backend_server_port = m.get('BackendServerPort')

        if m.get('Cookie') is not None:
            self.cookie = m.get('Cookie')

        if m.get('CookieTimeout') is not None:
            self.cookie_timeout = m.get('CookieTimeout')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ForwardPort') is not None:
            self.forward_port = m.get('ForwardPort')

        if m.get('HealthCheck') is not None:
            self.health_check = m.get('HealthCheck')

        if m.get('HealthCheckConnectPort') is not None:
            self.health_check_connect_port = m.get('HealthCheckConnectPort')

        if m.get('HealthCheckDomain') is not None:
            self.health_check_domain = m.get('HealthCheckDomain')

        if m.get('HealthCheckHttpCode') is not None:
            self.health_check_http_code = m.get('HealthCheckHttpCode')

        if m.get('HealthCheckInterval') is not None:
            self.health_check_interval = m.get('HealthCheckInterval')

        if m.get('HealthCheckMethod') is not None:
            self.health_check_method = m.get('HealthCheckMethod')

        if m.get('HealthCheckTimeout') is not None:
            self.health_check_timeout = m.get('HealthCheckTimeout')

        if m.get('HealthCheckURI') is not None:
            self.health_check_uri = m.get('HealthCheckURI')

        if m.get('HealthyThreshold') is not None:
            self.healthy_threshold = m.get('HealthyThreshold')

        if m.get('IdleTimeout') is not None:
            self.idle_timeout = m.get('IdleTimeout')

        if m.get('ListenerForward') is not None:
            self.listener_forward = m.get('ListenerForward')

        if m.get('ListenerPort') is not None:
            self.listener_port = m.get('ListenerPort')

        if m.get('LoadBalancerId') is not None:
            self.load_balancer_id = m.get('LoadBalancerId')

        if m.get('RequestTimeout') is not None:
            self.request_timeout = m.get('RequestTimeout')

        if m.get('Scheduler') is not None:
            self.scheduler = m.get('Scheduler')

        if m.get('ServerCertificateId') is not None:
            self.server_certificate_id = m.get('ServerCertificateId')

        if m.get('StickySessionType') is not None:
            self.sticky_session_type = m.get('StickySessionType')

        if m.get('UnhealthyThreshold') is not None:
            self.unhealthy_threshold = m.get('UnhealthyThreshold')

        return self

