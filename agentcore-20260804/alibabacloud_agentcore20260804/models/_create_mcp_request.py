# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateMcpRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateMcpRequestBody = None,
        client_token: str = None,
    ):
        # The request body.
        self.body = body
        # The reserved query request identifier. The current console backend does not read this parameter and does not provide idempotency guarantees for deduplication or restoring the original processing result based on this identifier.
        self.client_token = client_token

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CreateMcpRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateMcpRequestBody(DaraModel):
    def __init__(
        self,
        addresses: List[str] = None,
        auth: main_models.CreateMcpRequestBodyAuth = None,
        backend_mcp_protocol: str = None,
        custom_tags: List[str] = None,
        deployment_config: main_models.CreateMcpRequestBodyDeploymentConfig = None,
        description: str = None,
        name: str = None,
        origin_protocol_version: str = None,
        permission_mode: str = None,
        protocol: str = None,
        swagger_config: str = None,
        type: str = None,
        virtual_config: main_models.CreateMcpRequestBodyVirtualConfig = None,
    ):
        # The list of MCP service addresses.
        self.addresses = addresses
        # The backend authentication configuration. When enabled is set to true: for DIRECT_PROXY, specify directProxy (name and value); for HTTP_TO_MCP, specify the httpToMcp array (each item includes id, type, and credential; apiKey also requires position and name). Multiple authentication objects are supported, and the first one is the default upstream credential. HTTP_TO_MCP credentials are merged into the securitySchemes of the Swagger document.
        self.auth = auth
        # Optional. Valid values: legacy and modern. This parameter is used only for DIRECT_PROXY. If omitted for direct proxy, the existing default behavior is maintained and no automatic upgrade is performed. The modern value does not support Server-Sent Events (SSE). You can use the backendMcpProtocol and protocol recommended by ProbeMcpOrigin to configure backend access, which does not limit the external protocol conversion compatibility of the gateway. This parameter is not required for CODE_PACKAGE. Valid inputs are ignored and not saved. Function Compute (FC) session affinity is configured only based on protocol and DeploymentConfig.McpConfiguration.SessionMode, and the gateway protocol is determined by the successful probing result after FC deployment. Valid values for HTTP_TO_MCP are ignored and not saved.
        self.backend_mcp_protocol = backend_mcp_protocol
        # The custom tags. Multiple tags are supported.
        self.custom_tags = custom_tags
        # The code deployment configuration. Required when Type is CODE_PACKAGE. When creating a Code artifact, you must specify exactly one of CodeConfiguration.CodePackageToken and CodePackageUrl. CodePackageUrl only supports public Alibaba Cloud OSS HTTP(S) URLs.
        self.deployment_config = deployment_config
        # The description.
        self.description = description
        # The name of the MCP service.
        # 
        # This parameter is required.
        self.name = name
        # Optional. The format is YYYY-MM-DD. You can use the originProtocolVersion recommended by ProbeMcpOrigin. You can specify this parameter during creation and modify it during updates. If omitted during an update, the current value is retained. This parameter only saves and displays the origin protocol date metadata. It is not a software version, does not limit the external protocol of the gateway, and does not control backend requests. If omitted during creation, the value is null, no default value is set, and the date is not restricted by legacy or modern. Valid dates for HTTP_TO_MCP are ignored and not saved.
        self.origin_protocol_version = origin_protocol_version
        # The access permission mode. PUBLIC indicates public access, and CONTROLLED indicates that access is controlled based on permission rules.
        self.permission_mode = permission_mode
        # The MCP protocol.
        self.protocol = protocol
        # Specify this field if the type is HTTP_TO_MCP.
        self.swagger_config = swagger_config
        # The type.
        # 
        # This parameter is required.
        self.type = type
        # The source and tool selection for a virtual MCP. This is used only when the type is VIRTUAL. The tool list can only be updated manually.
        self.virtual_config = virtual_config

    def validate(self):
        if self.auth:
            self.auth.validate()
        if self.deployment_config:
            self.deployment_config.validate()
        if self.virtual_config:
            self.virtual_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addresses is not None:
            result['addresses'] = self.addresses

        if self.auth is not None:
            result['auth'] = self.auth.to_map()

        if self.backend_mcp_protocol is not None:
            result['backendMcpProtocol'] = self.backend_mcp_protocol

        if self.custom_tags is not None:
            result['customTags'] = self.custom_tags

        if self.deployment_config is not None:
            result['deploymentConfig'] = self.deployment_config.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        if self.origin_protocol_version is not None:
            result['originProtocolVersion'] = self.origin_protocol_version

        if self.permission_mode is not None:
            result['permissionMode'] = self.permission_mode

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.swagger_config is not None:
            result['swaggerConfig'] = self.swagger_config

        if self.type is not None:
            result['type'] = self.type

        if self.virtual_config is not None:
            result['virtualConfig'] = self.virtual_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addresses') is not None:
            self.addresses = m.get('addresses')

        if m.get('auth') is not None:
            temp_model = main_models.CreateMcpRequestBodyAuth()
            self.auth = temp_model.from_map(m.get('auth'))

        if m.get('backendMcpProtocol') is not None:
            self.backend_mcp_protocol = m.get('backendMcpProtocol')

        if m.get('customTags') is not None:
            self.custom_tags = m.get('customTags')

        if m.get('deploymentConfig') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfig()
            self.deployment_config = temp_model.from_map(m.get('deploymentConfig'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('originProtocolVersion') is not None:
            self.origin_protocol_version = m.get('originProtocolVersion')

        if m.get('permissionMode') is not None:
            self.permission_mode = m.get('permissionMode')

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('swaggerConfig') is not None:
            self.swagger_config = m.get('swaggerConfig')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('virtualConfig') is not None:
            temp_model = main_models.CreateMcpRequestBodyVirtualConfig()
            self.virtual_config = temp_model.from_map(m.get('virtualConfig'))

        return self

class CreateMcpRequestBodyVirtualConfig(DaraModel):
    def __init__(
        self,
        sources: List[main_models.CreateMcpRequestBodyVirtualConfigSources] = None,
    ):
        # Required for virtual MCP. Specify 1 to 10 different source MCPs.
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
                temp_model = main_models.CreateMcpRequestBodyVirtualConfigSources()
                self.sources.append(temp_model.from_map(k1))

        return self

class CreateMcpRequestBodyVirtualConfigSources(DaraModel):
    def __init__(
        self,
        mcp_server_id: str = None,
        tools: List[main_models.CreateMcpRequestBodyVirtualConfigSourcesTools] = None,
    ):
        # Required for virtual MCP. The ID of the source MCP in the current workspace.
        self.mcp_server_id = mcp_server_id
        # Required for virtual MCP. The manually selected tools. Specify at least one tool for each source, and up to 100 tools in total across all sources.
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
                temp_model = main_models.CreateMcpRequestBodyVirtualConfigSourcesTools()
                self.tools.append(temp_model.from_map(k1))

        return self

class CreateMcpRequestBodyVirtualConfigSourcesTools(DaraModel):
    def __init__(
        self,
        expected_digest: str = None,
        name: str = None,
    ):
        # Required for virtual MCP. The definition digest obtained from the ListMcpTools operation or validation result of the source MCP. The client passes this value back as-is without calculating it. This value is used only as a baseline for manual update validation and does not freeze the runtime schema.
        self.expected_digest = expected_digest
        # Required for virtual MCP. The name of the source tool.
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

class CreateMcpRequestBodyDeploymentConfig(DaraModel):
    def __init__(
        self,
        access_control: main_models.CreateMcpRequestBodyDeploymentConfigAccessControl = None,
        agent_identity_configuration: main_models.CreateMcpRequestBodyDeploymentConfigAgentIdentityConfiguration = None,
        artifact_type: str = None,
        code_configuration: main_models.CreateMcpRequestBodyDeploymentConfigCodeConfiguration = None,
        container_configuration: main_models.CreateMcpRequestBodyDeploymentConfigContainerConfiguration = None,
        hook_configuration: main_models.CreateMcpRequestBodyDeploymentConfigHookConfiguration = None,
        log_configuration: main_models.CreateMcpRequestBodyDeploymentConfigLogConfiguration = None,
        mcp_configuration: main_models.CreateMcpRequestBodyDeploymentConfigMcpConfiguration = None,
        nas_configuration: main_models.CreateMcpRequestBodyDeploymentConfigNasConfiguration = None,
        network_configuration: main_models.CreateMcpRequestBodyDeploymentConfigNetworkConfiguration = None,
        oss_mount_configuration: main_models.CreateMcpRequestBodyDeploymentConfigOssMountConfiguration = None,
        parameter_transform_configuration: main_models.CreateMcpRequestBodyDeploymentConfigParameterTransformConfiguration = None,
        proxy_configuration: main_models.CreateMcpRequestBodyDeploymentConfigProxyConfiguration = None,
        runtime_configuration: main_models.CreateMcpRequestBodyDeploymentConfigRuntimeConfiguration = None,
    ):
        # The MCP entry access control.
        self.access_control = access_control
        # The Agent Identity configuration.
        self.agent_identity_configuration = agent_identity_configuration
        # The artifact type. A value of Code indicates a ZIP code package, and a value of Container indicates a custom container.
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
        # The configuration for parameter transformation and result augmentation.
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
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigAccessControl()
            self.access_control = temp_model.from_map(m.get('accessControl'))

        if m.get('agentIdentityConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigAgentIdentityConfiguration()
            self.agent_identity_configuration = temp_model.from_map(m.get('agentIdentityConfiguration'))

        if m.get('artifactType') is not None:
            self.artifact_type = m.get('artifactType')

        if m.get('codeConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigCodeConfiguration()
            self.code_configuration = temp_model.from_map(m.get('codeConfiguration'))

        if m.get('containerConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigContainerConfiguration()
            self.container_configuration = temp_model.from_map(m.get('containerConfiguration'))

        if m.get('hookConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigHookConfiguration()
            self.hook_configuration = temp_model.from_map(m.get('hookConfiguration'))

        if m.get('logConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigLogConfiguration()
            self.log_configuration = temp_model.from_map(m.get('logConfiguration'))

        if m.get('mcpConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigMcpConfiguration()
            self.mcp_configuration = temp_model.from_map(m.get('mcpConfiguration'))

        if m.get('nasConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigNasConfiguration()
            self.nas_configuration = temp_model.from_map(m.get('nasConfiguration'))

        if m.get('networkConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigNetworkConfiguration()
            self.network_configuration = temp_model.from_map(m.get('networkConfiguration'))

        if m.get('ossMountConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigOssMountConfiguration()
            self.oss_mount_configuration = temp_model.from_map(m.get('ossMountConfiguration'))

        if m.get('parameterTransformConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigParameterTransformConfiguration()
            self.parameter_transform_configuration = temp_model.from_map(m.get('parameterTransformConfiguration'))

        if m.get('proxyConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigProxyConfiguration()
            self.proxy_configuration = temp_model.from_map(m.get('proxyConfiguration'))

        if m.get('runtimeConfiguration') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigRuntimeConfiguration()
            self.runtime_configuration = temp_model.from_map(m.get('runtimeConfiguration'))

        return self

class CreateMcpRequestBodyDeploymentConfigRuntimeConfiguration(DaraModel):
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
        # The CPU specification. Unit: cores. Default value: 0.25.
        self.cpu = cpu
        # The size of the ephemeral disk. Unit: MB. Valid values: 512 and 10240.
        self.disk_size = disk_size
        # The environment variables.
        self.environment_variables = environment_variables
        # The ARN of the RAM role used when user code accesses downstream Alibaba Cloud resources.
        self.execution_role_arn = execution_role_arn
        # The maximum number of concurrent requests per instance. Default value: 200.
        self.instance_concurrency = instance_concurrency
        # The memory specification. Unit: MB. Default value: 512.
        self.memory = memory
        # Default value: 9000.
        self.port = port
        # The timeout period of the function. Unit: seconds. Default value: 300.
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

class CreateMcpRequestBodyDeploymentConfigProxyConfiguration(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to enable the MCP proxy.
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

class CreateMcpRequestBodyDeploymentConfigParameterTransformConfiguration(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        rule_set_id: str = None,
        version: str = None,
    ):
        # Specifies whether to enable parameter transformation and result augmentation.
        self.enabled = enabled
        # The reference to the reserved parameter transformation and result augmentation rule set.
        self.rule_set_id = rule_set_id
        # The version of the transformation rule.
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

class CreateMcpRequestBodyDeploymentConfigOssMountConfiguration(DaraModel):
    def __init__(
        self,
        mount_points: List[main_models.CreateMcpRequestBodyDeploymentConfigOssMountConfigurationMountPoints] = None,
    ):
        # The list of OSS mount targets.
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
                temp_model = main_models.CreateMcpRequestBodyDeploymentConfigOssMountConfigurationMountPoints()
                self.mount_points.append(temp_model.from_map(k1))

        return self

class CreateMcpRequestBodyDeploymentConfigOssMountConfigurationMountPoints(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_path: str = None,
        endpoint: str = None,
        mount_dir: str = None,
        read_only: bool = None,
    ):
        # The name of the OSS bucket.
        self.bucket_name = bucket_name
        # The path in the OSS bucket.
        self.bucket_path = bucket_path
        # The endpoint of the OSS service.
        self.endpoint = endpoint
        # The local mount directory.
        self.mount_dir = mount_dir
        # Specifies whether the mount target is read-only.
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

class CreateMcpRequestBodyDeploymentConfigNetworkConfiguration(DaraModel):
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
        # The ID of the virtual private cloud (VPC).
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

class CreateMcpRequestBodyDeploymentConfigNasConfiguration(DaraModel):
    def __init__(
        self,
        group_id: int = None,
        mount_points: List[main_models.CreateMcpRequestBodyDeploymentConfigNasConfigurationMountPoints] = None,
        user_id: int = None,
    ):
        # The group ID.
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
                temp_model = main_models.CreateMcpRequestBodyDeploymentConfigNasConfigurationMountPoints()
                self.mount_points.append(temp_model.from_map(k1))

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

class CreateMcpRequestBodyDeploymentConfigNasConfigurationMountPoints(DaraModel):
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
        # The service address of the NAS file system.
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

class CreateMcpRequestBodyDeploymentConfigMcpConfiguration(DaraModel):
    def __init__(
        self,
        endpoint_path: str = None,
        session_concurrency_per_instance: int = None,
        session_idle_timeout_seconds: int = None,
        session_max_lifetime_seconds: int = None,
        session_mode: str = None,
    ):
        # Example: /mcp or /sse.
        self.endpoint_path = endpoint_path
        # Currently fixed at 1.
        self.session_concurrency_per_instance = session_concurrency_per_instance
        # Unit: seconds. Default value: 1800.
        self.session_idle_timeout_seconds = session_idle_timeout_seconds
        # Unit: seconds. Default value: 21600.
        self.session_max_lifetime_seconds = session_max_lifetime_seconds
        # Applicable only to StreamableHTTP. The default value is STATEFUL when created. If omitted during an update, the original value is retained. STATELESS disables Function Compute session affinity, and the stdio gateway does not enable stateful mode. Native HTTP services must support stateless MCP themselves.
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

class CreateMcpRequestBodyDeploymentConfigLogConfiguration(DaraModel):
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
        # The start rule for Function Compute log segmentation.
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

class CreateMcpRequestBodyDeploymentConfigHookConfiguration(DaraModel):
    def __init__(
        self,
        hooks: List[main_models.CreateMcpRequestBodyDeploymentConfigHookConfigurationHooks] = None,
    ):
        # The list of hooks executed in array order, including PRE_LIST_TOOLS, PRE_CALL_TOOL, POST_LIST_TOOLS, and POST_CALL_TOOL hooks.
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
                temp_model = main_models.CreateMcpRequestBodyDeploymentConfigHookConfigurationHooks()
                self.hooks.append(temp_model.from_map(k1))

        return self

class CreateMcpRequestBodyDeploymentConfigHookConfigurationHooks(DaraModel):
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
        # The API version of the hook.
        self.api_version = api_version
        # The description of the hook.
        self.description = description
        # Specifies whether to enable the hook.
        self.enabled = enabled
        # The hook event.
        self.event = event
        # The request headers of the hook.
        self.headers = headers
        # The timeout period in milliseconds.
        self.timeout = timeout
        # The callback URL of the hook.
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

class CreateMcpRequestBodyDeploymentConfigContainerConfiguration(DaraModel):
    def __init__(
        self,
        acr_instance_id: str = None,
        command: List[str] = None,
        entrypoint: List[str] = None,
        image: str = None,
        image_registry_type: str = None,
        mcp_runtime_mode: str = None,
        registry_config: main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfig = None,
        source_type: str = None,
    ):
        # The ID of the ACR instance.
        self.acr_instance_id = acr_instance_id
        # The startup command.
        self.command = command
        # The entrypoint parameters of the container.
        self.entrypoint = entrypoint
        # The URL of the container image.
        self.image = image
        # The type of the image registry.
        self.image_registry_type = image_registry_type
        # The MCP runtime mode. Custom containers must expose the standard MCP by themselves. Set the value to SELF_HOSTED.
        self.mcp_runtime_mode = mcp_runtime_mode
        # The custom image registry configuration. This parameter takes effect only when ImageRegistryType is set to CUSTOM. It is used to configure image pull authentication, TLS certificate verification, and the private network for image pulling.
        self.registry_config = registry_config
        # The source type of the container. This parameter is fixed to CONTAINER_IMAGE.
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
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfig()
            self.registry_config = temp_model.from_map(m.get('registryConfig'))

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        return self

class CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfig(DaraModel):
    def __init__(
        self,
        auth_config: main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigAuthConfig = None,
        cert_config: main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigCertConfig = None,
        network_config: main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigNetworkConfig = None,
    ):
        # The authentication configuration of the image registry. Specify this parameter when the image registry requires username and password authentication.
        self.auth_config = auth_config
        # The TLS certificate verification configuration of the image registry.
        self.cert_config = cert_config
        # The network configuration for image pulling. Specify this parameter when the image registry is accessible only within a VPC. Function Compute pulls images through this network.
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
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigAuthConfig()
            self.auth_config = temp_model.from_map(m.get('authConfig'))

        if m.get('certConfig') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigCertConfig()
            self.cert_config = temp_model.from_map(m.get('certConfig'))

        if m.get('networkConfig') is not None:
            temp_model = main_models.CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigNetworkConfig()
            self.network_config = temp_model.from_map(m.get('networkConfig'))

        return self

class CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigNetworkConfig(DaraModel):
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
        # The ID of the VPC where the image registry resides.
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

class CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigCertConfig(DaraModel):
    def __init__(
        self,
        insecure: bool = None,
        root_ca_cert_base_64: str = None,
    ):
        # Specifies whether to skip the verification of the TLS certificate of the image registry. A value of true indicates that the verification is skipped. Default value: false.
        self.insecure = insecure
        # The Base64-encoded root CA certificate of the image registry, which is used to verify self-signed certificates.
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

class CreateMcpRequestBodyDeploymentConfigContainerConfigurationRegistryConfigAuthConfig(DaraModel):
    def __init__(
        self,
        password: str = None,
        user_name: str = None,
    ):
        # The password for the image registry. The password is encrypted and stored on the server, and is not returned in query responses. If you omit this parameter during an update, the existing password is retained.
        self.password = password
        # The username for the image registry.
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

class CreateMcpRequestBodyDeploymentConfigCodeConfiguration(DaraModel):
    def __init__(
        self,
        code_package_token: str = None,
        code_package_url: str = None,
        command: List[str] = None,
        language: str = None,
        oss_bucket_name: str = None,
        oss_object_name: str = None,
    ):
        # The temporary code package token returned by GetMcpCodePackageUploadUrl. It is used to create a code deployment after a presigned upload is completed. You must specify either this parameter or CodePackageUrl.
        self.code_package_token = code_package_token
        # The public Alibaba Cloud OSS HTTP(S) URL that can be directly passed when creating a code deployment. You must specify either this parameter or CodePackageToken. This parameter is only supported by CreateMcp, and is not supported for update and query operations.
        self.code_package_url = code_package_url
        # The complete startup command, passed sequentially by parameter boundaries. For example, when using supergateway to start a stdio MCP, pass supergateway, --stdio, the complete subcommand, and the remaining parameters.
        self.command = command
        # The runtime of the code package. Valid values: python3.13, nodejs22, and java17.
        self.language = language
        # The name of the OSS bucket that belongs to the current Alibaba Cloud account, is in the same region as the workspace, and starts with agentcore-. This matches the default oss:GetObject authorization scope of AliyunServiceRoleForAgentCore. This parameter must be provided in pairs with ossObjectName and is mutually exclusive with codePackageToken and codePackageUrl. Function Compute directly pulls the code for deployment, and the platform does not retain a copy.
        self.oss_bucket_name = oss_bucket_name
        # The relative object key of the ZIP code package in the customer-owned same-region OSS bucket. The key must end with .zip and cannot start with / or \. This parameter must be provided in pairs with ossBucketName.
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

        if self.code_package_url is not None:
            result['codePackageUrl'] = self.code_package_url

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

        if m.get('codePackageUrl') is not None:
            self.code_package_url = m.get('codePackageUrl')

        if m.get('command') is not None:
            self.command = m.get('command')

        if m.get('language') is not None:
            self.language = m.get('language')

        if m.get('ossBucketName') is not None:
            self.oss_bucket_name = m.get('ossBucketName')

        if m.get('ossObjectName') is not None:
            self.oss_object_name = m.get('ossObjectName')

        return self

class CreateMcpRequestBodyDeploymentConfigAgentIdentityConfiguration(DaraModel):
    def __init__(
        self,
        authorization_enabled: bool = None,
        credential_provider_arn: str = None,
        credential_provider_type: str = None,
        enabled: bool = None,
    ):
        # Specifies whether to enable authorization.
        self.authorization_enabled = authorization_enabled
        # The ARN of the credential provider.
        self.credential_provider_arn = credential_provider_arn
        # The type of the credential provider.
        self.credential_provider_type = credential_provider_type
        # Specifies whether to enable Agent Identity.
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

class CreateMcpRequestBodyDeploymentConfigAccessControl(DaraModel):
    def __init__(
        self,
        credential_id: str = None,
        enabled: bool = None,
        mode: str = None,
    ):
        # The AgentCore credential referenced when mode is CREDENTIAL.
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

class CreateMcpRequestBodyAuth(DaraModel):
    def __init__(
        self,
        code_package: main_models.CreateMcpRequestBodyAuthCodePackage = None,
        direct_proxy: main_models.CreateMcpRequestBodyAuthDirectProxy = None,
        enabled: bool = None,
        http_to_mcp: List[main_models.CreateMcpRequestBodyAuthHttpToMcp] = None,
    ):
        # The caller API key authentication configuration for the code package MCP.
        self.code_package = code_package
        # The authentication configuration for the direct proxy.
        self.direct_proxy = direct_proxy
        # Specifies whether to enable the configuration.
        self.enabled = enabled
        # The list of authentication configurations for HTTP_TO_MCP.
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
            temp_model = main_models.CreateMcpRequestBodyAuthCodePackage()
            self.code_package = temp_model.from_map(m.get('codePackage'))

        if m.get('directProxy') is not None:
            temp_model = main_models.CreateMcpRequestBodyAuthDirectProxy()
            self.direct_proxy = temp_model.from_map(m.get('directProxy'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        self.http_to_mcp = []
        if m.get('httpToMcp') is not None:
            for k1 in m.get('httpToMcp'):
                temp_model = main_models.CreateMcpRequestBodyAuthHttpToMcp()
                self.http_to_mcp.append(temp_model.from_map(k1))

        return self

class CreateMcpRequestBodyAuthHttpToMcp(DaraModel):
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
        # The position of the credential.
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

class CreateMcpRequestBodyAuthDirectProxy(DaraModel):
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

class CreateMcpRequestBodyAuthCodePackage(DaraModel):
    def __init__(
        self,
        api_key: str = None,
        header_name: str = None,
    ):
        # The API key used to validate the MCP caller.
        self.api_key = api_key
        # The name of the request header that carries the API key.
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

