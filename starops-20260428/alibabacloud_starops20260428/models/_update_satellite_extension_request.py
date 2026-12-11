# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class UpdateSatelliteExtensionRequest(DaraModel):
    def __init__(
        self,
        default_tool_mode: str = None,
        description: str = None,
        display_name: str = None,
        enabled: bool = None,
        extension_name: str = None,
        mcp: main_models.UpdateSatelliteExtensionRequestMcp = None,
        tool_policies: List[main_models.UpdateSatelliteExtensionRequestToolPolicies] = None,
        type: str = None,
    ):
        # The mode used for tools that are not listed in toolPolicies, including tools added to the MCP server later. Valid values: auto (automatic execution), hil (manual confirmation required before each execution), and disabled (unavailable). If this parameter is not provided, it is restored to the default value disabled.
        self.default_tool_mode = default_tool_mode
        # The description of the extension. The description can be up to 1,024 bytes in length. If this parameter is not provided, it is restored to the default value, which is an empty string.
        self.description = description
        # The display name. The name can be up to 512 bytes in length. If this parameter is not provided, it is restored to the default value, which is an empty string.
        self.display_name = display_name
        # Specifies whether to enable the extension. If this parameter is not provided, it is restored to the default value true. If this parameter is set to false, the machine stops the extension.
        self.enabled = enabled
        # The name of the extension. This parameter is optional. If provided, it must be the same as the extensionName in the path.
        self.extension_name = extension_name
        # The connection configuration of the MCP server. This parameter is required when the extension type is mcp. Currently, only HTTP (Streamable HTTP or HTTP+SSE) connections are supported. The protocol version and transport method are automatically identified. This parameter can only contain the url, headers, and auth fields.
        self.mcp = mcp
        # The mode settings for individual tools. A maximum of 256 items are allowed. This parameter replaces the original list as a whole. The list can include tools that are not in the current tool catalog. If this parameter is not provided, the original list is cleared.
        self.tool_policies = tool_policies
        # The type of the extension. This parameter is optional. If provided, it must be the same as the type specified when the extension was created.
        self.type = type

    def validate(self):
        if self.mcp:
            self.mcp.validate()
        if self.tool_policies:
            for v1 in self.tool_policies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_tool_mode is not None:
            result['defaultToolMode'] = self.default_tool_mode

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.extension_name is not None:
            result['extensionName'] = self.extension_name

        if self.mcp is not None:
            result['mcp'] = self.mcp.to_map()

        result['toolPolicies'] = []
        if self.tool_policies is not None:
            for k1 in self.tool_policies:
                result['toolPolicies'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('defaultToolMode') is not None:
            self.default_tool_mode = m.get('defaultToolMode')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('extensionName') is not None:
            self.extension_name = m.get('extensionName')

        if m.get('mcp') is not None:
            temp_model = main_models.UpdateSatelliteExtensionRequestMcp()
            self.mcp = temp_model.from_map(m.get('mcp'))

        self.tool_policies = []
        if m.get('toolPolicies') is not None:
            for k1 in m.get('toolPolicies'):
                temp_model = main_models.UpdateSatelliteExtensionRequestToolPolicies()
                self.tool_policies.append(temp_model.from_map(k1))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class UpdateSatelliteExtensionRequestToolPolicies(DaraModel):
    def __init__(
        self,
        mode: str = None,
        tool_name: str = None,
    ):
        # The mode of the tool. Valid values: auto (automatic execution), hil (manual confirmation required before each execution), and disabled (unavailable).
        # 
        # This parameter is required.
        self.mode = mode
        # The name of the tool. The name is obtained from the tool catalog returned by FetchSatelliteExtensionTools. The name cannot be empty, can be up to 256 bytes in length, cannot contain control characters, and cannot be repeated in the list.
        # 
        # This parameter is required.
        self.tool_name = tool_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['mode'] = self.mode

        if self.tool_name is not None:
            result['toolName'] = self.tool_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('toolName') is not None:
            self.tool_name = m.get('toolName')

        return self

class UpdateSatelliteExtensionRequestMcp(DaraModel):
    def __init__(
        self,
        auth: main_models.UpdateSatelliteExtensionRequestMcpAuth = None,
        headers: Dict[str, str] = None,
        url: str = None,
    ):
        # The authentication configuration for accessing the MCP server. If this parameter is not provided or the type is an empty string, no authentication is performed. If this parameter and the Authorization header are configured at the same time, the authentication information generated by this parameter prevails. If this parameter is not provided, the original authentication configuration is cleared.
        self.auth = auth
        # The additional request headers used when connecting to the MCP server. The key is the header name and the value is the header value. The name must conform to the HTTP token syntax, is case-insensitive, and cannot be repeated. A maximum of 16 headers are allowed, excluding Authorization. A single name can be up to 64 bytes in length, and a single value can be up to 4 KiB in length. The total size of the name and value cannot exceed 8 KiB, including Authorization. You cannot set the Host, Content-Length, Content-Type, Accept, Connection, Transfer-Encoding, Mcp-Session-Id, MCP-Protocol-Version, Mcp-Method, and Mcp-Name headers, or headers that start with Mcp-Param-. If this parameter is not provided, the original request headers are cleared.
        self.headers = headers
        # The URL of the MCP server. This parameter is required when the extension type is mcp. The URL must be an absolute URL that starts with http:// or https:// in lowercase. The URL can be up to 2,048 bytes in length and cannot contain user information (user:pass@) or fragments (#). Credentials must be placed in auth or headers.
        self.url = url

    def validate(self):
        if self.auth:
            self.auth.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth is not None:
            result['auth'] = self.auth.to_map()

        if self.headers is not None:
            result['headers'] = self.headers

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('auth') is not None:
            temp_model = main_models.UpdateSatelliteExtensionRequestMcpAuth()
            self.auth = temp_model.from_map(m.get('auth'))

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class UpdateSatelliteExtensionRequestMcpAuth(DaraModel):
    def __init__(
        self,
        key_info: Dict[str, str] = None,
        type: str = None,
    ):
        # The authentication information. The keys cannot be repeated. If type is bearer, this parameter must contain token. The token cannot be empty or contain only whitespace characters, and cannot contain control characters. The token can include or exclude the Bearer prefix. If type is basic, this parameter must contain username and password. The username cannot be empty and cannot contain colons (:) or control characters. The password cannot be empty or contain only whitespace characters. Other keys do not participate in authentication and are saved and returned as-is.
        self.key_info = key_info
        # The authentication method. Valid values: bearer and basic. The value is case-insensitive. If the value is an empty string, no authentication is performed, and keyInfo must be empty.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key_info is not None:
            result['keyInfo'] = self.key_info

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('keyInfo') is not None:
            self.key_info = m.get('keyInfo')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

