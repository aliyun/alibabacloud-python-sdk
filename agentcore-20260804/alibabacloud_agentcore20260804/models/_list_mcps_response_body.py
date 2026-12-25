# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListMcpsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListMcpsResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The business status code.
        self.code = code
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The list data.
        self.items = items
        # The maximum number of entries to return per page.
        self.max_results = max_results
        # The response message.
        self.message = message
        # The pagination token for the next page.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of records.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListMcpsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMcpsResponseBodyItems(DaraModel):
    def __init__(
        self,
        addresses: List[str] = None,
        applied_revision: int = None,
        applied_virtual_config: main_models.ListMcpsResponseBodyItemsAppliedVirtualConfig = None,
        auth: main_models.ListMcpsResponseBodyItemsAuth = None,
        backend_mcp_protocol: str = None,
        created_at: str = None,
        custom_tags: List[str] = None,
        deployment_config: main_models.ListMcpsResponseBodyItemsDeploymentConfig = None,
        description: str = None,
        endpoint: str = None,
        function_name: str = None,
        last_validation_id: str = None,
        last_validation_status: str = None,
        market_source: main_models.ListMcpsResponseBodyItemsMarketSource = None,
        mcp_server_id: str = None,
        name: str = None,
        official_tag: str = None,
        operation: main_models.ListMcpsResponseBodyItemsOperation = None,
        operation_task_id: str = None,
        origin_probe: main_models.ListMcpsResponseBodyItemsOriginProbe = None,
        origin_protocol_version: str = None,
        permission_mode: str = None,
        protocol: str = None,
        resolved_image_uri: str = None,
        revision: int = None,
        source_count: int = None,
        status: str = None,
        status_reason: str = None,
        status_reason_code: str = None,
        swagger_config: str = None,
        tool_count: int = None,
        type: str = None,
        updated_at: str = None,
        usage_active: bool = None,
        virtual_config: main_models.ListMcpsResponseBodyItemsVirtualConfig = None,
    ):
        # The list of MCP service addresses.
        self.addresses = addresses
        # The applied revision number.
        self.applied_revision = applied_revision
        # The applied sources and tool selection. This field is returned only when includeVirtualConfig is set to true.
        self.applied_virtual_config = applied_virtual_config
        # The backend authentication configuration. The enabled field specifies whether the configuration is enabled. The directProxy field specifies custom authentication headers for the direct proxy. The httpToMcp field specifies the list of OpenAPI credentials for HTTP_TO_MCP.
        self.auth = auth
        # The saved legacy or modern backend policy, which is separate from the transport indicated by protocol and does not indicate verification. This field is not saved for newly created CODE_PACKAGE. For historical CODE_PACKAGE, the existing value does not control Function Compute session affinity or gateway protocol. For the actual protocol, refer to OriginProbe.LastResult.ActualConfiguration.BackendMcpProtocol. Returns null for historically unspecified values and HTTP_TO_MCP.
        self.backend_mcp_protocol = backend_mcp_protocol
        # The time when the MCP was created, in ISO 8601 UTC format.
        self.created_at = created_at
        # The custom tags. Multiple tags are supported.
        self.custom_tags = custom_tags
        # The deployment configuration for code-deployed MCP.
        self.deployment_config = deployment_config
        # The description.
        self.description = description
        # The MCP endpoint that can be invoked by users or agents. This field is empty before the deployment is completed.
        self.endpoint = endpoint
        # The name of the Function Compute function corresponding to the CODE_PACKAGE MCP. This field is empty before deployment is complete or for other MCP types.
        self.function_name = function_name
        # The ID of the most recent tool validation for the current target assembly.
        self.last_validation_id = last_validation_id
        # The validation status of the current target assembly. Valid values: PENDING, RUNNING, PAUSED, COMPLETED, PARTIAL_FAILED, FAILED, and CANCELED. After a batch task is completed, the status is determined as COMPLETED or PARTIAL_FAILED based on the result of the current MCP. To view details, call the GetMcp operation.
        self.last_validation_status = last_validation_status
        # The MCP source marketplace template.
        self.market_source = market_source
        # The MCP service ID.
        self.mcp_server_id = mcp_server_id
        # The name.
        self.name = name
        # The official usage tag, which is managed by the server.
        self.official_tag = official_tag
        # Reuses the read-only progress of existing release tasks. It does not change the primary status of the resource and is empty when there is no historical operation information.
        self.operation = operation
        # The ID of the most recent virtual MCP publish task. You can use this ID to query and locate asynchronous publish results.
        self.operation_task_id = operation_task_id
        # Returns the minimal origin verification summary of the most recent task only for code deployment. It is empty for direct proxy and HTTP-to-MCP. Queries do not trigger probing.
        self.origin_probe = origin_probe
        # The optional saved origin MCP protocol date display metadata in YYYY-MM-DD format. It can be specified during creation and modified during updates. If omitted during an update, the current value is retained. It is only used for saving and displaying information. It is not a software version, does not restrict the external gateway protocol, does not control backend requests, and does not indicate that real-time verification has passed. Returns null if omitted during creation and not updated, historically missing, or HTTP_TO_MCP. No default value.
        self.origin_protocol_version = origin_protocol_version
        # The access permission mode. PUBLIC indicates public access. CONTROLLED indicates access controlled by permission rules.
        self.permission_mode = permission_mode
        # The MCP protocol.
        self.protocol = protocol
        # Read-only. Records the image address and digest read from Function Compute (FC) for the current active deployment. The deployment still uses the tag in deploymentConfig.containerConfiguration.image. This field is not used as a deployment input parameter. This field is empty when the deployment is not yet active or the image digest is not obtained.
        self.resolved_image_uri = resolved_image_uri
        # The target revision number.
        self.revision = revision
        # The number of selected sources.
        self.source_count = source_count
        # The status.
        self.status = status
        # The reason for the status.
        self.status_reason = status_reason
        # The security reason code for the virtual MCP publish failure.
        self.status_reason_code = status_reason_code
        # The Swagger configuration.
        self.swagger_config = swagger_config
        # The number of selected tools.
        self.tool_count = tool_count
        # The type.
        self.type = type
        # The time when the MCP was last updated, in ISO 8601 UTC format.
        self.updated_at = updated_at
        # Indicates whether the MCP is still subject to the usage constraints of the official template.
        self.usage_active = usage_active
        # The target sources and tool selection. This field is returned only when includeVirtualConfig is set to true.
        self.virtual_config = virtual_config

    def validate(self):
        if self.applied_virtual_config:
            self.applied_virtual_config.validate()
        if self.auth:
            self.auth.validate()
        if self.deployment_config:
            self.deployment_config.validate()
        if self.market_source:
            self.market_source.validate()
        if self.operation:
            self.operation.validate()
        if self.origin_probe:
            self.origin_probe.validate()
        if self.virtual_config:
            self.virtual_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addresses is not None:
            result['addresses'] = self.addresses

        if self.applied_revision is not None:
            result['appliedRevision'] = self.applied_revision

        if self.applied_virtual_config is not None:
            result['appliedVirtualConfig'] = self.applied_virtual_config.to_map()

        if self.auth is not None:
            result['auth'] = self.auth.to_map()

        if self.backend_mcp_protocol is not None:
            result['backendMcpProtocol'] = self.backend_mcp_protocol

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.custom_tags is not None:
            result['customTags'] = self.custom_tags

        if self.deployment_config is not None:
            result['deploymentConfig'] = self.deployment_config.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.endpoint is not None:
            result['endpoint'] = self.endpoint

        if self.function_name is not None:
            result['functionName'] = self.function_name

        if self.last_validation_id is not None:
            result['lastValidationId'] = self.last_validation_id

        if self.last_validation_status is not None:
            result['lastValidationStatus'] = self.last_validation_status

        if self.market_source is not None:
            result['marketSource'] = self.market_source.to_map()

        if self.mcp_server_id is not None:
            result['mcpServerId'] = self.mcp_server_id

        if self.name is not None:
            result['name'] = self.name

        if self.official_tag is not None:
            result['officialTag'] = self.official_tag

        if self.operation is not None:
            result['operation'] = self.operation.to_map()

        if self.operation_task_id is not None:
            result['operationTaskId'] = self.operation_task_id

        if self.origin_probe is not None:
            result['originProbe'] = self.origin_probe.to_map()

        if self.origin_protocol_version is not None:
            result['originProtocolVersion'] = self.origin_protocol_version

        if self.permission_mode is not None:
            result['permissionMode'] = self.permission_mode

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.resolved_image_uri is not None:
            result['resolvedImageUri'] = self.resolved_image_uri

        if self.revision is not None:
            result['revision'] = self.revision

        if self.source_count is not None:
            result['sourceCount'] = self.source_count

        if self.status is not None:
            result['status'] = self.status

        if self.status_reason is not None:
            result['statusReason'] = self.status_reason

        if self.status_reason_code is not None:
            result['statusReasonCode'] = self.status_reason_code

        if self.swagger_config is not None:
            result['swaggerConfig'] = self.swagger_config

        if self.tool_count is not None:
            result['toolCount'] = self.tool_count

        if self.type is not None:
            result['type'] = self.type

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.usage_active is not None:
            result['usageActive'] = self.usage_active

        if self.virtual_config is not None:
            result['virtualConfig'] = self.virtual_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addresses') is not None:
            self.addresses = m.get('addresses')

        if m.get('appliedRevision') is not None:
            self.applied_revision = m.get('appliedRevision')

        if m.get('appliedVirtualConfig') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsAppliedVirtualConfig()
            self.applied_virtual_config = temp_model.from_map(m.get('appliedVirtualConfig'))

        if m.get('auth') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsAuth()
            self.auth = temp_model.from_map(m.get('auth'))

        if m.get('backendMcpProtocol') is not None:
            self.backend_mcp_protocol = m.get('backendMcpProtocol')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('customTags') is not None:
            self.custom_tags = m.get('customTags')

        if m.get('deploymentConfig') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfig()
            self.deployment_config = temp_model.from_map(m.get('deploymentConfig'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')

        if m.get('functionName') is not None:
            self.function_name = m.get('functionName')

        if m.get('lastValidationId') is not None:
            self.last_validation_id = m.get('lastValidationId')

        if m.get('lastValidationStatus') is not None:
            self.last_validation_status = m.get('lastValidationStatus')

        if m.get('marketSource') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsMarketSource()
            self.market_source = temp_model.from_map(m.get('marketSource'))

        if m.get('mcpServerId') is not None:
            self.mcp_server_id = m.get('mcpServerId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('officialTag') is not None:
            self.official_tag = m.get('officialTag')

        if m.get('operation') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsOperation()
            self.operation = temp_model.from_map(m.get('operation'))

        if m.get('operationTaskId') is not None:
            self.operation_task_id = m.get('operationTaskId')

        if m.get('originProbe') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsOriginProbe()
            self.origin_probe = temp_model.from_map(m.get('originProbe'))

        if m.get('originProtocolVersion') is not None:
            self.origin_protocol_version = m.get('originProtocolVersion')

        if m.get('permissionMode') is not None:
            self.permission_mode = m.get('permissionMode')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('resolvedImageUri') is not None:
            self.resolved_image_uri = m.get('resolvedImageUri')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('sourceCount') is not None:
            self.source_count = m.get('sourceCount')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('statusReason') is not None:
            self.status_reason = m.get('statusReason')

        if m.get('statusReasonCode') is not None:
            self.status_reason_code = m.get('statusReasonCode')

        if m.get('swaggerConfig') is not None:
            self.swagger_config = m.get('swaggerConfig')

        if m.get('toolCount') is not None:
            self.tool_count = m.get('toolCount')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('usageActive') is not None:
            self.usage_active = m.get('usageActive')

        if m.get('virtualConfig') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsVirtualConfig()
            self.virtual_config = temp_model.from_map(m.get('virtualConfig'))

        return self

class ListMcpsResponseBodyItemsVirtualConfig(DaraModel):
    def __init__(
        self,
        sources: List[main_models.ListMcpsResponseBodyItemsVirtualConfigSources] = None,
    ):
        # The source MCPs selected for the virtual MCP. This field is required for virtual MCPs. Specify 1 to 10 different source MCPs.
        self.sources = sources

    def validate(self):
        if self.sources:
            for v1 in self.sources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['sources'] = []
        if self.sources is not None:
            for k1 in self.sources:
                result['sources'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.sources = []
        if m.get('sources') is not None:
            for k1 in m.get('sources'):
                temp_model = main_models.ListMcpsResponseBodyItemsVirtualConfigSources()
                self.sources.append(temp_model.from_map(k1))

        return self

class ListMcpsResponseBodyItemsVirtualConfigSources(DaraModel):
    def __init__(
        self,
        mcp_server_id: str = None,
        tools: List[main_models.ListMcpsResponseBodyItemsVirtualConfigSourcesTools] = None,
    ):
        # The source MCP ID in the current workspace. This field is required for virtual MCPs.
        self.mcp_server_id = mcp_server_id
        # The manually selected tools. This field is required for virtual MCPs. Specify at least one tool per source and up to 100 tools across all sources.
        self.tools = tools

    def validate(self):
        if self.tools:
            for v1 in self.tools:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mcp_server_id is not None:
            result['mcpServerId'] = self.mcp_server_id

        result['tools'] = []
        if self.tools is not None:
            for k1 in self.tools:
                result['tools'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mcpServerId') is not None:
            self.mcp_server_id = m.get('mcpServerId')

        self.tools = []
        if m.get('tools') is not None:
            for k1 in m.get('tools'):
                temp_model = main_models.ListMcpsResponseBodyItemsVirtualConfigSourcesTools()
                self.tools.append(temp_model.from_map(k1))

        return self

class ListMcpsResponseBodyItemsVirtualConfigSourcesTools(DaraModel):
    def __init__(
        self,
        expected_digest: str = None,
        name: str = None,
    ):
        # The definition digest obtained from the ListMcpTools operation or validation results of the source MCP. This field is required for virtual MCPs. The client must pass this value back as is without calculating it. It is used only to manually update the validation baseline and does not freeze the runtime schema.
        self.expected_digest = expected_digest
        # The name of the source tool. This field is required for virtual MCPs.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expected_digest is not None:
            result['expectedDigest'] = self.expected_digest

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expectedDigest') is not None:
            self.expected_digest = m.get('expectedDigest')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class ListMcpsResponseBodyItemsOriginProbe(DaraModel):
    def __init__(
        self,
        last_result: main_models.ListMcpsResponseBodyItemsOriginProbeLastResult = None,
    ):
        # Returned only for CODE_PACKAGE. It is cleared when a new task starts and is empty if no verification has been performed or if the old task did not perform verification. If a subsequent release fails, this summary is retained, which does not indicate real-time health or the active version status.
        self.last_result = last_result

    def validate(self):
        if self.last_result:
            self.last_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.last_result is not None:
            result['lastResult'] = self.last_result.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('lastResult') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsOriginProbeLastResult()
            self.last_result = temp_model.from_map(m.get('lastResult'))

        return self

class ListMcpsResponseBodyItemsOriginProbeLastResult(DaraModel):
    def __init__(
        self,
        actual_configuration: main_models.ListMcpsResponseBodyItemsOriginProbeLastResultActualConfiguration = None,
        error: main_models.ListMcpsResponseBodyItemsOriginProbeLastResultError = None,
        probed_at: str = None,
        stage: str = None,
        status: str = None,
    ):
        # The actual configuration confirmed by evidence in this verification. It is empty when no confirmed information is available and is not inferred from the expected configuration.
        self.actual_configuration = actual_configuration
        # Empty upon success. It only saves the desensitized diagnostics required for this verification.
        self.error = error
        # The time of this origin verification in ISO 8601 UTC format.
        self.probed_at = probed_at
        # CONNECT, DISCOVER, INITIALIZE, SESSION_CHECK, CLEANUP, or COMPLETE.
        self.stage = stage
        # SUCCESS or FAILED. It is SUCCESS if the protocol and applicable session checks pass. Not declaring any capabilities does not affect the pass status.
        self.status = status

    def validate(self):
        if self.actual_configuration:
            self.actual_configuration.validate()
        if self.error:
            self.error.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actual_configuration is not None:
            result['actualConfiguration'] = self.actual_configuration.to_map()

        if self.error is not None:
            result['error'] = self.error.to_map()

        if self.probed_at is not None:
            result['probedAt'] = self.probed_at

        if self.stage is not None:
            result['stage'] = self.stage

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actualConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsOriginProbeLastResultActualConfiguration()
            self.actual_configuration = temp_model.from_map(m.get('actualConfiguration'))

        if m.get('error') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsOriginProbeLastResultError()
            self.error = temp_model.from_map(m.get('error'))

        if m.get('probedAt') is not None:
            self.probed_at = m.get('probedAt')

        if m.get('stage') is not None:
            self.stage = m.get('stage')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class ListMcpsResponseBodyItemsOriginProbeLastResultError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        retryable: bool = None,
        source: str = None,
        stage: str = None,
    ):
        # Returns only bounded diagnostic codes and does not return the original error body from the origin.
        self.code = code
        # The necessary diagnostics that are trimmed and desensitized, excluding credentials or original responses.
        self.message = message
        # Indicates whether it is suitable to retry according to a restricted policy. It does not trigger automatic retries.
        self.retryable = retryable
        # MAGIC, ROUTER, NETWORK, ORIGIN, or UNKNOWN. It is determined only based on actual evidence.
        self.source = source
        # The detection or release stage where the error occurred.
        self.stage = stage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        if self.retryable is not None:
            result['retryable'] = self.retryable

        if self.source is not None:
            result['source'] = self.source

        if self.stage is not None:
            result['stage'] = self.stage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('retryable') is not None:
            self.retryable = m.get('retryable')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('stage') is not None:
            self.stage = m.get('stage')

        return self

class ListMcpsResponseBodyItemsOriginProbeLastResultActualConfiguration(DaraModel):
    def __init__(
        self,
        backend_mcp_protocol: str = None,
        protocol: str = None,
        protocol_version: str = None,
        session_mode: str = None,
    ):
        # The verified legacy or modern policy. It is empty when not confirmed.
        self.backend_mcp_protocol = backend_mcp_protocol
        # The verified SSE or StreamableHTTP. It is empty when not confirmed.
        self.protocol = protocol
        # The actual negotiated or selected and verified date version. It is empty when not confirmed.
        self.protocol_version = protocol_version
        # STATEFUL, STATELESS, or NOT_APPLICABLE. It is empty when not confirmed.
        self.session_mode = session_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend_mcp_protocol is not None:
            result['backendMcpProtocol'] = self.backend_mcp_protocol

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.protocol_version is not None:
            result['protocolVersion'] = self.protocol_version

        if self.session_mode is not None:
            result['sessionMode'] = self.session_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backendMcpProtocol') is not None:
            self.backend_mcp_protocol = m.get('backendMcpProtocol')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('protocolVersion') is not None:
            self.protocol_version = m.get('protocolVersion')

        if m.get('sessionMode') is not None:
            self.session_mode = m.get('sessionMode')

        return self

class ListMcpsResponseBodyItemsOperation(DaraModel):
    def __init__(
        self,
        error: main_models.ListMcpsResponseBodyItemsOperationError = None,
        operation_id: str = None,
        stage: str = None,
        status: str = None,
        type: str = None,
        updated_at: str = None,
    ):
        # The desensitized error of the current publish operation. This field indicates gateway or production link failures that occur after the origin server validation passes.
        self.error = error
        # The identifier of the current or most recent release operation.
        self.operation_id = operation_id
        # Compute deployment, origin verification, summary saving, gateway release, ingress credential synchronization, formal link verification, or deployment submission. Old tasks retain their original stage semantics.
        self.stage = stage
        # PENDING, RUNNING, SUCCEEDED, or FAILED.
        self.status = status
        # Currently PUBLISH.
        self.type = type
        # The time in ISO 8601 UTC format.
        self.updated_at = updated_at

    def validate(self):
        if self.error:
            self.error.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error is not None:
            result['error'] = self.error.to_map()

        if self.operation_id is not None:
            result['operationId'] = self.operation_id

        if self.stage is not None:
            result['stage'] = self.stage

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('error') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsOperationError()
            self.error = temp_model.from_map(m.get('error'))

        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')

        if m.get('stage') is not None:
            self.stage = m.get('stage')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

class ListMcpsResponseBodyItemsOperationError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        retryable: bool = None,
        source: str = None,
        stage: str = None,
    ):
        # Returns only bounded diagnostic codes and does not return the original error body from the origin.
        self.code = code
        # The necessary diagnostics that are trimmed and desensitized, excluding credentials or original responses.
        self.message = message
        # Indicates whether it is suitable to retry according to a restricted policy. It does not trigger automatic retries.
        self.retryable = retryable
        # MAGIC, ROUTER, NETWORK, ORIGIN, or UNKNOWN. It is determined only based on actual evidence.
        self.source = source
        # The detection or release stage where the error occurred.
        self.stage = stage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        if self.retryable is not None:
            result['retryable'] = self.retryable

        if self.source is not None:
            result['source'] = self.source

        if self.stage is not None:
            result['stage'] = self.stage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('retryable') is not None:
            self.retryable = m.get('retryable')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('stage') is not None:
            self.stage = m.get('stage')

        return self

class ListMcpsResponseBodyItemsMarketSource(DaraModel):
    def __init__(
        self,
        market_item_id: str = None,
    ):
        # The MCP marketplace template ID.
        self.market_item_id = market_item_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.market_item_id is not None:
            result['marketItemId'] = self.market_item_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('marketItemId') is not None:
            self.market_item_id = m.get('marketItemId')

        return self

class ListMcpsResponseBodyItemsDeploymentConfig(DaraModel):
    def __init__(
        self,
        access_control: main_models.ListMcpsResponseBodyItemsDeploymentConfigAccessControl = None,
        agent_identity_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigAgentIdentityConfiguration = None,
        artifact_type: str = None,
        code_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigCodeConfiguration = None,
        container_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfiguration = None,
        hook_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigHookConfiguration = None,
        log_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigLogConfiguration = None,
        mcp_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigMcpConfiguration = None,
        nas_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigNasConfiguration = None,
        network_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigNetworkConfiguration = None,
        oss_mount_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigOssMountConfiguration = None,
        parameter_transform_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigParameterTransformConfiguration = None,
        proxy_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigProxyConfiguration = None,
        runtime_configuration: main_models.ListMcpsResponseBodyItemsDeploymentConfigRuntimeConfiguration = None,
    ):
        # The MCP entry access control.
        self.access_control = access_control
        # The Agent Identity configuration.
        self.agent_identity_configuration = agent_identity_configuration
        # The artifact type. Code indicates a ZIP code package, and Container indicates a custom container.
        self.artifact_type = artifact_type
        # The code package configuration.
        self.code_configuration = code_configuration
        # The custom container configuration.
        self.container_configuration = container_configuration
        # The hook configuration.
        self.hook_configuration = hook_configuration
        # The log configuration.
        self.log_configuration = log_configuration
        # The MCP session configuration.
        self.mcp_configuration = mcp_configuration
        # The NAS storage configuration.
        self.nas_configuration = nas_configuration
        # The network configuration.
        self.network_configuration = network_configuration
        # The OSS mount configuration.
        self.oss_mount_configuration = oss_mount_configuration
        # The parameter transformation and result enhancement configuration.
        self.parameter_transform_configuration = parameter_transform_configuration
        # The MCP proxy configuration.
        self.proxy_configuration = proxy_configuration
        # The runtime and resource configuration.
        self.runtime_configuration = runtime_configuration

    def validate(self):
        if self.access_control:
            self.access_control.validate()
        if self.agent_identity_configuration:
            self.agent_identity_configuration.validate()
        if self.code_configuration:
            self.code_configuration.validate()
        if self.container_configuration:
            self.container_configuration.validate()
        if self.hook_configuration:
            self.hook_configuration.validate()
        if self.log_configuration:
            self.log_configuration.validate()
        if self.mcp_configuration:
            self.mcp_configuration.validate()
        if self.nas_configuration:
            self.nas_configuration.validate()
        if self.network_configuration:
            self.network_configuration.validate()
        if self.oss_mount_configuration:
            self.oss_mount_configuration.validate()
        if self.parameter_transform_configuration:
            self.parameter_transform_configuration.validate()
        if self.proxy_configuration:
            self.proxy_configuration.validate()
        if self.runtime_configuration:
            self.runtime_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_control is not None:
            result['accessControl'] = self.access_control.to_map()

        if self.agent_identity_configuration is not None:
            result['agentIdentityConfiguration'] = self.agent_identity_configuration.to_map()

        if self.artifact_type is not None:
            result['artifactType'] = self.artifact_type

        if self.code_configuration is not None:
            result['codeConfiguration'] = self.code_configuration.to_map()

        if self.container_configuration is not None:
            result['containerConfiguration'] = self.container_configuration.to_map()

        if self.hook_configuration is not None:
            result['hookConfiguration'] = self.hook_configuration.to_map()

        if self.log_configuration is not None:
            result['logConfiguration'] = self.log_configuration.to_map()

        if self.mcp_configuration is not None:
            result['mcpConfiguration'] = self.mcp_configuration.to_map()

        if self.nas_configuration is not None:
            result['nasConfiguration'] = self.nas_configuration.to_map()

        if self.network_configuration is not None:
            result['networkConfiguration'] = self.network_configuration.to_map()

        if self.oss_mount_configuration is not None:
            result['ossMountConfiguration'] = self.oss_mount_configuration.to_map()

        if self.parameter_transform_configuration is not None:
            result['parameterTransformConfiguration'] = self.parameter_transform_configuration.to_map()

        if self.proxy_configuration is not None:
            result['proxyConfiguration'] = self.proxy_configuration.to_map()

        if self.runtime_configuration is not None:
            result['runtimeConfiguration'] = self.runtime_configuration.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessControl') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigAccessControl()
            self.access_control = temp_model.from_map(m.get('accessControl'))

        if m.get('agentIdentityConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigAgentIdentityConfiguration()
            self.agent_identity_configuration = temp_model.from_map(m.get('agentIdentityConfiguration'))

        if m.get('artifactType') is not None:
            self.artifact_type = m.get('artifactType')

        if m.get('codeConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigCodeConfiguration()
            self.code_configuration = temp_model.from_map(m.get('codeConfiguration'))

        if m.get('containerConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfiguration()
            self.container_configuration = temp_model.from_map(m.get('containerConfiguration'))

        if m.get('hookConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigHookConfiguration()
            self.hook_configuration = temp_model.from_map(m.get('hookConfiguration'))

        if m.get('logConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigLogConfiguration()
            self.log_configuration = temp_model.from_map(m.get('logConfiguration'))

        if m.get('mcpConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigMcpConfiguration()
            self.mcp_configuration = temp_model.from_map(m.get('mcpConfiguration'))

        if m.get('nasConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigNasConfiguration()
            self.nas_configuration = temp_model.from_map(m.get('nasConfiguration'))

        if m.get('networkConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigNetworkConfiguration()
            self.network_configuration = temp_model.from_map(m.get('networkConfiguration'))

        if m.get('ossMountConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigOssMountConfiguration()
            self.oss_mount_configuration = temp_model.from_map(m.get('ossMountConfiguration'))

        if m.get('parameterTransformConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigParameterTransformConfiguration()
            self.parameter_transform_configuration = temp_model.from_map(m.get('parameterTransformConfiguration'))

        if m.get('proxyConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigProxyConfiguration()
            self.proxy_configuration = temp_model.from_map(m.get('proxyConfiguration'))

        if m.get('runtimeConfiguration') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigRuntimeConfiguration()
            self.runtime_configuration = temp_model.from_map(m.get('runtimeConfiguration'))

        return self

class ListMcpsResponseBodyItemsDeploymentConfigRuntimeConfiguration(DaraModel):
    def __init__(
        self,
        cpu: float = None,
        disk_size: int = None,
        environment_variables: Dict[str, str] = None,
        execution_role_arn: str = None,
        instance_concurrency: int = None,
        memory: int = None,
        port: int = None,
        timeout: int = None,
    ):
        # The CPU size, in cores. Default value: 0.25.
        self.cpu = cpu
        # The size of the ephemeral disk, in MB. Valid values: 512 and 10240.
        self.disk_size = disk_size
        # The environment variables.
        self.environment_variables = environment_variables
        # The ARN of the RAM role used by user code to access downstream Alibaba Cloud resources.
        self.execution_role_arn = execution_role_arn
        # Default value: 200.
        self.instance_concurrency = instance_concurrency
        # The memory size, in MB. Default value: 512.
        self.memory = memory
        # Default value: 9000.
        self.port = port
        # The timeout period, in seconds. Default value: 300.
        self.timeout = timeout

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu is not None:
            result['cpu'] = self.cpu

        if self.disk_size is not None:
            result['diskSize'] = self.disk_size

        if self.environment_variables is not None:
            result['environmentVariables'] = self.environment_variables

        if self.execution_role_arn is not None:
            result['executionRoleArn'] = self.execution_role_arn

        if self.instance_concurrency is not None:
            result['instanceConcurrency'] = self.instance_concurrency

        if self.memory is not None:
            result['memory'] = self.memory

        if self.port is not None:
            result['port'] = self.port

        if self.timeout is not None:
            result['timeout'] = self.timeout

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cpu') is not None:
            self.cpu = m.get('cpu')

        if m.get('diskSize') is not None:
            self.disk_size = m.get('diskSize')

        if m.get('environmentVariables') is not None:
            self.environment_variables = m.get('environmentVariables')

        if m.get('executionRoleArn') is not None:
            self.execution_role_arn = m.get('executionRoleArn')

        if m.get('instanceConcurrency') is not None:
            self.instance_concurrency = m.get('instanceConcurrency')

        if m.get('memory') is not None:
            self.memory = m.get('memory')

        if m.get('port') is not None:
            self.port = m.get('port')

        if m.get('timeout') is not None:
            self.timeout = m.get('timeout')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigProxyConfiguration(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether the MCP proxy is enabled.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigParameterTransformConfiguration(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        rule_set_id: str = None,
        version: str = None,
    ):
        # Specifies whether parameter transformation and result enhancement are enabled.
        self.enabled = enabled
        # The reserved reference for the parameter transformation and result enhancement rule set.
        self.rule_set_id = rule_set_id
        # The transformation rule version.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.rule_set_id is not None:
            result['ruleSetId'] = self.rule_set_id

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('ruleSetId') is not None:
            self.rule_set_id = m.get('ruleSetId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigOssMountConfiguration(DaraModel):
    def __init__(
        self,
        mount_points: List[main_models.ListMcpsResponseBodyItemsDeploymentConfigOssMountConfigurationMountPoints] = None,
    ):
        # The OSS mount points list.
        self.mount_points = mount_points

    def validate(self):
        if self.mount_points:
            for v1 in self.mount_points:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['mountPoints'] = []
        if self.mount_points is not None:
            for k1 in self.mount_points:
                result['mountPoints'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.mount_points = []
        if m.get('mountPoints') is not None:
            for k1 in m.get('mountPoints'):
                temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigOssMountConfigurationMountPoints()
                self.mount_points.append(temp_model.from_map(k1))

        return self

class ListMcpsResponseBodyItemsDeploymentConfigOssMountConfigurationMountPoints(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_path: str = None,
        endpoint: str = None,
        mount_dir: str = None,
        read_only: bool = None,
    ):
        # The OSS bucket name.
        self.bucket_name = bucket_name
        # The OSS bucket path.
        self.bucket_path = bucket_path
        # The OSS service access endpoint.
        self.endpoint = endpoint
        # The local mount directory.
        self.mount_dir = mount_dir
        # Specifies whether the mount point is read-only.
        self.read_only = read_only

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['bucketName'] = self.bucket_name

        if self.bucket_path is not None:
            result['bucketPath'] = self.bucket_path

        if self.endpoint is not None:
            result['endpoint'] = self.endpoint

        if self.mount_dir is not None:
            result['mountDir'] = self.mount_dir

        if self.read_only is not None:
            result['readOnly'] = self.read_only

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bucketName') is not None:
            self.bucket_name = m.get('bucketName')

        if m.get('bucketPath') is not None:
            self.bucket_path = m.get('bucketPath')

        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')

        if m.get('mountDir') is not None:
            self.mount_dir = m.get('mountDir')

        if m.get('readOnly') is not None:
            self.read_only = m.get('readOnly')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigNetworkConfiguration(DaraModel):
    def __init__(
        self,
        network_mode: str = None,
        security_group_id: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
    ):
        # The network mode.
        self.network_mode = network_mode
        # The ID of the security group.
        self.security_group_id = security_group_id
        # The list of vSwitch IDs.
        self.v_switch_ids = v_switch_ids
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.network_mode is not None:
            result['networkMode'] = self.network_mode

        if self.security_group_id is not None:
            result['securityGroupId'] = self.security_group_id

        if self.v_switch_ids is not None:
            result['vSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('networkMode') is not None:
            self.network_mode = m.get('networkMode')

        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')

        if m.get('vSwitchIds') is not None:
            self.v_switch_ids = m.get('vSwitchIds')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigNasConfiguration(DaraModel):
    def __init__(
        self,
        group_id: int = None,
        mount_points: List[main_models.ListMcpsResponseBodyItemsDeploymentConfigNasConfigurationMountPoints] = None,
        user_id: int = None,
    ):
        # The user group ID.
        self.group_id = group_id
        # The list of NAS mount targets.
        self.mount_points = mount_points
        # The user ID.
        self.user_id = user_id

    def validate(self):
        if self.mount_points:
            for v1 in self.mount_points:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['groupId'] = self.group_id

        result['mountPoints'] = []
        if self.mount_points is not None:
            for k1 in self.mount_points:
                result['mountPoints'].append(k1.to_map() if k1 else None)

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('groupId') is not None:
            self.group_id = m.get('groupId')

        self.mount_points = []
        if m.get('mountPoints') is not None:
            for k1 in m.get('mountPoints'):
                temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigNasConfigurationMountPoints()
                self.mount_points.append(temp_model.from_map(k1))

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigNasConfigurationMountPoints(DaraModel):
    def __init__(
        self,
        enable_tls: bool = None,
        mount_dir: str = None,
        server_addr: str = None,
    ):
        # Specifies whether to enable TLS.
        self.enable_tls = enable_tls
        # The local mount directory.
        self.mount_dir = mount_dir
        # The NAS server address.
        self.server_addr = server_addr

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_tls is not None:
            result['enableTls'] = self.enable_tls

        if self.mount_dir is not None:
            result['mountDir'] = self.mount_dir

        if self.server_addr is not None:
            result['serverAddr'] = self.server_addr

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enableTls') is not None:
            self.enable_tls = m.get('enableTls')

        if m.get('mountDir') is not None:
            self.mount_dir = m.get('mountDir')

        if m.get('serverAddr') is not None:
            self.server_addr = m.get('serverAddr')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigMcpConfiguration(DaraModel):
    def __init__(
        self,
        endpoint_path: str = None,
        session_concurrency_per_instance: int = None,
        session_idle_timeout_seconds: int = None,
        session_max_lifetime_seconds: int = None,
        session_mode: str = None,
    ):
        # The MCP endpoint path, such as /mcp or /sse.
        self.endpoint_path = endpoint_path
        # Currently fixed at 1.
        self.session_concurrency_per_instance = session_concurrency_per_instance
        # The session idle timeout period, in seconds. Default value: 1800.
        self.session_idle_timeout_seconds = session_idle_timeout_seconds
        # The maximum session lifetime, in seconds. Default value: 21600.
        self.session_max_lifetime_seconds = session_max_lifetime_seconds
        # Applicable only to StreamableHTTP. Default value for creation: STATEFUL. If omitted during an update, the original value is retained. STATELESS disables Function Compute session affinity, and the stdio gateway does not enable stateful mode. Native HTTP services must support stateless MCP.
        self.session_mode = session_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.endpoint_path is not None:
            result['endpointPath'] = self.endpoint_path

        if self.session_concurrency_per_instance is not None:
            result['sessionConcurrencyPerInstance'] = self.session_concurrency_per_instance

        if self.session_idle_timeout_seconds is not None:
            result['sessionIdleTimeoutSeconds'] = self.session_idle_timeout_seconds

        if self.session_max_lifetime_seconds is not None:
            result['sessionMaxLifetimeSeconds'] = self.session_max_lifetime_seconds

        if self.session_mode is not None:
            result['sessionMode'] = self.session_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endpointPath') is not None:
            self.endpoint_path = m.get('endpointPath')

        if m.get('sessionConcurrencyPerInstance') is not None:
            self.session_concurrency_per_instance = m.get('sessionConcurrencyPerInstance')

        if m.get('sessionIdleTimeoutSeconds') is not None:
            self.session_idle_timeout_seconds = m.get('sessionIdleTimeoutSeconds')

        if m.get('sessionMaxLifetimeSeconds') is not None:
            self.session_max_lifetime_seconds = m.get('sessionMaxLifetimeSeconds')

        if m.get('sessionMode') is not None:
            self.session_mode = m.get('sessionMode')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigLogConfiguration(DaraModel):
    def __init__(
        self,
        enable_instance_metrics: bool = None,
        enable_request_metrics: bool = None,
        log_begin_rule: str = None,
        logstore: str = None,
        project: str = None,
    ):
        # Specifies whether to collect instance metrics.
        self.enable_instance_metrics = enable_instance_metrics
        # Specifies whether to collect request metrics.
        self.enable_request_metrics = enable_request_metrics
        # The start rule for splitting Function Compute logs.
        self.log_begin_rule = log_begin_rule
        # The name of the Logstore.
        self.logstore = logstore
        # The name of the Simple Log Service project.
        self.project = project

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_instance_metrics is not None:
            result['enableInstanceMetrics'] = self.enable_instance_metrics

        if self.enable_request_metrics is not None:
            result['enableRequestMetrics'] = self.enable_request_metrics

        if self.log_begin_rule is not None:
            result['logBeginRule'] = self.log_begin_rule

        if self.logstore is not None:
            result['logstore'] = self.logstore

        if self.project is not None:
            result['project'] = self.project

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enableInstanceMetrics') is not None:
            self.enable_instance_metrics = m.get('enableInstanceMetrics')

        if m.get('enableRequestMetrics') is not None:
            self.enable_request_metrics = m.get('enableRequestMetrics')

        if m.get('logBeginRule') is not None:
            self.log_begin_rule = m.get('logBeginRule')

        if m.get('logstore') is not None:
            self.logstore = m.get('logstore')

        if m.get('project') is not None:
            self.project = m.get('project')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigHookConfiguration(DaraModel):
    def __init__(
        self,
        hooks: List[main_models.ListMcpsResponseBodyItemsDeploymentConfigHookConfigurationHooks] = None,
    ):
        # The ordered hook list. Executes PRE_LIST_TOOLS, PRE_CALL_TOOL, POST_LIST_TOOLS, and POST_CALL_TOOL hooks in the array order.
        self.hooks = hooks

    def validate(self):
        if self.hooks:
            for v1 in self.hooks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['hooks'] = []
        if self.hooks is not None:
            for k1 in self.hooks:
                result['hooks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.hooks = []
        if m.get('hooks') is not None:
            for k1 in m.get('hooks'):
                temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigHookConfigurationHooks()
                self.hooks.append(temp_model.from_map(k1))

        return self

class ListMcpsResponseBodyItemsDeploymentConfigHookConfigurationHooks(DaraModel):
    def __init__(
        self,
        api_version: str = None,
        description: str = None,
        enabled: bool = None,
        event: str = None,
        headers: Dict[str, str] = None,
        timeout: int = None,
        url: str = None,
    ):
        # The hook API version.
        self.api_version = api_version
        # The hook description.
        self.description = description
        # Specifies whether the hook is enabled.
        self.enabled = enabled
        # The hook event.
        self.event = event
        # The hook request headers.
        self.headers = headers
        # The hook timeout. The unit is milliseconds.
        self.timeout = timeout
        # The hook callback URL.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_version is not None:
            result['apiVersion'] = self.api_version

        if self.description is not None:
            result['description'] = self.description

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.event is not None:
            result['event'] = self.event

        if self.headers is not None:
            result['headers'] = self.headers

        if self.timeout is not None:
            result['timeout'] = self.timeout

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiVersion') is not None:
            self.api_version = m.get('apiVersion')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('event') is not None:
            self.event = m.get('event')

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('timeout') is not None:
            self.timeout = m.get('timeout')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigContainerConfiguration(DaraModel):
    def __init__(
        self,
        acr_instance_id: str = None,
        command: List[str] = None,
        entrypoint: List[str] = None,
        image: str = None,
        image_registry_type: str = None,
        mcp_runtime_mode: str = None,
        registry_config: main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfig = None,
        source_type: str = None,
    ):
        # The ACR instance ID.
        self.acr_instance_id = acr_instance_id
        # The startup command.
        self.command = command
        # The container entrypoint parameters.
        self.entrypoint = entrypoint
        # The container image address.
        self.image = image
        # The image registry type.
        self.image_registry_type = image_registry_type
        # The MCP runtime mode. Custom containers currently need to expose the standard MCP themselves. The value is SELF_HOSTED.
        self.mcp_runtime_mode = mcp_runtime_mode
        # The custom image registry configuration. This configuration takes effect only when ImageRegistryType is set to CUSTOM. It is used to configure image pull authentication, TLS certificate verification, and private network pull settings.
        self.registry_config = registry_config
        # The container source type. Currently fixed to CONTAINER_IMAGE.
        self.source_type = source_type

    def validate(self):
        if self.registry_config:
            self.registry_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acr_instance_id is not None:
            result['acrInstanceId'] = self.acr_instance_id

        if self.command is not None:
            result['command'] = self.command

        if self.entrypoint is not None:
            result['entrypoint'] = self.entrypoint

        if self.image is not None:
            result['image'] = self.image

        if self.image_registry_type is not None:
            result['imageRegistryType'] = self.image_registry_type

        if self.mcp_runtime_mode is not None:
            result['mcpRuntimeMode'] = self.mcp_runtime_mode

        if self.registry_config is not None:
            result['registryConfig'] = self.registry_config.to_map()

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('acrInstanceId') is not None:
            self.acr_instance_id = m.get('acrInstanceId')

        if m.get('command') is not None:
            self.command = m.get('command')

        if m.get('entrypoint') is not None:
            self.entrypoint = m.get('entrypoint')

        if m.get('image') is not None:
            self.image = m.get('image')

        if m.get('imageRegistryType') is not None:
            self.image_registry_type = m.get('imageRegistryType')

        if m.get('mcpRuntimeMode') is not None:
            self.mcp_runtime_mode = m.get('mcpRuntimeMode')

        if m.get('registryConfig') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfig()
            self.registry_config = temp_model.from_map(m.get('registryConfig'))

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfig(DaraModel):
    def __init__(
        self,
        auth_config: main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigAuthConfig = None,
        cert_config: main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigCertConfig = None,
        network_config: main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigNetworkConfig = None,
    ):
        # The image registry authentication configuration. Specify this field when the image registry requires username and password authentication.
        self.auth_config = auth_config
        # The TLS certificate verification configuration for the image registry.
        self.cert_config = cert_config
        # The network configuration for pulling images. Specify this field only when the image registry is accessible only within a VPC. Function Compute (FC) pulls images through this network.
        self.network_config = network_config

    def validate(self):
        if self.auth_config:
            self.auth_config.validate()
        if self.cert_config:
            self.cert_config.validate()
        if self.network_config:
            self.network_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_config is not None:
            result['authConfig'] = self.auth_config.to_map()

        if self.cert_config is not None:
            result['certConfig'] = self.cert_config.to_map()

        if self.network_config is not None:
            result['networkConfig'] = self.network_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authConfig') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigAuthConfig()
            self.auth_config = temp_model.from_map(m.get('authConfig'))

        if m.get('certConfig') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigCertConfig()
            self.cert_config = temp_model.from_map(m.get('certConfig'))

        if m.get('networkConfig') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigNetworkConfig()
            self.network_config = temp_model.from_map(m.get('networkConfig'))

        return self

class ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigNetworkConfig(DaraModel):
    def __init__(
        self,
        security_group_id: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The ID of the security group used to pull images.
        self.security_group_id = security_group_id
        # The ID of the vSwitch used to pull images.
        self.v_switch_id = v_switch_id
        # The ID of the VPC where the image repository resides.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.security_group_id is not None:
            result['securityGroupId'] = self.security_group_id

        if self.v_switch_id is not None:
            result['vSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')

        if m.get('vSwitchId') is not None:
            self.v_switch_id = m.get('vSwitchId')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigCertConfig(DaraModel):
    def __init__(
        self,
        insecure: bool = None,
        root_ca_cert_base_64: str = None,
    ):
        # Specifies whether to skip the verification of the image registry TLS certificate. A value of true indicates that the verification is skipped. Default value: false.
        self.insecure = insecure
        # The Base64-encoded root CA certificate of the image registry, used to verify self-signed certificates.
        self.root_ca_cert_base_64 = root_ca_cert_base_64

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.insecure is not None:
            result['insecure'] = self.insecure

        if self.root_ca_cert_base_64 is not None:
            result['rootCaCertBase64'] = self.root_ca_cert_base_64

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('insecure') is not None:
            self.insecure = m.get('insecure')

        if m.get('rootCaCertBase64') is not None:
            self.root_ca_cert_base_64 = m.get('rootCaCertBase64')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigContainerConfigurationRegistryConfigAuthConfig(DaraModel):
    def __init__(
        self,
        password: str = None,
        user_name: str = None,
    ):
        # The image registry password. The password is encrypted and stored on the server, and is not returned during queries. Omit this field during updates to retain the existing password.
        self.password = password
        # The image registry username.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.password is not None:
            result['password'] = self.password

        if self.user_name is not None:
            result['userName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('password') is not None:
            self.password = m.get('password')

        if m.get('userName') is not None:
            self.user_name = m.get('userName')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigCodeConfiguration(DaraModel):
    def __init__(
        self,
        code_package_token: str = None,
        command: List[str] = None,
        language: str = None,
        oss_bucket_name: str = None,
        oss_object_name: str = None,
    ):
        # The temporary code package token returned by GetMcpCodePackageUploadUrl. It is used to create or update a code deployment after a presigned upload is completed.
        self.code_package_token = code_package_token
        # The complete startup command, passed sequentially by parameter boundaries. For example, when using supergateway to start a stdio MCP, pass supergateway, --stdio, the complete subcommand, and the remaining parameters.
        self.command = command
        # The code package runtime. Valid values: python3.13, nodejs22, and java17.
        self.language = language
        # The name of the OSS bucket that belongs to the current Alibaba Cloud account, resides in the same region as the workspace, and starts with agentcore-. This prefix matches the default oss:GetObject authorization scope of AliyunServiceRoleForAgentCore. You must provide this parameter together with ossObjectName. This parameter is mutually exclusive with codePackageToken. Explicitly specifying this parameter during an update triggers a new deployment generation. The original value is returned as-is in queries, and the platform does not retain a copy.
        self.oss_bucket_name = oss_bucket_name
        # The relative object key of the ZIP code package in the customer-owned OSS bucket in the same region. The key must end with .zip and cannot start with a forward slash (/) or a backslash (\). You must provide this parameter together with ossBucketName. Explicitly specifying this parameter during an update triggers a new deployment generation. The original value is returned as-is in queries.
        self.oss_object_name = oss_object_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_package_token is not None:
            result['codePackageToken'] = self.code_package_token

        if self.command is not None:
            result['command'] = self.command

        if self.language is not None:
            result['language'] = self.language

        if self.oss_bucket_name is not None:
            result['ossBucketName'] = self.oss_bucket_name

        if self.oss_object_name is not None:
            result['ossObjectName'] = self.oss_object_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('codePackageToken') is not None:
            self.code_package_token = m.get('codePackageToken')

        if m.get('command') is not None:
            self.command = m.get('command')

        if m.get('language') is not None:
            self.language = m.get('language')

        if m.get('ossBucketName') is not None:
            self.oss_bucket_name = m.get('ossBucketName')

        if m.get('ossObjectName') is not None:
            self.oss_object_name = m.get('ossObjectName')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigAgentIdentityConfiguration(DaraModel):
    def __init__(
        self,
        authorization_enabled: bool = None,
        credential_provider_arn: str = None,
        credential_provider_type: str = None,
        enabled: bool = None,
    ):
        # Specifies whether authorization is enabled.
        self.authorization_enabled = authorization_enabled
        # The credential provider ARN.
        self.credential_provider_arn = credential_provider_arn
        # The credential provider type.
        self.credential_provider_type = credential_provider_type
        # Specifies whether Agent Identity is enabled.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_enabled is not None:
            result['authorizationEnabled'] = self.authorization_enabled

        if self.credential_provider_arn is not None:
            result['credentialProviderArn'] = self.credential_provider_arn

        if self.credential_provider_type is not None:
            result['credentialProviderType'] = self.credential_provider_type

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authorizationEnabled') is not None:
            self.authorization_enabled = m.get('authorizationEnabled')

        if m.get('credentialProviderArn') is not None:
            self.credential_provider_arn = m.get('credentialProviderArn')

        if m.get('credentialProviderType') is not None:
            self.credential_provider_type = m.get('credentialProviderType')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class ListMcpsResponseBodyItemsDeploymentConfigAccessControl(DaraModel):
    def __init__(
        self,
        credential_id: str = None,
        enabled: bool = None,
        mode: str = None,
    ):
        # The ID of the AgentCore credential that is referenced when mode is set to CREDENTIAL.
        self.credential_id = credential_id
        # Specifies whether to enable entry access control.
        self.enabled = enabled
        # The access control mode. ANONYMOUS indicates anonymous access, and CREDENTIAL indicates the use of AgentCore access credentials.
        self.mode = mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credential_id is not None:
            result['credentialId'] = self.credential_id

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.mode is not None:
            result['mode'] = self.mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('credentialId') is not None:
            self.credential_id = m.get('credentialId')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        return self

class ListMcpsResponseBodyItemsAuth(DaraModel):
    def __init__(
        self,
        code_package: main_models.ListMcpsResponseBodyItemsAuthCodePackage = None,
        direct_proxy: main_models.ListMcpsResponseBodyItemsAuthDirectProxy = None,
        enabled: bool = None,
        http_to_mcp: List[main_models.ListMcpsResponseBodyItemsAuthHttpToMcp] = None,
    ):
        # The API Key authentication configuration for callers of code-deployed MCP.
        self.code_package = code_package
        # The direct proxy authentication configuration.
        self.direct_proxy = direct_proxy
        # Specifies whether the configuration is enabled.
        self.enabled = enabled
        # The list of HTTP_TO_MCP authentication configurations.
        self.http_to_mcp = http_to_mcp

    def validate(self):
        if self.code_package:
            self.code_package.validate()
        if self.direct_proxy:
            self.direct_proxy.validate()
        if self.http_to_mcp:
            for v1 in self.http_to_mcp:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_package is not None:
            result['codePackage'] = self.code_package.to_map()

        if self.direct_proxy is not None:
            result['directProxy'] = self.direct_proxy.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        result['httpToMcp'] = []
        if self.http_to_mcp is not None:
            for k1 in self.http_to_mcp:
                result['httpToMcp'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('codePackage') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsAuthCodePackage()
            self.code_package = temp_model.from_map(m.get('codePackage'))

        if m.get('directProxy') is not None:
            temp_model = main_models.ListMcpsResponseBodyItemsAuthDirectProxy()
            self.direct_proxy = temp_model.from_map(m.get('directProxy'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        self.http_to_mcp = []
        if m.get('httpToMcp') is not None:
            for k1 in m.get('httpToMcp'):
                temp_model = main_models.ListMcpsResponseBodyItemsAuthHttpToMcp()
                self.http_to_mcp.append(temp_model.from_map(k1))

        return self

class ListMcpsResponseBodyItemsAuthHttpToMcp(DaraModel):
    def __init__(
        self,
        credential: str = None,
        id: str = None,
        name: str = None,
        position: str = None,
        type: str = None,
    ):
        # The authentication credential.
        self.credential = credential
        # The ID of the authentication scheme.
        self.id = id
        # The name.
        self.name = name
        # The location of the credential.
        self.position = position
        # The type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credential is not None:
            result['credential'] = self.credential

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.position is not None:
            result['position'] = self.position

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('credential') is not None:
            self.credential = m.get('credential')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('position') is not None:
            self.position = m.get('position')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListMcpsResponseBodyItemsAuthDirectProxy(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: str = None,
    ):
        # The name.
        self.name = name
        # The value of the authentication parameter.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class ListMcpsResponseBodyItemsAuthCodePackage(DaraModel):
    def __init__(
        self,
        api_key: str = None,
        header_name: str = None,
    ):
        # The API Key used to verify MCP callers.
        self.api_key = api_key
        # The name of the request header that carries the API Key.
        self.header_name = header_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_key is not None:
            result['apiKey'] = self.api_key

        if self.header_name is not None:
            result['headerName'] = self.header_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiKey') is not None:
            self.api_key = m.get('apiKey')

        if m.get('headerName') is not None:
            self.header_name = m.get('headerName')

        return self

class ListMcpsResponseBodyItemsAppliedVirtualConfig(DaraModel):
    def __init__(
        self,
        sources: List[main_models.ListMcpsResponseBodyItemsAppliedVirtualConfigSources] = None,
    ):
        # The source MCPs selected for the virtual MCP. This field is required for virtual MCPs. Specify 1 to 10 different source MCPs.
        self.sources = sources

    def validate(self):
        if self.sources:
            for v1 in self.sources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['sources'] = []
        if self.sources is not None:
            for k1 in self.sources:
                result['sources'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.sources = []
        if m.get('sources') is not None:
            for k1 in m.get('sources'):
                temp_model = main_models.ListMcpsResponseBodyItemsAppliedVirtualConfigSources()
                self.sources.append(temp_model.from_map(k1))

        return self

class ListMcpsResponseBodyItemsAppliedVirtualConfigSources(DaraModel):
    def __init__(
        self,
        mcp_server_id: str = None,
        tools: List[main_models.ListMcpsResponseBodyItemsAppliedVirtualConfigSourcesTools] = None,
    ):
        # The source MCP ID in the current workspace. This field is required for virtual MCPs.
        self.mcp_server_id = mcp_server_id
        # The manually selected tools. This field is required for virtual MCPs. Specify at least one tool per source and up to 100 tools across all sources.
        self.tools = tools

    def validate(self):
        if self.tools:
            for v1 in self.tools:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mcp_server_id is not None:
            result['mcpServerId'] = self.mcp_server_id

        result['tools'] = []
        if self.tools is not None:
            for k1 in self.tools:
                result['tools'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mcpServerId') is not None:
            self.mcp_server_id = m.get('mcpServerId')

        self.tools = []
        if m.get('tools') is not None:
            for k1 in m.get('tools'):
                temp_model = main_models.ListMcpsResponseBodyItemsAppliedVirtualConfigSourcesTools()
                self.tools.append(temp_model.from_map(k1))

        return self

class ListMcpsResponseBodyItemsAppliedVirtualConfigSourcesTools(DaraModel):
    def __init__(
        self,
        expected_digest: str = None,
        name: str = None,
    ):
        # The definition digest obtained from the ListMcpTools operation or validation results of the source MCP. This field is required for virtual MCPs. The client must pass this value back as is without calculating it. It is used only to manually update the validation baseline and does not freeze the runtime schema.
        self.expected_digest = expected_digest
        # The name of the source tool. This field is required for virtual MCPs.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expected_digest is not None:
            result['expectedDigest'] = self.expected_digest

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expectedDigest') is not None:
            self.expected_digest = m.get('expectedDigest')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

