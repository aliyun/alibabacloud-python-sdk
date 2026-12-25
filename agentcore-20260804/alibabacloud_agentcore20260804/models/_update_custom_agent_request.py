# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateCustomAgentRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateCustomAgentRequestBody = None,
        client_token: str = None,
    ):
        # The update configuration of the custom code or image agent. You must provide at least one top-level field. Omitted top-level fields retain their original values. When submitting artifact, specify port and the required fields for the corresponding artifact source. If a complete runtime configuration already exists, you only need to submit the fields to be modified for runtime. environment.variables and other arrays are replaced as complete lists.
        self.body = body
        # The idempotency token passed as a query parameter. This field is required when explicitly submitting customImage or container.type=custom, and optional for ACR image and code package submissions. The token must be 1 to 128 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens. Reuse the same token for retries of the same submission. Using the same token with different parameters will be rejected.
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
            temp_model = main_models.UpdateCustomAgentRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class UpdateCustomAgentRequestBody(DaraModel):
    def __init__(
        self,
        access_mode: str = None,
        access_scope: str = None,
        agentic_fs_mounts: List[main_models.UpdateCustomAgentRequestBodyAgenticFsMounts] = None,
        artifact: main_models.UpdateCustomAgentRequestBodyArtifact = None,
        custom_image: main_models.UpdateCustomAgentRequestBodyCustomImage = None,
        description: str = None,
        environment: main_models.UpdateCustomAgentRequestBodyEnvironment = None,
        health_check: main_models.UpdateCustomAgentRequestBodyHealthCheck = None,
        logging: main_models.UpdateCustomAgentRequestBodyLogging = None,
        name: str = None,
        network: main_models.UpdateCustomAgentRequestBodyNetwork = None,
        observability: main_models.UpdateCustomAgentRequestBodyObservability = None,
        oss_mounts: List[main_models.UpdateCustomAgentRequestBodyOssMounts] = None,
        protocol: List[main_models.UpdateCustomAgentRequestBodyProtocol] = None,
        role_arn: str = None,
        runtime: main_models.UpdateCustomAgentRequestBodyRuntime = None,
        use_image_cache: bool = None,
        workspace_storage_mount_enabled: bool = None,
    ):
        # The inbound access mode.
        self.access_mode = access_mode
        # The user access scope.
        self.access_scope = access_scope
        # The NAS storage mount configuration. Currently, the AgenticFS type is supported, which is used to mount file directories in access points to agent runtime instances. The AgenticFS directory mount list and ossMounts can have a total of up to 10 items. Omitting it or passing [] during creation indicates no mounts. Omitting it during an update retains the original value, and passing [] clears it. It does not accept null.
        self.agentic_fs_mounts = agentic_fs_mounts
        # The deployment artifact update configuration. If the entire artifact object is omitted, the original configuration is retained. When submitting this object, specify the port and the required fields for the selected source. Only one source, either code or container, can be specified.
        self.artifact = artifact
        # Omitting it retains the source. Submitting it completely indicates actively updating the custom image. You do not need to submit it if only the port and startup command change.
        self.custom_image = custom_image
        # The description of the agent purpose. The maximum length is 1024 characters after removing leading and trailing spaces. Omitting it retains the original value. Passing null clears the description.
        self.description = description
        # The user environment variable configuration for the agent process. If the entire environment object is omitted, the original value is retained. If variables is provided, the list is replaced as a whole, and the variables to be retained must be submitted together. Setting variables to an empty array, setting environment to null, or providing environment but omitting variables clears the user-configured environment variables.
        self.environment = environment
        # The optional HTTP health check configuration. If this object is provided, the port field is required, and other unspecified fields use default values. Omitting this field during creation means no health check is configured. During an update, omitting this top-level field retains the original configuration, while passing null removes the health check.
        self.health_check = health_check
        # The agent log delivery configuration. You can specify the Simple Log Service project and Logstore. After a successful creation or update, verify whether logs are delivered properly.
        self.logging = logging
        # The name of the custom code or image agent. The length is 1 to 128 characters after removing leading and trailing spaces. It cannot be duplicated in the same workspace. Omitting it retains the original value. It cannot be null or a blank name.
        self.name = name
        # The network access configuration of the agent. When this object is provided, omitted access items are processed as allowed. The actual accessible range is still limited by the network configuration of the workspace. To retain the original restrictions during an update, specify both accessInternet and accessVpc.
        self.network = network
        # The high-code agent observability configuration.
        self.observability = observability
        # The list of OSS directory mounts. The total number of items combined with agenticFsMounts cannot exceed 10. During an update, this list is replaced entirely. Pass an empty array [] to clear the mounts.
        self.oss_mounts = oss_mounts
        # The list of invocation protocols supported by the agent. Each item includes the protocol type and optional paths and request headers. During an update, this list is replaced entirely.
        self.protocol = protocol
        # The ARN of the RAM role used by the agent to access user cloud resources. The role must have the permissions to access the cloud resources.
        self.role_arn = role_arn
        # The runtime configuration. If a complete configuration already exists, the server merges the submitted fields with the original configuration for verification. You can specify only compute, sessionPolicy, or hpa. Omitted fields retain their original values. When you set the configuration for the first time or reset it after clearing, you must specify both compute and sessionPolicy. To clear the entire configuration, explicitly set runtime to null. You cannot clear compute or sessionPolicy individually.
        self.runtime = runtime
        # If not passed during an update, the original value is retained. Explicit true or false settings do not automatically default to false. New contracts reject null and invalid types. Existing compatible entry points are processed according to migration agreements. In the current phase, the custom source is normalized to false by the console and omitted by the frontend. Explicit true is rejected. Platform copies are still retained.
        self.use_image_cache = use_image_cache
        # Specifies whether to mount the workspace storage.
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
                temp_model = main_models.UpdateCustomAgentRequestBodyAgenticFsMounts()
                self.agentic_fs_mounts.append(temp_model.from_map(k1))

        if m.get('artifact') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyArtifact()
            self.artifact = temp_model.from_map(m.get('artifact'))

        if m.get('customImage') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyCustomImage()
            self.custom_image = temp_model.from_map(m.get('customImage'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('environment') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyEnvironment()
            self.environment = temp_model.from_map(m.get('environment'))

        if m.get('healthCheck') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyHealthCheck()
            self.health_check = temp_model.from_map(m.get('healthCheck'))

        if m.get('logging') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyLogging()
            self.logging = temp_model.from_map(m.get('logging'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('network') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyNetwork()
            self.network = temp_model.from_map(m.get('network'))

        if m.get('observability') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyObservability()
            self.observability = temp_model.from_map(m.get('observability'))

        self.oss_mounts = []
        if m.get('ossMounts') is not None:
            for k1 in m.get('ossMounts'):
                temp_model = main_models.UpdateCustomAgentRequestBodyOssMounts()
                self.oss_mounts.append(temp_model.from_map(k1))

        self.protocol = []
        if m.get('protocol') is not None:
            for k1 in m.get('protocol'):
                temp_model = main_models.UpdateCustomAgentRequestBodyProtocol()
                self.protocol.append(temp_model.from_map(k1))

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('runtime') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyRuntime()
            self.runtime = temp_model.from_map(m.get('runtime'))

        if m.get('useImageCache') is not None:
            self.use_image_cache = m.get('useImageCache')

        if m.get('workspaceStorageMountEnabled') is not None:
            self.workspace_storage_mount_enabled = m.get('workspaceStorageMountEnabled')

        return self

class UpdateCustomAgentRequestBodyRuntime(DaraModel):
    def __init__(
        self,
        compute: main_models.UpdateCustomAgentRequestBodyRuntimeCompute = None,
        hpa: main_models.UpdateCustomAgentRequestBodyRuntimeHpa = None,
        session_policy: main_models.UpdateCustomAgentRequestBodyRuntimeSessionPolicy = None,
    ):
        # The compute specification. If a complete runtime configuration already exists, you can update this parameter individually. If omitted, the original value is retained. When you submit compute, you must specify computeClass.
        self.compute = compute
        # The elasticity and session configuration. Fields are merged, and omitted items retain their original values. You can update the concurrency limit or idle timeout individually without submitting enabled or the upper and lower limits of the instance count. For the default endpoints of Router and hybrid ingress, use UpdateServiceEndpoint to switch elasticity.
        self.hpa = hpa
        # The session policy. If a complete runtime configuration already exists, you can update this parameter individually. If omitted, the original value is retained. When you submit sessionPolicy, you must specify type.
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
            temp_model = main_models.UpdateCustomAgentRequestBodyRuntimeCompute()
            self.compute = temp_model.from_map(m.get('compute'))

        if m.get('hpa') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyRuntimeHpa()
            self.hpa = temp_model.from_map(m.get('hpa'))

        if m.get('sessionPolicy') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyRuntimeSessionPolicy()
            self.session_policy = temp_model.from_map(m.get('sessionPolicy'))

        return self

class UpdateCustomAgentRequestBodyRuntimeSessionPolicy(DaraModel):
    def __init__(
        self,
        header_name: str = None,
        type: str = None,
    ):
        # The name of the request header used for session identification. This parameter is required when type is set to ISOLATED_HEADER_FIELD and must be a valid HTTP request header name. Do not specify this parameter for other policies.
        self.header_name = header_name
        # The type of the session policy. Valid values: AFFINITY: session affinity; ISOLATED_HEADER_FIELD: uses the request header specified by headerName to associate sessions; ISOLATED_COOKIE: not recommended; DISABLED: compatibility option, where the response returns AFFINITY.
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

class UpdateCustomAgentRequestBodyRuntimeHpa(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        max_concurrent_sessions_per_sandbox: int = None,
        max_sandbox_count: int = None,
        min_sandbox_count: int = None,
        session_ttl_seconds: int = None,
    ):
        # The elasticity switch. For Router and hybrid ingress, omit this field or keep the original value, and use UpdateServiceEndpoint to switch the switch. Direct switching returns InvalidParameter.Runtime.Hpa.Enabled. For compatibility with legacy forms, if you submit runtime.compute.computeClass, enabled=true, and the other four non-empty HPA fields at the same time, the original switch is retained. If the original value is false, the return value and query result remain false even if the update is successful. For pure GATEWAY_API default ingress, you can modify the switch by using this operation.
        self.enabled = enabled
        # The upper limit of concurrent sessions per instance. Valid values: 1 to 100. If omitted, the original value is retained. If you explicitly pass null, the value is restored to 20. For example, if the original value is 5 and you only update the idle timeout, the value remains 5.
        self.max_concurrent_sessions_per_sandbox = max_concurrent_sessions_per_sandbox
        # The upper limit of the instance count. Valid values: 0 to 100. The value cannot be less than the updated lower limit. If omitted, the original value is retained. You can modify this parameter when the default endpoint inherits the agent configuration. If an independent elastic policy already exists, use UpdateServiceEndpoint to modify it.
        self.max_sandbox_count = max_sandbox_count
        # The lower limit of the instance count. Valid values: 0 to 100. The value cannot exceed the updated upper limit. If omitted, the original value is retained. You can modify this parameter when the default endpoint inherits the agent configuration. If an independent elastic policy already exists, use UpdateServiceEndpoint to modify it.
        self.min_sandbox_count = min_sandbox_count
        # The session idle timeout, in seconds. Valid values: 20 to 86400. If omitted, the original value is retained. If you explicitly pass null, the value is restored to 600 seconds. For example, if the original value is 3600 and you only update the concurrency limit, the value remains 3600.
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

class UpdateCustomAgentRequestBodyRuntimeCompute(DaraModel):
    def __init__(
        self,
        compute_class: str = None,
    ):
        # The compute specification. Valid values: INTERACTIVE: 1 vCPU and 2 GiB of memory; STANDARD: 2 vCPUs and 4 GiB of memory; HEAVY: 4 vCPUs and 8 GiB of memory.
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

class UpdateCustomAgentRequestBodyProtocol(DaraModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        paths: List[main_models.UpdateCustomAgentRequestBodyProtocolPaths] = None,
        type: str = None,
    ):
        # The request header configuration for the current protocol. The key is a non-empty request header name, and the value must be a string.
        self.headers = headers
        # The list of API paths corresponding to the current protocol.
        self.paths = paths
        # The invocation protocol type. Valid values:
        # - agui: AG-UI protocol.
        # - openai-chat-completion: OpenAI Chat Completions compatible protocol.
        # - custom: Custom protocol.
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
                temp_model = main_models.UpdateCustomAgentRequestBodyProtocolPaths()
                self.paths.append(temp_model.from_map(k1))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class UpdateCustomAgentRequestBodyProtocolPaths(DaraModel):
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

class UpdateCustomAgentRequestBodyOssMounts(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        mount_path: str = None,
        path: str = None,
        read_only: bool = None,
    ):
        # The name of the OSS bucket. This field is required for each mount item. The name must be 3 to 63 characters in length and can contain only lowercase letters, digits, and hyphens. It cannot start or end with a hyphen.
        self.bucket_name = bucket_name
        # The absolute mount path in the container, such as /data/train. Mount targets must not be duplicated or form parent-child overrides, and must avoid platform reserved directories.
        self.mount_path = mount_path
        # This field is required for each OSS mount item. Pass / to mount the entire bucket, or pass a non-empty object prefix such as datasets/train. Path segments like .. are not supported.
        self.path = path
        # Specifies whether the mount is read-only. true indicates read-only, and false indicates read and write. The default value is false when omitted.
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

class UpdateCustomAgentRequestBodyObservability(DaraModel):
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

class UpdateCustomAgentRequestBodyNetwork(DaraModel):
    def __init__(
        self,
        access_internet: main_models.UpdateCustomAgentRequestBodyNetworkAccessInternet = None,
        access_vpc: main_models.UpdateCustomAgentRequestBodyNetworkAccessVpc = None,
    ):
        # The Internet access configuration. If this access item is omitted, the agent does not restrict Internet access. However, the workspace must still allow Internet access.
        self.access_internet = access_internet
        # The user VPC access configuration. If this access item is omitted, the agent does not restrict VPC access. However, the workspace must still be configured to allow access to the user VPC.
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
            temp_model = main_models.UpdateCustomAgentRequestBodyNetworkAccessInternet()
            self.access_internet = temp_model.from_map(m.get('accessInternet'))

        if m.get('accessVpc') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyNetworkAccessVpc()
            self.access_vpc = temp_model.from_map(m.get('accessVpc'))

        return self

class UpdateCustomAgentRequestBodyNetworkAccessVpc(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to allow the agent to access the user VPC configured for the workspace. A Boolean value must be provided when you configure accessVpc. For this configuration to take effect, the workspace must also allow VPC access.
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

class UpdateCustomAgentRequestBodyNetworkAccessInternet(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to allow the agent to access the Internet. A Boolean value must be provided when you configure accessInternet. For this configuration to take effect, the workspace must also allow Internet access.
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

class UpdateCustomAgentRequestBodyLogging(DaraModel):
    def __init__(
        self,
        sls: main_models.UpdateCustomAgentRequestBodyLoggingSls = None,
    ):
        # The Simple Log Service log delivery destination. When you update this object, you must specify both project and logstore, and they cannot be empty.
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
            temp_model = main_models.UpdateCustomAgentRequestBodyLoggingSls()
            self.sls = temp_model.from_map(m.get('sls'))

        return self

class UpdateCustomAgentRequestBodyLoggingSls(DaraModel):
    def __init__(
        self,
        logstore: str = None,
        project: str = None,
    ):
        # The name of the Simple Log Service Logstore that receives agent logs.
        self.logstore = logstore
        # The name of the Simple Log Service project that receives agent logs.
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

class UpdateCustomAgentRequestBodyHealthCheck(DaraModel):
    def __init__(
        self,
        healthy_threshold: int = None,
        interval_seconds: int = None,
        path: str = None,
        port: int = None,
        timeout_seconds: int = None,
        unhealthy_threshold: int = None,
    ):
        # This parameter is currently invalid. Omit this field.
        self.healthy_threshold = healthy_threshold
        # The interval between two health checks, in seconds. It must be a positive integer. If omitted, the default value is 10.
        self.interval_seconds = interval_seconds
        # The HTTP health check path. It must start with a forward slash (/). If omitted, the default value is /healthz.
        self.path = path
        # The port accessed for health checks. This field is required when configuring a health check. Valid values: 1 to 65535.
        self.port = port
        # The timeout for a single health check, in seconds. It must be a positive integer and less than intervalSeconds. If omitted, the default value is 2.
        self.timeout_seconds = timeout_seconds
        # The number of consecutive health check failures required to mark the instance as unhealthy. It must be a positive integer. If omitted, the default value is 3.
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

class UpdateCustomAgentRequestBodyEnvironment(DaraModel):
    def __init__(
        self,
        variables: List[main_models.UpdateCustomAgentRequestBodyEnvironmentVariables] = None,
    ):
        # The complete list of user environment variables. A non-empty list replaces the original list as a whole, and an empty array clears the list. The name of each item must be non-empty and unique in the list. The value must be a string, and empty strings are allowed.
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
                temp_model = main_models.UpdateCustomAgentRequestBodyEnvironmentVariables()
                self.variables.append(temp_model.from_map(k1))

        return self

class UpdateCustomAgentRequestBodyEnvironmentVariables(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: str = None,
    ):
        # The name of the environment variable. This parameter cannot be empty and must be unique in the current environment variable list.
        # 
        # This parameter is required.
        self.name = name
        # The value of the environment variable. The value must be a string, and empty strings are allowed.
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

class UpdateCustomAgentRequestBodyCustomImage(DaraModel):
    def __init__(
        self,
        image: str = None,
        password: str = None,
        pull_network: main_models.UpdateCustomAgentRequestBodyCustomImagePullNetwork = None,
        skip_tls_verify: bool = None,
        username: str = None,
    ):
        # Required when submitting customImage and verified by the backend. It is the complete registry[:port]/repository:tag or registry[:port]/repository@sha256:digest. It supports multi-level paths and does not include a protocol or user information.
        self.image = image
        # The password or token for the current repository.
        self.password = password
        # Required when submitting customImage and verified by the backend. It is the complete independent pull network configuration. For the public network, only pass type=public.
        self.pull_network = pull_network
        # Specifies whether to skip HTTPS certificate verification.
        self.skip_tls_verify = skip_tls_verify
        # The username for the current repository.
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
            temp_model = main_models.UpdateCustomAgentRequestBodyCustomImagePullNetwork()
            self.pull_network = temp_model.from_map(m.get('pullNetwork'))

        if m.get('skipTlsVerify') is not None:
            self.skip_tls_verify = m.get('skipTlsVerify')

        if m.get('username') is not None:
            self.username = m.get('username')

        return self

class UpdateCustomAgentRequestBodyCustomImagePullNetwork(DaraModel):
    def __init__(
        self,
        security_group_id: str = None,
        type: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # Required when type=vpc. It must belong to the selected VPC.
        self.security_group_id = security_group_id
        # Required when submitting pullNetwork and verified by the backend. The default is the public network for new creations. It is independent of the agent runtime network.
        self.type = type
        # Required when type=vpc. It must belong to the selected VPC.
        self.v_switch_id = v_switch_id
        # Required when type=vpc. The associated account and region are verified by the backend.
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

class UpdateCustomAgentRequestBodyArtifact(DaraModel):
    def __init__(
        self,
        code: main_models.UpdateCustomAgentRequestBodyArtifactCode = None,
        container: main_models.UpdateCustomAgentRequestBodyArtifactContainer = None,
        port: int = None,
    ):
        # The code package deployment configuration. This parameter is mutually exclusive with container. You must specify sourceUri, languageRuntime, and entrypoint at the same time, and specify artifact.port. ZIP and TAR.GZ formats are supported. Dependencies must be provided by the caller within the package.
        self.code = code
        # The container image deployment configuration. This parameter is mutually exclusive with code. For an ACR source, specify type=acr, instanceId, namespace, repo, and tag. For a custom source, specify type=custom and submit the complete customImage.
        self.container = container
        # The TCP port that the agent service listens on. Valid values: 1 to 65535. This parameter is required when you submit the artifact object. If the entire artifact object is omitted, the original artifact configuration is retained.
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
            temp_model = main_models.UpdateCustomAgentRequestBodyArtifactCode()
            self.code = temp_model.from_map(m.get('code'))

        if m.get('container') is not None:
            temp_model = main_models.UpdateCustomAgentRequestBodyArtifactContainer()
            self.container = temp_model.from_map(m.get('container'))

        if m.get('port') is not None:
            self.port = m.get('port')

        return self

class UpdateCustomAgentRequestBodyArtifactContainer(DaraModel):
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
        # The optional executable program and startup parameters. If specified, this parameter must be a non-empty string. If you submit the container object without specifying entrypoint, the default startup method of the image is used. Quotes and escape characters are supported. Variables, pipes, and logical operations are not automatically expanded.
        self.entrypoint = entrypoint
        # The original image address for cross-account ACR. This parameter is required when you explicitly submit the source. Specify the address in the registry/namespace/repo:tag or registry/namespace/repo@sha256:<64-character lowercase hexadecimal> format, and omit the protocol prefix. Both address formats support direct pull and caching.
        self.image = image
        # The ID of the ACR instance to which the image repository belongs. This parameter cannot be empty.
        self.instance_id = instance_id
        # The namespace to which the ACR image repository belongs. This parameter cannot be empty.
        self.namespace = namespace
        # The name of the image repository in the ACR namespace. This parameter cannot be empty.
        self.repo = repo
        # The ACR image tag. This parameter is required when you submit the ACR container configuration and must be a non-empty string, such as v1.0.1. When you update the tag, specify artifact.port and the type, instanceId, namespace, and repo parameters in the container configuration at the same time.
        self.tag = tag
        # The type of the image source. A value of acr indicates an ACR image. A value of custom indicates a custom image source. For the configuration of the corresponding source, see the descriptions of artifact.container and customImage.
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

class UpdateCustomAgentRequestBodyArtifactCode(DaraModel):
    def __init__(
        self,
        entrypoint: str = None,
        language_runtime: str = None,
        source_uri: str = None,
    ):
        # The startup command of the code package. This parameter is required in code package mode. The working directory is the root directory of the extracted code, which is /code. Example: python main.py. Quotes and escape characters are supported. Environment variables, pipes, and logical operations are not automatically expanded. For complex commands, use scripts within the package.
        self.entrypoint = entrypoint
        # The identifier of the code runtime environment, such as python3.12. When you create or switch the environment, use the identifier returned by ListAgentCodeRuntimes. The identifier is verified by the current version catalog and is not a fixed enumeration.
        self.language_runtime = language_runtime
        # The source URI of the code package. OSS URIs (oss://) and HTTPS object URLs of standard OSS public domain names, including OSS signed URLs, are supported. External sites, custom domain names, and additional authentication request headers are not supported. After a local upload, use the sourceUri returned by GetAgentCodePackageUploadUrl. The URI is re-verified and transferred during creation or update. After the URI is saved, a fixed oss:// URI of the platform is returned. You can reuse this fixed URI for regular updates.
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

class UpdateCustomAgentRequestBodyAgenticFsMounts(DaraModel):
    def __init__(
        self,
        access_point_id: str = None,
        file_system_id: str = None,
        mount_path: str = None,
        path: str = None,
        read_only: bool = None,
        server: str = None,
    ):
        # The ID of the NAS access point. It is optional and provided in pairs with fileSystemId. It must correspond to the server and is used for form population and RAM authorization.
        self.access_point_id = access_point_id
        # The ID of the NAS file system. It is optional and provided in pairs with accessPointId. It must correspond to the server and is used for form population and RAM authorization.
        self.file_system_id = file_system_id
        # The absolute mount path in the container, such as /data/train. Mount targets must not be duplicated or form parent-child overrides, and must avoid platform reserved directories.
        self.mount_path = mount_path
        # An existing non-empty relative directory under the access point. It is required for each mount item and verified by the backend. Root directories, absolute paths, or parent directory jumps are not allowed.
        self.path = path
        # Specifies whether the mount is read-only. true indicates read-only, and false indicates read and write. The default value is false when omitted.
        self.read_only = read_only
        # The domain name of the access point. It is required for each mount item and verified by the backend. It is the DomainName from the NAS ListAccessPoints response and does not include a protocol, port, or path.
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

