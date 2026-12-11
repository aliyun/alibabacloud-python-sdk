# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class ListSatelliteExtensionsResponseBody(DaraModel):
    def __init__(
        self,
        applied_config_revision: int = None,
        config_revision: int = None,
        extensions: List[main_models.ListSatelliteExtensionsResponseBodyExtensions] = None,
        machine_id: str = None,
        machine_presence: str = None,
        reported_at: str = None,
        request_id: str = None,
        sync_status: str = None,
    ):
        # The latest applied configuration version reported by the machine. The value is 0 if no report is received.
        self.applied_config_revision = applied_config_revision
        # The current extension configuration version of the environment agent. The version increases when any extension is created, updated, deleted, or rechecked.
        self.config_revision = config_revision
        # All extensions under the environment agent, sorted by extensionName. Each environment agent supports up to 16 extensions.
        self.extensions = extensions
        # The ID of the currently bound machine. The value is an empty string if no machine is bound.
        self.machine_id = machine_id
        # Indicates whether the currently bound machine is online. Valid values:
        # - ONLINE: The machine is online.
        # - OFFLINE: The machine is offline.
        # - UNKNOWN: The status is unknown. This value is returned when no machine is bound or the online status is temporarily unavailable. The machine may be offline even if the syncStatus is SYNCED. Refer to this field for confirmation.
        self.machine_presence = machine_presence
        # The time when the machine last reported the extension status. The time is in ISO 8601 format (UTC) and accurate to seconds. The value is an empty string if no report is received.
        self.reported_at = reported_at
        # The request ID.
        self.request_id = request_id
        # The configuration synchronization status. Valid values:
        # - SYNCED: The machine has applied the current configuration.
        # - PENDING: The configuration is waiting to be applied by the machine.
        # - OFFLINE: The machine is offline.
        # - NO_MACHINE: No machine is bound.
        self.sync_status = sync_status

    def validate(self):
        if self.extensions:
            for v1 in self.extensions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.applied_config_revision is not None:
            result['appliedConfigRevision'] = self.applied_config_revision

        if self.config_revision is not None:
            result['configRevision'] = self.config_revision

        result['extensions'] = []
        if self.extensions is not None:
            for k1 in self.extensions:
                result['extensions'].append(k1.to_map() if k1 else None)

        if self.machine_id is not None:
            result['machineId'] = self.machine_id

        if self.machine_presence is not None:
            result['machinePresence'] = self.machine_presence

        if self.reported_at is not None:
            result['reportedAt'] = self.reported_at

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.sync_status is not None:
            result['syncStatus'] = self.sync_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appliedConfigRevision') is not None:
            self.applied_config_revision = m.get('appliedConfigRevision')

        if m.get('configRevision') is not None:
            self.config_revision = m.get('configRevision')

        self.extensions = []
        if m.get('extensions') is not None:
            for k1 in m.get('extensions'):
                temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensions()
                self.extensions.append(temp_model.from_map(k1))

        if m.get('machineId') is not None:
            self.machine_id = m.get('machineId')

        if m.get('machinePresence') is not None:
            self.machine_presence = m.get('machinePresence')

        if m.get('reportedAt') is not None:
            self.reported_at = m.get('reportedAt')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('syncStatus') is not None:
            self.sync_status = m.get('syncStatus')

        return self

class ListSatelliteExtensionsResponseBodyExtensions(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        default_tool_mode: str = None,
        description: str = None,
        display_name: str = None,
        enabled: bool = None,
        extension_name: str = None,
        mcp: main_models.ListSatelliteExtensionsResponseBodyExtensionsMcp = None,
        state: main_models.ListSatelliteExtensionsResponseBodyExtensionsState = None,
        tool_policies: List[main_models.ListSatelliteExtensionsResponseBodyExtensionsToolPolicies] = None,
        type: str = None,
        update_time: str = None,
    ):
        # The creation time. The time is in ISO 8601 format (UTC) and accurate to seconds.
        self.create_time = create_time
        # The mode used for tools not listed in toolPolicies. Valid values:
        # - auto: Automatic mode.
        # - hil: Human-in-the-loop mode.
        # - disabled: Disabled mode.
        self.default_tool_mode = default_tool_mode
        # The description of the extension. The value is an empty string if not set.
        self.description = description
        # The display name. The value is an empty string if not set.
        self.display_name = display_name
        # Specifies whether the extension is enabled.
        self.enabled = enabled
        # The name of the extension.
        self.extension_name = extension_name
        # The connection configuration of the MCP server, including the saved authentication credentials.
        self.mcp = mcp
        # The running status of the extension. The status is asynchronously reported by the machine and may lag behind the current configuration. To determine whether the current configuration is applied, refer to appliedConfigRevision. The value is an empty object if the machine has not reported the extension.
        self.state = state
        # The mode settings for individual tools.
        self.tool_policies = tool_policies
        # The type of the extension. The current valid value is mcp.
        self.type = type
        # The last update time. The time is in ISO 8601 format (UTC) and accurate to seconds.
        self.update_time = update_time

    def validate(self):
        if self.mcp:
            self.mcp.validate()
        if self.state:
            self.state.validate()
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

        if self.state is not None:
            result['state'] = self.state.to_map()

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
            temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsMcp()
            self.mcp = temp_model.from_map(m.get('mcp'))

        if m.get('state') is not None:
            temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsState()
            self.state = temp_model.from_map(m.get('state'))

        self.tool_policies = []
        if m.get('toolPolicies') is not None:
            for k1 in m.get('toolPolicies'):
                temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsToolPolicies()
                self.tool_policies.append(temp_model.from_map(k1))

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class ListSatelliteExtensionsResponseBodyExtensionsToolPolicies(DaraModel):
    def __init__(
        self,
        mode: str = None,
        tool_name: str = None,
    ):
        # The target mode for the tool. Valid values:
        # - auto: Automatic mode.
        # - hil: Human-in-the-loop mode.
        # - disabled: Disabled mode.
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

class ListSatelliteExtensionsResponseBodyExtensionsState(DaraModel):
    def __init__(
        self,
        catalog_at: str = None,
        error_code: str = None,
        error_message: str = None,
        mcp: main_models.ListSatelliteExtensionsResponseBodyExtensionsStateMcp = None,
        skipped_tools: List[main_models.ListSatelliteExtensionsResponseBodyExtensionsStateSkippedTools] = None,
        stage: str = None,
        status: str = None,
        tools: List[main_models.ListSatelliteExtensionsResponseBodyExtensionsStateTools] = None,
    ):
        # The time when the tool catalog was last successfully read. The time is in ISO 8601 format (UTC) and accurate to seconds. The value is an empty string if the catalog has never been successfully read.
        self.catalog_at = catalog_at
        # The error code. The value is an empty string if no error occurs.
        self.error_code = error_code
        # The error message. The message is in English, up to 2 KiB in size, and credentials are replaced with ***. Callers should not parse the content. The value is an empty string if no error occurs.
        self.error_message = error_message
        # The connection information of the MCP server. This information is for display purposes only.
        self.mcp = mcp
        # The skipped tools.
        self.skipped_tools = skipped_tools
        # The current stage. Valid values:
        # - CONFIG: The configuration stage.
        # - START: The start stage.
        # - INITIALIZE: The initialization stage.
        # - LIST_TOOLS: The tool listing stage.
        # When the status is STARTING, this field indicates the current stage. When the status is ERROR, this field indicates the failed stage. For other statuses, the value is an empty string.
        self.stage = stage
        # The running status. Valid values:
        # - STARTING: The extension is connecting.
        # - READY: The extension is ready.
        # - ERROR: An error occurred.
        # - DISABLED: The extension is disabled.
        # - UNSUPPORTED_TYPE: The machine does not support the extension type.
        self.status = status
        # The tool catalog that was last successfully read. The catalog may be outdated if the status is not READY. Refer to catalogAt for the actual time.
        self.tools = tools

    def validate(self):
        if self.mcp:
            self.mcp.validate()
        if self.skipped_tools:
            for v1 in self.skipped_tools:
                 if v1:
                    v1.validate()
        if self.tools:
            for v1 in self.tools:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_at is not None:
            result['catalogAt'] = self.catalog_at

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.mcp is not None:
            result['mcp'] = self.mcp.to_map()

        result['skippedTools'] = []
        if self.skipped_tools is not None:
            for k1 in self.skipped_tools:
                result['skippedTools'].append(k1.to_map() if k1 else None)

        if self.stage is not None:
            result['stage'] = self.stage

        if self.status is not None:
            result['status'] = self.status

        result['tools'] = []
        if self.tools is not None:
            for k1 in self.tools:
                result['tools'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('catalogAt') is not None:
            self.catalog_at = m.get('catalogAt')

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('mcp') is not None:
            temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsStateMcp()
            self.mcp = temp_model.from_map(m.get('mcp'))

        self.skipped_tools = []
        if m.get('skippedTools') is not None:
            for k1 in m.get('skippedTools'):
                temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsStateSkippedTools()
                self.skipped_tools.append(temp_model.from_map(k1))

        if m.get('stage') is not None:
            self.stage = m.get('stage')

        if m.get('status') is not None:
            self.status = m.get('status')

        self.tools = []
        if m.get('tools') is not None:
            for k1 in m.get('tools'):
                temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsStateTools()
                self.tools.append(temp_model.from_map(k1))

        return self

class ListSatelliteExtensionsResponseBodyExtensionsStateTools(DaraModel):
    def __init__(
        self,
        effective_mode: str = None,
        name: str = None,
        tool_json: str = None,
    ):
        # The effective mode of the tool. Valid values:
        # - auto: Automatic mode.
        # - hil: Human-in-the-loop mode.
        # - disabled: Disabled mode.
        self.effective_mode = effective_mode
        # The name of the tool.
        self.name = name
        # The tool definition, which is the JSON text of the MCP Tool object. Numbers should be preserved as-is during parsing.
        self.tool_json = tool_json

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.effective_mode is not None:
            result['effectiveMode'] = self.effective_mode

        if self.name is not None:
            result['name'] = self.name

        if self.tool_json is not None:
            result['toolJson'] = self.tool_json

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('effectiveMode') is not None:
            self.effective_mode = m.get('effectiveMode')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('toolJson') is not None:
            self.tool_json = m.get('toolJson')

        return self

class ListSatelliteExtensionsResponseBodyExtensionsStateSkippedTools(DaraModel):
    def __init__(
        self,
        name: str = None,
        reason: str = None,
    ):
        # The name of the tool.
        self.name = name
        # The reason why the tool is not provided. Valid values:
        # - TASK_REQUIRED: A task is required.
        # - INVALID_X_MCP_HEADER: The X-MCP header is invalid.
        # - DUPLICATE_NAME: The name is duplicated.
        # - INVALID_NAME: The name is invalid.
        # - TOO_LARGE: The tool is too large.
        self.reason = reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.reason is not None:
            result['reason'] = self.reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        return self

class ListSatelliteExtensionsResponseBodyExtensionsStateMcp(DaraModel):
    def __init__(
        self,
        protocol_version: str = None,
        server_info: main_models.ListSatelliteExtensionsResponseBodyExtensionsStateMcpServerInfo = None,
        transport: str = None,
    ):
        # The actual MCP protocol version used.
        self.protocol_version = protocol_version
        # The service information self-reported by the MCP server.
        self.server_info = server_info
        # The actual transport method used. Valid values:
        # - streamable-http: Streamable HTTP.
        # - sse: Server-Sent Events.
        self.transport = transport

    def validate(self):
        if self.server_info:
            self.server_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.protocol_version is not None:
            result['protocolVersion'] = self.protocol_version

        if self.server_info is not None:
            result['serverInfo'] = self.server_info.to_map()

        if self.transport is not None:
            result['transport'] = self.transport

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('protocolVersion') is not None:
            self.protocol_version = m.get('protocolVersion')

        if m.get('serverInfo') is not None:
            temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsStateMcpServerInfo()
            self.server_info = temp_model.from_map(m.get('serverInfo'))

        if m.get('transport') is not None:
            self.transport = m.get('transport')

        return self

class ListSatelliteExtensionsResponseBodyExtensionsStateMcpServerInfo(DaraModel):
    def __init__(
        self,
        name: str = None,
        version: str = None,
    ):
        # The name of the MCP server.
        self.name = name
        # The version of the MCP server.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class ListSatelliteExtensionsResponseBodyExtensionsMcp(DaraModel):
    def __init__(
        self,
        auth: main_models.ListSatelliteExtensionsResponseBodyExtensionsMcpAuth = None,
        headers: Dict[str, str] = None,
        url: str = None,
    ):
        # The authentication configuration for accessing the MCP server.
        self.auth = auth
        # The additional request headers added when connecting to the MCP server. The key is the request header name.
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
            temp_model = main_models.ListSatelliteExtensionsResponseBodyExtensionsMcpAuth()
            self.auth = temp_model.from_map(m.get('auth'))

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class ListSatelliteExtensionsResponseBodyExtensionsMcpAuth(DaraModel):
    def __init__(
        self,
        key_info: Dict[str, str] = None,
        type: str = None,
    ):
        # The authentication information. The saved credentials are returned as-is.
        self.key_info = key_info
        # The authentication method. Valid values:
        # - bearer: Bearer authentication.
        # - basic: Basic authentication.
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

