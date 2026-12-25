# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateCustomAgentRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateCustomAgentRequestBody = None,
        client_token: str = None,
    ):
        # The JSON configuration of the custom code or image agent. You must specify name, artifact, roleArn, and runtime.
        self.body = body
        # The idempotency token passed as a query parameter. Required when explicitly submitting customImage or container.type=custom. Optional for ACR image and code package submissions. The token must be 1 to 128 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens. Reuse the same token for retries of the same submission. Using the same token with different parameters will be rejected.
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
            temp_model = main_models.CreateCustomAgentRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateCustomAgentRequestBody(DaraModel):
    def __init__(
        self,
        access_mode: str = None,
        access_scope: str = None,
        agentic_fs_mounts: List[main_models.CreateCustomAgentRequestBodyAgenticFsMounts] = None,
        artifact: main_models.CreateCustomAgentRequestBodyArtifact = None,
        custom_image: main_models.CreateCustomAgentRequestBodyCustomImage = None,
        default_endpoint_elasticity_policy: main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicy = None,
        description: str = None,
        environment: main_models.CreateCustomAgentRequestBodyEnvironment = None,
        health_check: main_models.CreateCustomAgentRequestBodyHealthCheck = None,
        logging: main_models.CreateCustomAgentRequestBodyLogging = None,
        name: str = None,
        network: main_models.CreateCustomAgentRequestBodyNetwork = None,
        observability: main_models.CreateCustomAgentRequestBodyObservability = None,
        oss_mounts: List[main_models.CreateCustomAgentRequestBodyOssMounts] = None,
        protocol: List[main_models.CreateCustomAgentRequestBodyProtocol] = None,
        role_arn: str = None,
        runtime: main_models.CreateCustomAgentRequestBodyRuntime = None,
        use_image_cache: bool = None,
        workspace_storage_mount_enabled: bool = None,
    ):
        # The inbound access mode.
        self.access_mode = access_mode
        # The user access scope.
        self.access_scope = access_scope
        # The NAS storage mount configuration. Currently supports the AgenticFS type, which is used to mount file directories in access points to agent runtime instances. The AgenticFS directory mount list. The total number of items with ossMounts cannot exceed 10. If omitted or set to [] during creation, no mounts exist. If omitted during an update, the original value is retained. If set to [], the list is cleared. Null is not accepted.
        self.agentic_fs_mounts = agentic_fs_mounts
        # The deployment artifact configuration. You must specify the service listening port in the port parameter and choose either code or container as the deployment method.
        # 
        # This parameter is required.
        self.artifact = artifact
        # The custom image source. This parameter is required when artifact.container.type is set to custom and can be omitted for other sources.
        self.custom_image = custom_image
        # Optional. For applicable runtime forms, submit the complete policy in the same request when creating the default endpoint. You must include the master switch, basic upper and lower limits, and the complete dynamicPolicy. For explicit watermarks, you must also specify minIdleSessions. The server saves the agent, default endpoint, and policy in a single creation request. If the request fails, no agent without a default endpoint is retained. If omitted, the existing creation behavior is used. You can modify it later by calling UpdateServiceEndpoint.
        self.default_endpoint_elasticity_policy = default_endpoint_elasticity_policy
        # The description of the agent purpose. A maximum of 1,024 characters are allowed after leading and trailing whitespaces are removed.
        self.description = description
        # The environment variable configuration passed to the agent runtime process.
        self.environment = environment
        # The optional HTTP health check configuration. The port field is required when this object is provided. Unspecified fields use default values. Omitting this object during creation means no health check is configured. During an update, omitting this top-level field retains the original configuration, while passing null removes the health check.
        self.health_check = health_check
        # The log delivery configuration for the agent. You can specify the Simple Log Service (SLS) project and Logstore. After a successful creation or update, verify that logs are delivered properly.
        self.logging = logging
        # The name of the custom code or image agent. The length is 1 to 128 characters after leading and trailing spaces are removed. The name must be unique within the same workspace.
        # 
        # This parameter is required.
        self.name = name
        # The network access configuration for the agent. If this object is provided, omitted access items are treated as allowed. The actual accessible scope is still restricted by the workspace network configuration. To retain the original restrictions during an update, specify both accessInternet and accessVpc.
        self.network = network
        # The high-code agent observability configuration.
        self.observability = observability
        # The list of OSS directory mounts. The total number of items in this list and agenticFsMounts cannot exceed 10. The entire list is replaced during an update. Pass an empty array to clear the list.
        self.oss_mounts = oss_mounts
        # The list of invocation protocols supported by the agent. Each item includes the protocol type and optional paths and headers. The entire list is replaced during an update.
        self.protocol = protocol
        # The ARN of the RAM role used by the agent to access user cloud resources. The role must have the permissions to access the cloud resources.
        # 
        # This parameter is required.
        self.role_arn = role_arn
        # The runtime configuration. You must specify both compute and sessionPolicy. Omitted fields in hpa use default values.
        # 
        # This parameter is required.
        self.runtime = runtime
        # If omitted during creation, the default value is false. Explicitly set to true or false. New contracts reject null and invalid types. Existing compatible endpoints are handled according to migration agreements.
        self.use_image_cache = use_image_cache
        # Default value: false. When set to true, the code package or custom image agent mounts the platform or private OSS configured for the current workspace during the first deployment.
        self.workspace_storage_mount_enabled = workspace_storage_mount_enabled

    def validate(self):
        if self.agentic_fs_mounts:
            for v1 in self.agentic_fs_mounts:
                 if v1:
                    v1.validate()
        if self.artifact:
            self.artifact.validate()
        if self.custom_image:
            self.custom_image.validate()
        if self.default_endpoint_elasticity_policy:
            self.default_endpoint_elasticity_policy.validate()
        if self.environment:
            self.environment.validate()
        if self.health_check:
            self.health_check.validate()
        if self.logging:
            self.logging.validate()
        if self.network:
            self.network.validate()
        if self.observability:
            self.observability.validate()
        if self.oss_mounts:
            for v1 in self.oss_mounts:
                 if v1:
                    v1.validate()
        if self.protocol:
            for v1 in self.protocol:
                 if v1:
                    v1.validate()
        if self.runtime:
            self.runtime.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_mode is not None:
            result['accessMode'] = self.access_mode

        if self.access_scope is not None:
            result['accessScope'] = self.access_scope

        result['agenticFsMounts'] = []
        if self.agentic_fs_mounts is not None:
            for k1 in self.agentic_fs_mounts:
                result['agenticFsMounts'].append(k1.to_map() if k1 else None)

        if self.artifact is not None:
            result['artifact'] = self.artifact.to_map()

        if self.custom_image is not None:
            result['customImage'] = self.custom_image.to_map()

        if self.default_endpoint_elasticity_policy is not None:
            result['defaultEndpointElasticityPolicy'] = self.default_endpoint_elasticity_policy.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.environment is not None:
            result['environment'] = self.environment.to_map()

        if self.health_check is not None:
            result['healthCheck'] = self.health_check.to_map()

        if self.logging is not None:
            result['logging'] = self.logging.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.network is not None:
            result['network'] = self.network.to_map()

        if self.observability is not None:
            result['observability'] = self.observability.to_map()

        result['ossMounts'] = []
        if self.oss_mounts is not None:
            for k1 in self.oss_mounts:
                result['ossMounts'].append(k1.to_map() if k1 else None)

        result['protocol'] = []
        if self.protocol is not None:
            for k1 in self.protocol:
                result['protocol'].append(k1.to_map() if k1 else None)

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.runtime is not None:
            result['runtime'] = self.runtime.to_map()

        if self.use_image_cache is not None:
            result['useImageCache'] = self.use_image_cache

        if self.workspace_storage_mount_enabled is not None:
            result['workspaceStorageMountEnabled'] = self.workspace_storage_mount_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessMode') is not None:
            self.access_mode = m.get('accessMode')

        if m.get('accessScope') is not None:
            self.access_scope = m.get('accessScope')

        self.agentic_fs_mounts = []
        if m.get('agenticFsMounts') is not None:
            for k1 in m.get('agenticFsMounts'):
                temp_model = main_models.CreateCustomAgentRequestBodyAgenticFsMounts()
                self.agentic_fs_mounts.append(temp_model.from_map(k1))

        if m.get('artifact') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyArtifact()
            self.artifact = temp_model.from_map(m.get('artifact'))

        if m.get('customImage') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyCustomImage()
            self.custom_image = temp_model.from_map(m.get('customImage'))

        if m.get('defaultEndpointElasticityPolicy') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicy()
            self.default_endpoint_elasticity_policy = temp_model.from_map(m.get('defaultEndpointElasticityPolicy'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('environment') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyEnvironment()
            self.environment = temp_model.from_map(m.get('environment'))

        if m.get('healthCheck') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyHealthCheck()
            self.health_check = temp_model.from_map(m.get('healthCheck'))

        if m.get('logging') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyLogging()
            self.logging = temp_model.from_map(m.get('logging'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('network') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyNetwork()
            self.network = temp_model.from_map(m.get('network'))

        if m.get('observability') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyObservability()
            self.observability = temp_model.from_map(m.get('observability'))

        self.oss_mounts = []
        if m.get('ossMounts') is not None:
            for k1 in m.get('ossMounts'):
                temp_model = main_models.CreateCustomAgentRequestBodyOssMounts()
                self.oss_mounts.append(temp_model.from_map(k1))

        self.protocol = []
        if m.get('protocol') is not None:
            for k1 in m.get('protocol'):
                temp_model = main_models.CreateCustomAgentRequestBodyProtocol()
                self.protocol.append(temp_model.from_map(k1))

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('runtime') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyRuntime()
            self.runtime = temp_model.from_map(m.get('runtime'))

        if m.get('useImageCache') is not None:
            self.use_image_cache = m.get('useImageCache')

        if m.get('workspaceStorageMountEnabled') is not None:
            self.workspace_storage_mount_enabled = m.get('workspaceStorageMountEnabled')

        return self

class CreateCustomAgentRequestBodyRuntime(DaraModel):
    def __init__(
        self,
        compute: main_models.CreateCustomAgentRequestBodyRuntimeCompute = None,
        hpa: main_models.CreateCustomAgentRequestBodyRuntimeHpa = None,
        session_policy: main_models.CreateCustomAgentRequestBodyRuntimeSessionPolicy = None,
    ):
        # The compute resource configuration for the agent runtime instance.
        # 
        # This parameter is required.
        self.compute = compute
        # The elastic scaling and session configuration. Omitted fields use default values. To retain the original policy during an update, submit the complete hpa object or omit the entire runtime object.
        self.hpa = hpa
        # The session policy configuration. Specifies how sessions are associated with requests.
        # 
        # This parameter is required.
        self.session_policy = session_policy

    def validate(self):
        if self.compute:
            self.compute.validate()
        if self.hpa:
            self.hpa.validate()
        if self.session_policy:
            self.session_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compute is not None:
            result['compute'] = self.compute.to_map()

        if self.hpa is not None:
            result['hpa'] = self.hpa.to_map()

        if self.session_policy is not None:
            result['sessionPolicy'] = self.session_policy.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compute') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyRuntimeCompute()
            self.compute = temp_model.from_map(m.get('compute'))

        if m.get('hpa') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyRuntimeHpa()
            self.hpa = temp_model.from_map(m.get('hpa'))

        if m.get('sessionPolicy') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyRuntimeSessionPolicy()
            self.session_policy = temp_model.from_map(m.get('sessionPolicy'))

        return self

class CreateCustomAgentRequestBodyRuntimeSessionPolicy(DaraModel):
    def __init__(
        self,
        header_name: str = None,
        type: str = None,
    ):
        # The name of the request header used for session identification. Required when type is set to ISOLATED_HEADER_FIELD. Must be a valid HTTP request header name. Do not specify this parameter for other policy types.
        self.header_name = header_name
        # The session policy type. Valid values: AFFINITY (session affinity), ISOLATED_HEADER_FIELD (uses the request header specified by headerName to associate sessions), ISOLATED_COOKIE (not recommended), and DISABLED (a compatibility option that returns AFFINITY in the response).
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.header_name is not None:
            result['headerName'] = self.header_name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headerName') is not None:
            self.header_name = m.get('headerName')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class CreateCustomAgentRequestBodyRuntimeHpa(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        max_concurrent_sessions_per_sandbox: int = None,
        max_sandbox_count: int = None,
        min_sandbox_count: int = None,
        session_ttl_seconds: int = None,
    ):
        # Specifies whether to enable elastic scaling. Default value: false.
        # 
        # This parameter is required.
        self.enabled = enabled
        # The maximum number of concurrent sessions allowed per instance. Valid values: 1 to 20. Default value: 20.
        self.max_concurrent_sessions_per_sandbox = max_concurrent_sessions_per_sandbox
        # The maximum number of instances. Valid values: 0 to 100. Default value: 10. This value cannot be less than minSandboxCount.
        self.max_sandbox_count = max_sandbox_count
        # The minimum number of instances. Valid values: 0 to 100. Default value: 1. This value cannot be greater than maxSandboxCount.
        self.min_sandbox_count = min_sandbox_count
        # The maximum idle time for a session, in seconds. Valid values: 60 to 86400. Default value: 600.
        self.session_ttl_seconds = session_ttl_seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.max_concurrent_sessions_per_sandbox is not None:
            result['maxConcurrentSessionsPerSandbox'] = self.max_concurrent_sessions_per_sandbox

        if self.max_sandbox_count is not None:
            result['maxSandboxCount'] = self.max_sandbox_count

        if self.min_sandbox_count is not None:
            result['minSandboxCount'] = self.min_sandbox_count

        if self.session_ttl_seconds is not None:
            result['sessionTtlSeconds'] = self.session_ttl_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('maxConcurrentSessionsPerSandbox') is not None:
            self.max_concurrent_sessions_per_sandbox = m.get('maxConcurrentSessionsPerSandbox')

        if m.get('maxSandboxCount') is not None:
            self.max_sandbox_count = m.get('maxSandboxCount')

        if m.get('minSandboxCount') is not None:
            self.min_sandbox_count = m.get('minSandboxCount')

        if m.get('sessionTtlSeconds') is not None:
            self.session_ttl_seconds = m.get('sessionTtlSeconds')

        return self

class CreateCustomAgentRequestBodyRuntimeCompute(DaraModel):
    def __init__(
        self,
        compute_class: str = None,
    ):
        # The compute specification. INTERACTIVE provides 1 vCPU and 2 GiB of memory. STANDARD provides 2 vCPUs and 4 GiB of memory. HEAVY provides 4 vCPUs and 8 GiB of memory.
        # 
        # This parameter is required.
        self.compute_class = compute_class

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compute_class is not None:
            result['computeClass'] = self.compute_class

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('computeClass') is not None:
            self.compute_class = m.get('computeClass')

        return self

class CreateCustomAgentRequestBodyProtocol(DaraModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        paths: List[main_models.CreateCustomAgentRequestBodyProtocolPaths] = None,
        type: str = None,
    ):
        # The request header configuration for the current protocol. The key is a non-empty request header name, and the value must be a string.
        self.headers = headers
        # The list of API paths corresponding to the current protocol.
        self.paths = paths
        # The invocation protocol type. Valid values: agui (AG-UI protocol), openai-chat-completion (OpenAI Chat Completions compatible protocol), and custom (custom protocol).
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.paths:
            for v1 in self.paths:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.headers is not None:
            result['headers'] = self.headers

        result['paths'] = []
        if self.paths is not None:
            for k1 in self.paths:
                result['paths'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')

        self.paths = []
        if m.get('paths') is not None:
            for k1 in m.get('paths'):
                temp_model = main_models.CreateCustomAgentRequestBodyProtocolPaths()
                self.paths.append(temp_model.from_map(k1))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class CreateCustomAgentRequestBodyProtocolPaths(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
    ):
        # The purpose description of the current API path.
        self.description = description
        # The non-empty API path corresponding to the current protocol.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class CreateCustomAgentRequestBodyOssMounts(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        mount_path: str = None,
        path: str = None,
        read_only: bool = None,
    ):
        # The name of the OSS bucket. Required for each mount item. The name must be 3 to 63 characters in length and can contain only lowercase letters, digits, and hyphens. It cannot start or end with a hyphen.
        self.bucket_name = bucket_name
        # The absolute mount path in the container, such as /data/train. Mount targets cannot be duplicated or form parent-child overrides, and must avoid platform-reserved directories.
        self.mount_path = mount_path
        # The non-empty relative object directory prefix within the bucket. Required for each mount item.
        self.path = path
        # Specifies whether to mount as read-only. true indicates read-only, and false indicates read and write. If omitted, the default value is false.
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

        if self.mount_path is not None:
            result['mountPath'] = self.mount_path

        if self.path is not None:
            result['path'] = self.path

        if self.read_only is not None:
            result['readOnly'] = self.read_only

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bucketName') is not None:
            self.bucket_name = m.get('bucketName')

        if m.get('mountPath') is not None:
            self.mount_path = m.get('mountPath')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('readOnly') is not None:
            self.read_only = m.get('readOnly')

        return self

class CreateCustomAgentRequestBodyObservability(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to enable agent observability.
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

class CreateCustomAgentRequestBodyNetwork(DaraModel):
    def __init__(
        self,
        access_internet: main_models.CreateCustomAgentRequestBodyNetworkAccessInternet = None,
        access_vpc: main_models.CreateCustomAgentRequestBodyNetworkAccessVpc = None,
    ):
        # The Internet access configuration. If this item is omitted, Internet access is not restricted on the agent side. However, the workspace must still allow Internet access.
        self.access_internet = access_internet
        # The user VPC access configuration. If this item is omitted, VPC access is not restricted on the agent side. However, the workspace must be configured to allow access to the user VPC.
        self.access_vpc = access_vpc

    def validate(self):
        if self.access_internet:
            self.access_internet.validate()
        if self.access_vpc:
            self.access_vpc.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_internet is not None:
            result['accessInternet'] = self.access_internet.to_map()

        if self.access_vpc is not None:
            result['accessVpc'] = self.access_vpc.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessInternet') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyNetworkAccessInternet()
            self.access_internet = temp_model.from_map(m.get('accessInternet'))

        if m.get('accessVpc') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyNetworkAccessVpc()
            self.access_vpc = temp_model.from_map(m.get('accessVpc'))

        return self

class CreateCustomAgentRequestBodyNetworkAccessVpc(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to allow the agent to access the user VPC configured for the workspace. A Boolean value is required when accessVpc is configured. The workspace must also allow VPC access for this setting to take effect.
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

class CreateCustomAgentRequestBodyNetworkAccessInternet(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to allow the agent to access the Internet. A Boolean value is required when accessInternet is configured. The workspace must also allow Internet access for this setting to take effect.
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

class CreateCustomAgentRequestBodyLogging(DaraModel):
    def __init__(
        self,
        sls: main_models.CreateCustomAgentRequestBodyLoggingSls = None,
    ):
        # The SLS log delivery destination. When this object is configured, neither project nor logstore can be empty.
        self.sls = sls

    def validate(self):
        if self.sls:
            self.sls.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sls is not None:
            result['sls'] = self.sls.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('sls') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyLoggingSls()
            self.sls = temp_model.from_map(m.get('sls'))

        return self

class CreateCustomAgentRequestBodyLoggingSls(DaraModel):
    def __init__(
        self,
        logstore: str = None,
        project: str = None,
    ):
        # The name of the SLS Logstore that receives agent logs.
        self.logstore = logstore
        # The name of the SLS project that receives agent logs.
        self.project = project

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.logstore is not None:
            result['logstore'] = self.logstore

        if self.project is not None:
            result['project'] = self.project

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('logstore') is not None:
            self.logstore = m.get('logstore')

        if m.get('project') is not None:
            self.project = m.get('project')

        return self

class CreateCustomAgentRequestBodyHealthCheck(DaraModel):
    def __init__(
        self,
        healthy_threshold: int = None,
        interval_seconds: int = None,
        path: str = None,
        port: int = None,
        timeout_seconds: int = None,
        unhealthy_threshold: int = None,
    ):
        # This parameter is currently invalid. Omit this parameter.
        self.healthy_threshold = healthy_threshold
        # The interval between two health checks, in seconds. Must be a positive integer. Default value: 10.
        self.interval_seconds = interval_seconds
        # The HTTP health check path. Must start with a forward slash (/). Default value: /healthz.
        self.path = path
        # The port accessed for health checks. Required when a health check is configured. Valid values: 1 to 65535.
        self.port = port
        # The timeout period for a single health check, in seconds. Must be a positive integer and less than intervalSeconds. Default value: 2.
        self.timeout_seconds = timeout_seconds
        # The number of consecutive health check failures required to mark the instance as unhealthy. Must be a positive integer. Default value: 3.
        self.unhealthy_threshold = unhealthy_threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.healthy_threshold is not None:
            result['healthyThreshold'] = self.healthy_threshold

        if self.interval_seconds is not None:
            result['intervalSeconds'] = self.interval_seconds

        if self.path is not None:
            result['path'] = self.path

        if self.port is not None:
            result['port'] = self.port

        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds

        if self.unhealthy_threshold is not None:
            result['unhealthyThreshold'] = self.unhealthy_threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('healthyThreshold') is not None:
            self.healthy_threshold = m.get('healthyThreshold')

        if m.get('intervalSeconds') is not None:
            self.interval_seconds = m.get('intervalSeconds')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('port') is not None:
            self.port = m.get('port')

        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')

        if m.get('unhealthyThreshold') is not None:
            self.unhealthy_threshold = m.get('unhealthyThreshold')

        return self

class CreateCustomAgentRequestBodyEnvironment(DaraModel):
    def __init__(
        self,
        variables: List[main_models.CreateCustomAgentRequestBodyEnvironmentVariables] = None,
    ):
        # The list of environment variables. Each item includes a name and a value. The entire list is replaced during an update.
        self.variables = variables

    def validate(self):
        if self.variables:
            for v1 in self.variables:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['variables'] = []
        if self.variables is not None:
            for k1 in self.variables:
                result['variables'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.variables = []
        if m.get('variables') is not None:
            for k1 in m.get('variables'):
                temp_model = main_models.CreateCustomAgentRequestBodyEnvironmentVariables()
                self.variables.append(temp_model.from_map(k1))

        return self

class CreateCustomAgentRequestBodyEnvironmentVariables(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: str = None,
    ):
        # The name of the environment variable. It cannot be empty and must be unique within the current list of environment variables.
        # 
        # This parameter is required.
        self.name = name
        # The value of the environment variable. It must be a string. Empty strings are allowed.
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

class CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicy(DaraModel):
    def __init__(
        self,
        dynamic_policy: main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicy = None,
        enabled: bool = None,
        max_sandbox_count: int = None,
        min_idle_sessions: int = None,
        min_sandbox_count: int = None,
        scaling_mode: str = None,
    ):
        # Provide the complete configuration during creation. If omitted during an update, the original configuration is retained. If passed, it is merged by field. Null values are not accepted. The response returns the saved complete configuration. If no dynamic configuration exists in history, it is normalized to enabled=false and policies=[].
        self.dynamic_policy = dynamic_policy
        # Independent of dynamicPolicy.enabled. If omitted during an update, the original value is retained.
        self.enabled = enabled
        # Valid values: 0 to 100. This value cannot be less than minSandboxCount. The basic upper and lower limits are used when dynamic scaling is disabled or no candidates exist.
        self.max_sandbox_count = max_sandbox_count
        # A non-negative integer. Specify this field when explicitly creating a watermark policy. The default value for new forms is 1. The default value for legacy requests is 0. If omitted during an update, the original value is retained. A value of 0 disables extra reservation. During scheduled periods, the previous value is retained. When the watermark takes effect, it cannot exceed the maximum number of instances multiplied by the number of sessions per instance of the bound version. The watermark cannot be enabled if each instance has only one session.
        self.min_idle_sessions = min_idle_sessions
        # Valid values: 0 to 100. This value cannot be greater than maxSandboxCount. Submit this field in pairs with maxSandboxCount during an update. If both are omitted, the original values are retained. If dynamic candidates exist, the dynamic results are not overwritten.
        self.min_sandbox_count = min_sandbox_count
        # SESSION_WATERLINE scales based on the number of idle sessions. SCHEDULED uses enabled non-empty scheduled rules. When updating only the mode, the scheduled switch is toggled synchronously. If both are passed, they must be consistent. Legacy requests can still toggle through dynamicPolicy.
        self.scaling_mode = scaling_mode

    def validate(self):
        if self.dynamic_policy:
            self.dynamic_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dynamic_policy is not None:
            result['dynamicPolicy'] = self.dynamic_policy.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.max_sandbox_count is not None:
            result['maxSandboxCount'] = self.max_sandbox_count

        if self.min_idle_sessions is not None:
            result['minIdleSessions'] = self.min_idle_sessions

        if self.min_sandbox_count is not None:
            result['minSandboxCount'] = self.min_sandbox_count

        if self.scaling_mode is not None:
            result['scalingMode'] = self.scaling_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dynamicPolicy') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicy()
            self.dynamic_policy = temp_model.from_map(m.get('dynamicPolicy'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('maxSandboxCount') is not None:
            self.max_sandbox_count = m.get('maxSandboxCount')

        if m.get('minIdleSessions') is not None:
            self.min_idle_sessions = m.get('minIdleSessions')

        if m.get('minSandboxCount') is not None:
            self.min_sandbox_count = m.get('minSandboxCount')

        if m.get('scalingMode') is not None:
            self.scaling_mode = m.get('scalingMode')

        return self

class CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicy(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        policies: List[main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicyPolicies] = None,
    ):
        # Required during creation. If omitted during an update, the original value is retained. Disabling it retains the existing policies and restores the basic upper and lower limits. Re-enabling it triggers immediate calculation. When finally enabled, policies cannot be empty.
        self.enabled = enabled
        # Required during creation. If omitted during an update, the original list is retained. If passed, the entire list is replaced and not merged by ID. To clear the list, you must also ensure that the final enabled value is false. Each item must be complete. Conditional requirements and cross-field constraints are validated by the server. The display order does not indicate priority.
        self.policies = policies

    def validate(self):
        if self.policies:
            for v1 in self.policies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        result['policies'] = []
        if self.policies is not None:
            for k1 in self.policies:
                result['policies'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        self.policies = []
        if m.get('policies') is not None:
            for k1 in m.get('policies'):
                temp_model = main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicyPolicies()
                self.policies.append(temp_model.from_map(k1))

        return self

class CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicyPolicies(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        id: str = None,
        priority: int = None,
        repeat: str = None,
        start_time: str = None,
        time_points: List[main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicyPoliciesTimePoints] = None,
        time_zone: str = None,
        validity: str = None,
    ):
        # Required only when validity=range. The format is the same as startTime, and the seconds are fixed at 00. It must be later than startTime. The interval does not include the end time. For forever, the start and end times must be omitted. Valid dates and cross-field constraints are validated by the console.
        self.end_time = end_time
        # Required. Must be unique and stable within the endpoint. Generated by the frontend when added, and retained during editing and retries.
        self.id = id
        # Required. 5 indicates normal, and 10 indicates high priority. The default selection for new policies is normal. You must explicitly include it during submission. The API does not set a default value. When the final dynamicPolicy.enabled is true, the validity periods of high-priority policies cannot overlap, but end-to-end connection is allowed. Long-term high-priority policies can overlap with other high-priority policies. When disabled, overlapping drafts can be saved, and the final configuration is validated when re-enabled. The validity of other fields and trigger conflicts within the policy are always validated. priority must be explicitly provided.
        self.priority = priority
        # Required. daily means every day, weekly means every week, and monthly means every month. Only submit the fields corresponding to the cycle.
        self.repeat = repeat
        # Required only when validity=range. Format: YYYY-MM-DDTHH:mm:ss in the policy time zone, without a time zone offset. The seconds are fixed at 00. The interval includes the start time. When editing, existing past start times are retained, and updates or retries are not rejected because they are earlier than the current time.
        self.start_time = start_time
        # Required and non-empty. Each item must be complete. The day of the week or day of the month is configured independently for each item. Within the same policy, daily triggers conflict if the time is the same. weekly and monthly triggers conflict only if the time is the same and the date sets intersect. This is validated by the console.
        self.time_points = time_points
        # Required. A valid IANA time zone. All dates and times in this policy are interpreted in this time zone.
        self.time_zone = time_zone
        # Required. forever indicates long-term validity, and range indicates short-term validity. After expiration, the policy and its trigger results exit the current calculation, and the remaining policies are recalculated. If no candidates exist, the basic values are restored. The saved configuration is not automatically deleted.
        self.validity = validity

    def validate(self):
        if self.time_points:
            for v1 in self.time_points:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.id is not None:
            result['id'] = self.id

        if self.priority is not None:
            result['priority'] = self.priority

        if self.repeat is not None:
            result['repeat'] = self.repeat

        if self.start_time is not None:
            result['startTime'] = self.start_time

        result['timePoints'] = []
        if self.time_points is not None:
            for k1 in self.time_points:
                result['timePoints'].append(k1.to_map() if k1 else None)

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        if self.validity is not None:
            result['validity'] = self.validity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('repeat') is not None:
            self.repeat = m.get('repeat')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        self.time_points = []
        if m.get('timePoints') is not None:
            for k1 in m.get('timePoints'):
                temp_model = main_models.CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicyPoliciesTimePoints()
                self.time_points.append(temp_model.from_map(k1))

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        if m.get('validity') is not None:
            self.validity = m.get('validity')

        return self

class CreateCustomAgentRequestBodyDefaultEndpointElasticityPolicyDynamicPolicyPoliciesTimePoints(DaraModel):
    def __init__(
        self,
        max_instances: int = None,
        min_instances: int = None,
        month_days: List[int] = None,
        time: str = None,
        weekdays: List[int] = None,
    ):
        # Required. Valid values: 1 to 100.
        self.max_instances = max_instances
        # Required. Valid values: 0 to 100. This value cannot be greater than maxInstances in the same item.
        self.min_instances = min_instances
        # Required only for each trigger point of monthly. Must be non-empty and deduplicated. Valid values are integers from 1 to 31. Each row is selected independently. If the date does not exist in the month, it does not trigger and is not postponed to the end of the month. Must be omitted for other cycles.
        self.month_days = month_days
        # Required. Format: HH:mm:ss. Interpreted in the time zone of the policy. Accurate to the minute, and the seconds are fixed at 00.
        self.time = time
        # Required only for each trigger point of weekly. Must be non-empty and deduplicated. Valid values are integers from 1 to 7, where 1 represents Monday and 7 represents Sunday. Each row is selected independently. Must be omitted for other cycles.
        self.weekdays = weekdays

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_instances is not None:
            result['maxInstances'] = self.max_instances

        if self.min_instances is not None:
            result['minInstances'] = self.min_instances

        if self.month_days is not None:
            result['monthDays'] = self.month_days

        if self.time is not None:
            result['time'] = self.time

        if self.weekdays is not None:
            result['weekdays'] = self.weekdays

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxInstances') is not None:
            self.max_instances = m.get('maxInstances')

        if m.get('minInstances') is not None:
            self.min_instances = m.get('minInstances')

        if m.get('monthDays') is not None:
            self.month_days = m.get('monthDays')

        if m.get('time') is not None:
            self.time = m.get('time')

        if m.get('weekdays') is not None:
            self.weekdays = m.get('weekdays')

        return self

class CreateCustomAgentRequestBodyCustomImage(DaraModel):
    def __init__(
        self,
        image: str = None,
        password: str = None,
        pull_network: main_models.CreateCustomAgentRequestBodyCustomImagePullNetwork = None,
        skip_tls_verify: bool = None,
        username: str = None,
    ):
        # The image address. This parameter is required when customImage is submitted and is validated by the backend. Specify the full registry[:port]/repository:tag or registry[:port]/repository@sha256:digest format. Multi-level paths are supported. Do not include the protocol or user information.
        self.image = image
        # The password or token for the repository.
        self.password = password
        # The pull network configuration. This parameter is required when customImage is submitted and is validated by the backend. Specify the complete independent pull network configuration. For public networks, only pass type=public.
        self.pull_network = pull_network
        # Specifies whether to skip HTTPS certificate verification.
        self.skip_tls_verify = skip_tls_verify
        # The username for the repository.
        self.username = username

    def validate(self):
        if self.pull_network:
            self.pull_network.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image is not None:
            result['image'] = self.image

        if self.password is not None:
            result['password'] = self.password

        if self.pull_network is not None:
            result['pullNetwork'] = self.pull_network.to_map()

        if self.skip_tls_verify is not None:
            result['skipTlsVerify'] = self.skip_tls_verify

        if self.username is not None:
            result['username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('image') is not None:
            self.image = m.get('image')

        if m.get('password') is not None:
            self.password = m.get('password')

        if m.get('pullNetwork') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyCustomImagePullNetwork()
            self.pull_network = temp_model.from_map(m.get('pullNetwork'))

        if m.get('skipTlsVerify') is not None:
            self.skip_tls_verify = m.get('skipTlsVerify')

        if m.get('username') is not None:
            self.username = m.get('username')

        return self

class CreateCustomAgentRequestBodyCustomImagePullNetwork(DaraModel):
    def __init__(
        self,
        security_group_id: str = None,
        type: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The vSwitch ID. This parameter is required when type is set to vpc and must belong to the selected VPC.
        self.security_group_id = security_group_id
        # The network type. This parameter is required when pullNetwork is submitted and is validated by the backend. A default public network is created, which is independent of the agent runtime network.
        self.type = type
        # The vSwitch ID. This parameter is required when type is set to vpc and must belong to the selected VPC.
        self.v_switch_id = v_switch_id
        # The VPC ID. This parameter is required when type is set to vpc. The associated account and region are validated by the backend.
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

        if self.type is not None:
            result['type'] = self.type

        if self.v_switch_id is not None:
            result['vSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('vSwitchId') is not None:
            self.v_switch_id = m.get('vSwitchId')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

class CreateCustomAgentRequestBodyArtifact(DaraModel):
    def __init__(
        self,
        code: main_models.CreateCustomAgentRequestBodyArtifactCode = None,
        container: main_models.CreateCustomAgentRequestBodyArtifactContainer = None,
        port: int = None,
    ):
        # The code package deployment configuration. This parameter is mutually exclusive with container. You must provide sourceUri, languageRuntime, and entrypoint at the same time, and specify artifact.port. ZIP and TAR.GZ formats are supported. Dependencies must be included in the package by the caller.
        self.code = code
        # The container image deployment configuration. This parameter is mutually exclusive with code. For Container Registry (ACR) sources, specify type=acr, instanceId, namespace, repo, and tag. For custom sources, specify type=custom and submit the complete customImage.
        self.container = container
        # The TCP port on which the agent service listens. Valid values: 1 to 65535.
        # 
        # This parameter is required.
        self.port = port

    def validate(self):
        if self.code:
            self.code.validate()
        if self.container:
            self.container.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code.to_map()

        if self.container is not None:
            result['container'] = self.container.to_map()

        if self.port is not None:
            result['port'] = self.port

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyArtifactCode()
            self.code = temp_model.from_map(m.get('code'))

        if m.get('container') is not None:
            temp_model = main_models.CreateCustomAgentRequestBodyArtifactContainer()
            self.container = temp_model.from_map(m.get('container'))

        if m.get('port') is not None:
            self.port = m.get('port')

        return self

class CreateCustomAgentRequestBodyArtifactContainer(DaraModel):
    def __init__(
        self,
        account_type: str = None,
        entrypoint: str = None,
        image: str = None,
        instance_id: str = None,
        namespace: str = None,
        repo: str = None,
        tag: str = None,
        type: str = None,
    ):
        # The account to which the ACR image belongs. By default, this parameter is processed as current. For cross-account access, use other.
        self.account_type = account_type
        # The optional image startup command. If specified, it must be a non-empty string. If omitted, the default startup method of the image is used.
        self.entrypoint = entrypoint
        # The original image address for cross-account ACR. This parameter is required when the source is explicitly submitted. Specify registry/namespace/repo:tag or registry/namespace/repo@sha256:<64-character lowercase hexadecimal>. Omit the protocol prefix. Both address formats support direct pull and caching.
        self.image = image
        # The ID of the ACR instance to which the image repository belongs. This parameter cannot be empty.
        self.instance_id = instance_id
        # The namespace to which the ACR image repository belongs. This parameter cannot be empty.
        self.namespace = namespace
        # The name of the image repository in the ACR namespace. This parameter cannot be empty.
        self.repo = repo
        # The image tag used for deployment. This parameter cannot be empty. When you update the tag, you must also provide artifact.port and other required image fields.
        self.tag = tag
        # The image source type. A value of acr indicates an ACR image, and custom indicates a custom image source. For the configuration of the corresponding source, refer to the descriptions of artifact.container and customImage.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_type is not None:
            result['accountType'] = self.account_type

        if self.entrypoint is not None:
            result['entrypoint'] = self.entrypoint

        if self.image is not None:
            result['image'] = self.image

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.repo is not None:
            result['repo'] = self.repo

        if self.tag is not None:
            result['tag'] = self.tag

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accountType') is not None:
            self.account_type = m.get('accountType')

        if m.get('entrypoint') is not None:
            self.entrypoint = m.get('entrypoint')

        if m.get('image') is not None:
            self.image = m.get('image')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('repo') is not None:
            self.repo = m.get('repo')

        if m.get('tag') is not None:
            self.tag = m.get('tag')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class CreateCustomAgentRequestBodyArtifactCode(DaraModel):
    def __init__(
        self,
        entrypoint: str = None,
        language_runtime: str = None,
        source_uri: str = None,
    ):
        # The startup command for the code package. This parameter is required in code package mode. The working directory is the root directory of the extracted code, which is /code. Example: python main.py. Quotes and escape characters are supported. Environment variables, pipes, and logical operations are not automatically expanded. For complex commands, use a script within the package.
        # 
        # This parameter is required.
        self.entrypoint = entrypoint
        # The identifier of the code runtime environment, such as python3.12. When you create or switch the environment, use the identifier returned by ListAgentCodeRuntimes. The identifier is validated by the current version catalog and is not a fixed enum value.
        # 
        # This parameter is required.
        self.language_runtime = language_runtime
        # The source URI of the code package. OSS URIs (oss://) or HTTPS object URLs of standard OSS public domain names (including OSS signed URLs) are supported. External sites, custom domain names, or extra authentication request headers are not supported. After a local upload, use the sourceUri returned by GetAgentCodePackageUploadUrl. The URI is re-validated and transferred during creation or update. After it is saved, a fixed oss:// URI of the platform is returned. You can reuse this fixed URI for regular updates.
        # 
        # This parameter is required.
        self.source_uri = source_uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entrypoint is not None:
            result['entrypoint'] = self.entrypoint

        if self.language_runtime is not None:
            result['languageRuntime'] = self.language_runtime

        if self.source_uri is not None:
            result['sourceUri'] = self.source_uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entrypoint') is not None:
            self.entrypoint = m.get('entrypoint')

        if m.get('languageRuntime') is not None:
            self.language_runtime = m.get('languageRuntime')

        if m.get('sourceUri') is not None:
            self.source_uri = m.get('sourceUri')

        return self

class CreateCustomAgentRequestBodyAgenticFsMounts(DaraModel):
    def __init__(
        self,
        access_point_id: str = None,
        file_system_id: str = None,
        mount_path: str = None,
        path: str = None,
        read_only: bool = None,
        server: str = None,
    ):
        # The NAS access point ID. Optional. Provided in pairs with fileSystemId. Must correspond to the server. Used for edit echo and RAM authorization.
        self.access_point_id = access_point_id
        # The NAS file system ID. Optional. Provided in pairs with accessPointId. Must correspond to the server. Used for edit echo and RAM authorization.
        self.file_system_id = file_system_id
        # The absolute mount path in the container, such as /data/train. Mount targets cannot be duplicated or form parent-child overrides, and must avoid platform-reserved directories.
        self.mount_path = mount_path
        # The existing non-empty relative directory under the AccessPoint. Required for each mount item. Root directories, absolute paths, or parent directory jumps are not allowed.
        self.path = path
        # Specifies whether to mount as read-only. true indicates read-only, and false indicates read and write. If omitted, the default value is false.
        self.read_only = read_only
        # The AccessPoint domain name. Required for each mount item. Uses the DomainName from the NAS ListAccessPoints response. Does not include the protocol, port, or path.
        self.server = server

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_point_id is not None:
            result['accessPointId'] = self.access_point_id

        if self.file_system_id is not None:
            result['fileSystemId'] = self.file_system_id

        if self.mount_path is not None:
            result['mountPath'] = self.mount_path

        if self.path is not None:
            result['path'] = self.path

        if self.read_only is not None:
            result['readOnly'] = self.read_only

        if self.server is not None:
            result['server'] = self.server

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessPointId') is not None:
            self.access_point_id = m.get('accessPointId')

        if m.get('fileSystemId') is not None:
            self.file_system_id = m.get('fileSystemId')

        if m.get('mountPath') is not None:
            self.mount_path = m.get('mountPath')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('readOnly') is not None:
            self.read_only = m.get('readOnly')

        if m.get('server') is not None:
            self.server = m.get('server')

        return self

