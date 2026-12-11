# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class UpdateSatelliteExtensionResponseBody(DaraModel):
    def __init__(
        self,
        config_revision: int = None,
        extension: main_models.UpdateSatelliteExtensionResponseBodyExtension = None,
        request_id: str = None,
    ):
        # The version of the updated extension configuration. You can compare this version with the appliedConfigRevision returned by GetSatelliteExtension to determine whether the machine has applied the configuration.
        self.config_revision = config_revision
        # The updated extension configuration, excluding the running status.
        self.extension = extension
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.extension:
            self.extension.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_revision is not None:
            result['configRevision'] = self.config_revision

        if self.extension is not None:
            result['extension'] = self.extension.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('configRevision') is not None:
            self.config_revision = m.get('configRevision')

        if m.get('extension') is not None:
            temp_model = main_models.UpdateSatelliteExtensionResponseBodyExtension()
            self.extension = temp_model.from_map(m.get('extension'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class UpdateSatelliteExtensionResponseBodyExtension(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        default_tool_mode: str = None,
        description: str = None,
        display_name: str = None,
        enabled: bool = None,
        extension_name: str = None,
        mcp: main_models.UpdateSatelliteExtensionResponseBodyExtensionMcp = None,
        tool_policies: List[main_models.UpdateSatelliteExtensionResponseBodyExtensionToolPolicies] = None,
        type: str = None,
        update_time: str = None,
    ):
        # The creation time. The time is in ISO 8601 format (UTC) and accurate to seconds.
        self.create_time = create_time
        # The mode used for tools that are not listed in toolPolicies. Valid values: auto, hil, and disabled.
        self.default_tool_mode = default_tool_mode
        # The description of the extension. If not set, the value is an empty string.
        self.description = description
        # The display name. If not set, the value is an empty string.
        self.display_name = display_name
        # Indicates whether the extension is enabled.
        self.enabled = enabled
        # The name of the extension.
        self.extension_name = extension_name
        # The connection configuration of the MCP server, including the saved authentication credentials.
        self.mcp = mcp
        # The mode settings for an individual tool.
        self.tool_policies = tool_policies
        # The type of the extension. Currently, the value is mcp.
        self.type = type
        # The last update time. The time is in ISO 8601 format (UTC) and accurate to seconds.
        self.update_time = update_time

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
        if self.create_time is not None:
            result['createTime'] = self.create_time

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

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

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
            temp_model = main_models.UpdateSatelliteExtensionResponseBodyExtensionMcp()
            self.mcp = temp_model.from_map(m.get('mcp'))

        self.tool_policies = []
        if m.get('toolPolicies') is not None:
            for k1 in m.get('toolPolicies'):
                temp_model = main_models.UpdateSatelliteExtensionResponseBodyExtensionToolPolicies()
                self.tool_policies.append(temp_model.from_map(k1))

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class UpdateSatelliteExtensionResponseBodyExtensionToolPolicies(DaraModel):
    def __init__(
        self,
        mode: str = None,
        tool_name: str = None,
    ):
        # The target mode of the tool. Valid values: auto, hil, and disabled.
        self.mode = mode
        # The name of the tool.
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

class UpdateSatelliteExtensionResponseBodyExtensionMcp(DaraModel):
    def __init__(
        self,
        auth: main_models.UpdateSatelliteExtensionResponseBodyExtensionMcpAuth = None,
        headers: Dict[str, str] = None,
        url: str = None,
    ):
        # The authentication configuration for accessing the MCP server.
        self.auth = auth
        # The additional request headers used when connecting to the MCP server. The key is the header name.
        self.headers = headers
        # The URL of the MCP server.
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
            temp_model = main_models.UpdateSatelliteExtensionResponseBodyExtensionMcpAuth()
            self.auth = temp_model.from_map(m.get('auth'))

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class UpdateSatelliteExtensionResponseBodyExtensionMcpAuth(DaraModel):
    def __init__(
        self,
        key_info: Dict[str, str] = None,
        type: str = None,
    ):
        # The authentication information. The saved credentials are returned as-is.
        self.key_info = key_info
        # The authentication method. Valid values: bearer and basic.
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

