# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateHealthCheckTemplateAttributeRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        health_check_codes: List[str] = None,
        health_check_connect_port: int = None,
        health_check_host: str = None,
        health_check_http_version: str = None,
        health_check_interval: int = None,
        health_check_method: str = None,
        health_check_path: str = None,
        health_check_protocol: str = None,
        health_check_template_id: str = None,
        health_check_template_name: str = None,
        health_check_timeout: int = None,
        healthy_threshold: int = None,
        unhealthy_threshold: int = None,
    ):
        # A client token used to ensure the idempotence of the request.
        # 
        # You must generate a unique value on your client for each request. The client token can contain only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the `RequestId` of the request as the `ClientToken`. The `RequestId` of each request is unique.
        self.client_token = client_token
        # Specifies whether to perform a dry run. Valid values:
        # 
        # - **true**: Performs a dry run to check the request. The system checks for required parameters, request syntax, and business constraints without performing the operation. If the request is invalid, an error is returned. If the request is valid, the `DryRunOperation` error code is returned.
        # 
        # - **false** (default): Sends a normal request. If the request is valid, a **2xx HTTP** status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The list of status codes that indicate a healthy state.
        self.health_check_codes = health_check_codes
        # The port used for health checks. Valid values: **0** to **65535**.
        # The default value is **0**, which means the health check uses the backend server\"s port.
        self.health_check_connect_port = health_check_connect_port
        # The domain name used for health checks. Valid values:
        # 
        # - **$SERVER_IP** (default): The private IP of a backend server. If you specify this value or leave the parameter empty, the load balancing service uses the private IP of the backend server for health checks.
        # 
        # - **domain**: A domain name that is 1 to 80 characters long and can contain letters, digits, periods (.), and hyphens (-).
        # 
        # > This parameter takes effect only when the `HealthCheckProtocol` parameter is set to **HTTP** or **HTTPS**.
        self.health_check_host = health_check_host
        # The HTTP version used for health checks.
        # 
        # Valid values: **HTTP1.0** and **HTTP1.1**.
        # 
        # Default value: **HTTP1.1**.
        # 
        # > This parameter takes effect only when the `HealthCheckProtocol` parameter is set to **HTTP** or **HTTPS**.
        self.health_check_http_version = health_check_http_version
        # The interval between health checks, in seconds. Valid values: **1** to **50**. Default value: **2**.
        self.health_check_interval = health_check_interval
        # The method used for health checks. Valid values:
        # 
        # - **HEAD** (default): The default method for health checks on HTTP and HTTPS listeners.
        # 
        # - **GET**: If the response body is larger than 8 KB, it is truncated. This does not affect the health check result.
        # 
        # - **POST**: The default method for health checks on gRPC listeners.
        # 
        # > This parameter takes effect only when the **HealthCheckProtocol** parameter is set to **HTTP**, **HTTPS**, or **gRPC**.
        self.health_check_method = health_check_method
        # The URL used for health checks.
        # 
        # The URL must be 1 to 80 characters long. It can contain letters, digits, hyphens (-), forward slashes (/), periods (.), percent signs (%), question marks (?), number signs (#), ampersands (&), and the following extended characters: `_;~!()*[]@$^:\",+`.
        # 
        # The URL must start with a forward slash (/).
        # 
        # > This parameter takes effect only when the **HealthCheckProtocol** parameter is set to **HTTP**, **HTTPS**, or **gRPC**.
        self.health_check_path = health_check_path
        # The protocol used for health checks. Valid values:
        # 
        # - **HTTP** (default): Checks the health of a backend server by sending an HTTP HEAD or GET request.
        # 
        # - **HTTPS**: Checks the health of a backend server by sending an HTTPS HEAD or GET request. HTTPS is more secure than HTTP because it encrypts data.
        # 
        # - **TCP**: Checks if a backend server port is reachable by sending a TCP SYN packet.
        # 
        # - **gRPC**: Checks the health of a backend server by sending a POST or GET request.
        self.health_check_protocol = health_check_protocol
        # The health check template ID.
        # 
        # This parameter is required.
        self.health_check_template_id = health_check_template_id
        # The name of the health check template.
        # 
        # The name must be 2 to 128 characters long, start with a letter, a Chinese character, or a digit, and can contain letters, Chinese characters, digits, periods (.), underscores (_), hyphens (-), and spaces.
        self.health_check_template_name = health_check_template_name
        # The timeout period, in seconds, for a health check response. A health check fails if a backend server does not respond within this period.
        # 
        # Valid values: **1** to **300**. Default value: **5**.
        self.health_check_timeout = health_check_timeout
        # The number of consecutive successful health checks required to change a backend server\"s status from **unhealthy** to **healthy**.
        # 
        # Valid values: **2** to **10**.
        # 
        # Default value: **3**.
        self.healthy_threshold = healthy_threshold
        # The number of consecutive failed health checks required to change a backend server\"s status from **healthy** to **unhealthy**.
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
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.health_check_codes is not None:
            result['HealthCheckCodes'] = self.health_check_codes

        if self.health_check_connect_port is not None:
            result['HealthCheckConnectPort'] = self.health_check_connect_port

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

        if self.health_check_template_id is not None:
            result['HealthCheckTemplateId'] = self.health_check_template_id

        if self.health_check_template_name is not None:
            result['HealthCheckTemplateName'] = self.health_check_template_name

        if self.health_check_timeout is not None:
            result['HealthCheckTimeout'] = self.health_check_timeout

        if self.healthy_threshold is not None:
            result['HealthyThreshold'] = self.healthy_threshold

        if self.unhealthy_threshold is not None:
            result['UnhealthyThreshold'] = self.unhealthy_threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('HealthCheckCodes') is not None:
            self.health_check_codes = m.get('HealthCheckCodes')

        if m.get('HealthCheckConnectPort') is not None:
            self.health_check_connect_port = m.get('HealthCheckConnectPort')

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

        if m.get('HealthCheckTemplateId') is not None:
            self.health_check_template_id = m.get('HealthCheckTemplateId')

        if m.get('HealthCheckTemplateName') is not None:
            self.health_check_template_name = m.get('HealthCheckTemplateName')

        if m.get('HealthCheckTimeout') is not None:
            self.health_check_timeout = m.get('HealthCheckTimeout')

        if m.get('HealthyThreshold') is not None:
            self.healthy_threshold = m.get('HealthyThreshold')

        if m.get('UnhealthyThreshold') is not None:
            self.unhealthy_threshold = m.get('UnhealthyThreshold')

        return self

