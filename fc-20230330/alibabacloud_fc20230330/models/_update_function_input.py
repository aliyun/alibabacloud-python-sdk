# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class UpdateFunctionInput(DaraModel):
    def __init__(
        self,
        code: main_models.InputCodeLocation = None,
        cpu: float = None,
        custom_container_config: main_models.CustomContainerConfig = None,
        custom_dns: main_models.CustomDNS = None,
        custom_runtime_config: main_models.CustomRuntimeConfig = None,
        description: str = None,
        disable_inject_credentials: str = None,
        disable_ondemand: bool = None,
        disk_size: int = None,
        enable_long_living: bool = None,
        environment_variables: Dict[str, str] = None,
        gpu_config: main_models.GPUConfig = None,
        handler: str = None,
        idle_timeout: int = None,
        instance_concurrency: int = None,
        instance_isolation_mode: str = None,
        instance_lifecycle_config: main_models.InstanceLifecycleConfig = None,
        internet_access: bool = None,
        juice_fs_config: main_models.JuiceFsConfig = None,
        layers: List[str] = None,
        log_config: main_models.LogConfig = None,
        memory_size: int = None,
        micro_sandbox_config: main_models.MicroSandboxConfig = None,
        nas_config: main_models.NASConfig = None,
        oss_mount_config: main_models.OSSMountConfig = None,
        polar_fs_config: main_models.PolarFsConfig = None,
        role: str = None,
        runtime: str = None,
        security_guard_config: main_models.SecurityGuardConfig = None,
        session_affinity: str = None,
        session_affinity_config: str = None,
        timeout: int = None,
        tracing_config: main_models.TracingConfig = None,
        vpc_config: main_models.VPCConfig = None,
    ):
        # The function code ZIP package. Specify either code or customContainerConfig.
        self.code = code
        # The CPU specification of the function, in vCPUs. The value must be a multiple of 0.05 vCPU.
        self.cpu = cpu
        # The configuration of the custom container runtime. After the configuration is successful, the function can use a custom container image for execution. Specify either code or customContainerConfig.
        self.custom_container_config = custom_container_config
        # The custom DNS configuration.
        self.custom_dns = custom_dns
        # The custom runtime configuration.
        self.custom_runtime_config = custom_runtime_config
        # The description of the function.
        self.description = description
        # Specifies whether to disable STS token injection. Valid values:
        # - None: Injects tokens into both environment variables and requests.
        # - Env: Does not inject tokens into environment variables.
        # - Request: Does not inject tokens into requests, including context and headers.
        # - All: Does not inject tokens into either environment variables or requests.
        self.disable_inject_credentials = disable_inject_credentials
        # Specifies whether to disable the creation of on-demand instances. After this feature is enabled, on-demand instances are not created, and only provisioned instances can be used.
        self.disable_ondemand = disable_ondemand
        # The disk size of the function, in MB. Valid values: 512 and 10240.
        self.disk_size = disk_size
        # Specifies whether to allow provisioned instances of GPU functions to remain long-lived. When this feature is enabled, STS tokens are not injected into the created function instances.
        self.enable_long_living = enable_long_living
        # The environment variables of the function. You can access the configured environment variables in the runtime environment.
        self.environment_variables = environment_variables
        # The GPU configuration of the function.
        self.gpu_config = gpu_config
        # The entry point for function execution. The specific format depends on the runtime.
        self.handler = handler
        # The delayed release time of the instance.
        self.idle_timeout = idle_timeout
        # The maximum concurrency of the instance.
        self.instance_concurrency = instance_concurrency
        # The isolation mode of the instance.
        self.instance_isolation_mode = instance_isolation_mode
        # The instance lifecycle hook configuration.
        self.instance_lifecycle_config = instance_lifecycle_config
        # Specifies whether to allow access to the Internet.
        self.internet_access = internet_access
        # The JuiceFS mount configuration.
        self.juice_fs_config = juice_fs_config
        # The list of layers. Multiple layers are merged in descending order of array indices. The content of a layer with a smaller index overwrites the files with the same name in layers with larger indices.
        self.layers = layers
        # The log configuration. Logs generated by the function are written to the configured Logstore.
        self.log_config = log_config
        # The memory size of the function, in MB. The value must be a multiple of 64 MB. The memory size varies based on the function instance type.
        self.memory_size = memory_size
        # The MicroSandbox configuration.
        self.micro_sandbox_config = micro_sandbox_config
        # The NAS configuration. After this parameter is configured, the function can access the specified NAS resources.
        self.nas_config = nas_config
        # The OSS mount configuration.
        self.oss_mount_config = oss_mount_config
        # The PolarFS configuration. After this parameter is configured, the function can access the specified PolarFS resources.
        self.polar_fs_config = polar_fs_config
        # The RAM role that grants the required permissions to Function Compute. Use scenarios include: 1. Sending logs generated by the function to your Logstore. 2. Generating temporary access tokens for the function to access other cloud resources during execution.
        self.role = role
        # The runtime environment of the function.
        self.runtime = runtime
        self.security_guard_config = security_guard_config
        # The session affinity policy for Function Compute invocation requests. To implement request affinity for the MCP SSE protocol, set this parameter to MCP_SSE. To use cookie affinity, set this parameter to GENERATED_COOKIE. To use header affinity, set this parameter to HEADER_FIELD. If this parameter is not set or is set to NONE, no affinity is applied, and requests are routed based on the default scheduling policy of Function Compute.
        self.session_affinity = session_affinity
        # The affinity configuration required when a session affinity type is set. For MCP_SSE affinity, specify the MCPSSESessionAffinityConfig configuration. For cookie affinity, specify the CookieSessionAffinityConfig configuration. For header field affinity, specify the HeaderFieldSessionAffinityConfig configuration.
        self.session_affinity_config = session_affinity_config
        # The timeout period for function execution, in seconds. Minimum value: 1. Default value: 3. If the function execution exceeds this period, the execution is terminated.
        self.timeout = timeout
        # The tracing configuration. After Function Compute is integrated with Tracing Analysis, you can record the time consumed by requests in Function Compute, view the cold start time of functions, and record the time consumed within functions.
        self.tracing_config = tracing_config
        # The VPC configuration. After this parameter is configured, the function can access the specified VPC resources.
        self.vpc_config = vpc_config

    def validate(self):
        if self.code:
            self.code.validate()
        if self.custom_container_config:
            self.custom_container_config.validate()
        if self.custom_dns:
            self.custom_dns.validate()
        if self.custom_runtime_config:
            self.custom_runtime_config.validate()
        if self.gpu_config:
            self.gpu_config.validate()
        if self.instance_lifecycle_config:
            self.instance_lifecycle_config.validate()
        if self.juice_fs_config:
            self.juice_fs_config.validate()
        if self.log_config:
            self.log_config.validate()
        if self.micro_sandbox_config:
            self.micro_sandbox_config.validate()
        if self.nas_config:
            self.nas_config.validate()
        if self.oss_mount_config:
            self.oss_mount_config.validate()
        if self.polar_fs_config:
            self.polar_fs_config.validate()
        if self.security_guard_config:
            self.security_guard_config.validate()
        if self.tracing_config:
            self.tracing_config.validate()
        if self.vpc_config:
            self.vpc_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code.to_map()

        if self.cpu is not None:
            result['cpu'] = self.cpu

        if self.custom_container_config is not None:
            result['customContainerConfig'] = self.custom_container_config.to_map()

        if self.custom_dns is not None:
            result['customDNS'] = self.custom_dns.to_map()

        if self.custom_runtime_config is not None:
            result['customRuntimeConfig'] = self.custom_runtime_config.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.disable_inject_credentials is not None:
            result['disableInjectCredentials'] = self.disable_inject_credentials

        if self.disable_ondemand is not None:
            result['disableOndemand'] = self.disable_ondemand

        if self.disk_size is not None:
            result['diskSize'] = self.disk_size

        if self.enable_long_living is not None:
            result['enableLongLiving'] = self.enable_long_living

        if self.environment_variables is not None:
            result['environmentVariables'] = self.environment_variables

        if self.gpu_config is not None:
            result['gpuConfig'] = self.gpu_config.to_map()

        if self.handler is not None:
            result['handler'] = self.handler

        if self.idle_timeout is not None:
            result['idleTimeout'] = self.idle_timeout

        if self.instance_concurrency is not None:
            result['instanceConcurrency'] = self.instance_concurrency

        if self.instance_isolation_mode is not None:
            result['instanceIsolationMode'] = self.instance_isolation_mode

        if self.instance_lifecycle_config is not None:
            result['instanceLifecycleConfig'] = self.instance_lifecycle_config.to_map()

        if self.internet_access is not None:
            result['internetAccess'] = self.internet_access

        if self.juice_fs_config is not None:
            result['juiceFsConfig'] = self.juice_fs_config.to_map()

        if self.layers is not None:
            result['layers'] = self.layers

        if self.log_config is not None:
            result['logConfig'] = self.log_config.to_map()

        if self.memory_size is not None:
            result['memorySize'] = self.memory_size

        if self.micro_sandbox_config is not None:
            result['microSandboxConfig'] = self.micro_sandbox_config.to_map()

        if self.nas_config is not None:
            result['nasConfig'] = self.nas_config.to_map()

        if self.oss_mount_config is not None:
            result['ossMountConfig'] = self.oss_mount_config.to_map()

        if self.polar_fs_config is not None:
            result['polarFsConfig'] = self.polar_fs_config.to_map()

        if self.role is not None:
            result['role'] = self.role

        if self.runtime is not None:
            result['runtime'] = self.runtime

        if self.security_guard_config is not None:
            result['securityGuardConfig'] = self.security_guard_config.to_map()

        if self.session_affinity is not None:
            result['sessionAffinity'] = self.session_affinity

        if self.session_affinity_config is not None:
            result['sessionAffinityConfig'] = self.session_affinity_config

        if self.timeout is not None:
            result['timeout'] = self.timeout

        if self.tracing_config is not None:
            result['tracingConfig'] = self.tracing_config.to_map()

        if self.vpc_config is not None:
            result['vpcConfig'] = self.vpc_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            temp_model = main_models.InputCodeLocation()
            self.code = temp_model.from_map(m.get('code'))

        if m.get('cpu') is not None:
            self.cpu = m.get('cpu')

        if m.get('customContainerConfig') is not None:
            temp_model = main_models.CustomContainerConfig()
            self.custom_container_config = temp_model.from_map(m.get('customContainerConfig'))

        if m.get('customDNS') is not None:
            temp_model = main_models.CustomDNS()
            self.custom_dns = temp_model.from_map(m.get('customDNS'))

        if m.get('customRuntimeConfig') is not None:
            temp_model = main_models.CustomRuntimeConfig()
            self.custom_runtime_config = temp_model.from_map(m.get('customRuntimeConfig'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('disableInjectCredentials') is not None:
            self.disable_inject_credentials = m.get('disableInjectCredentials')

        if m.get('disableOndemand') is not None:
            self.disable_ondemand = m.get('disableOndemand')

        if m.get('diskSize') is not None:
            self.disk_size = m.get('diskSize')

        if m.get('enableLongLiving') is not None:
            self.enable_long_living = m.get('enableLongLiving')

        if m.get('environmentVariables') is not None:
            self.environment_variables = m.get('environmentVariables')

        if m.get('gpuConfig') is not None:
            temp_model = main_models.GPUConfig()
            self.gpu_config = temp_model.from_map(m.get('gpuConfig'))

        if m.get('handler') is not None:
            self.handler = m.get('handler')

        if m.get('idleTimeout') is not None:
            self.idle_timeout = m.get('idleTimeout')

        if m.get('instanceConcurrency') is not None:
            self.instance_concurrency = m.get('instanceConcurrency')

        if m.get('instanceIsolationMode') is not None:
            self.instance_isolation_mode = m.get('instanceIsolationMode')

        if m.get('instanceLifecycleConfig') is not None:
            temp_model = main_models.InstanceLifecycleConfig()
            self.instance_lifecycle_config = temp_model.from_map(m.get('instanceLifecycleConfig'))

        if m.get('internetAccess') is not None:
            self.internet_access = m.get('internetAccess')

        if m.get('juiceFsConfig') is not None:
            temp_model = main_models.JuiceFsConfig()
            self.juice_fs_config = temp_model.from_map(m.get('juiceFsConfig'))

        if m.get('layers') is not None:
            self.layers = m.get('layers')

        if m.get('logConfig') is not None:
            temp_model = main_models.LogConfig()
            self.log_config = temp_model.from_map(m.get('logConfig'))

        if m.get('memorySize') is not None:
            self.memory_size = m.get('memorySize')

        if m.get('microSandboxConfig') is not None:
            temp_model = main_models.MicroSandboxConfig()
            self.micro_sandbox_config = temp_model.from_map(m.get('microSandboxConfig'))

        if m.get('nasConfig') is not None:
            temp_model = main_models.NASConfig()
            self.nas_config = temp_model.from_map(m.get('nasConfig'))

        if m.get('ossMountConfig') is not None:
            temp_model = main_models.OSSMountConfig()
            self.oss_mount_config = temp_model.from_map(m.get('ossMountConfig'))

        if m.get('polarFsConfig') is not None:
            temp_model = main_models.PolarFsConfig()
            self.polar_fs_config = temp_model.from_map(m.get('polarFsConfig'))

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('runtime') is not None:
            self.runtime = m.get('runtime')

        if m.get('securityGuardConfig') is not None:
            temp_model = main_models.SecurityGuardConfig()
            self.security_guard_config = temp_model.from_map(m.get('securityGuardConfig'))

        if m.get('sessionAffinity') is not None:
            self.session_affinity = m.get('sessionAffinity')

        if m.get('sessionAffinityConfig') is not None:
            self.session_affinity_config = m.get('sessionAffinityConfig')

        if m.get('timeout') is not None:
            self.timeout = m.get('timeout')

        if m.get('tracingConfig') is not None:
            temp_model = main_models.TracingConfig()
            self.tracing_config = temp_model.from_map(m.get('tracingConfig'))

        if m.get('vpcConfig') is not None:
            temp_model = main_models.VPCConfig()
            self.vpc_config = temp_model.from_map(m.get('vpcConfig'))

        return self

