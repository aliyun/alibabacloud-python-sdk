# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateManagedAgentRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateManagedAgentRequestBody = None,
        client_token: str = None,
    ):
        # The request body.
        self.body = body
        # The reserved query parameter. The backend does not provide idempotency guarantees such as deduplication or recovery of the original acceptance result based on this token.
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
            temp_model = main_models.UpdateManagedAgentRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class UpdateManagedAgentRequestBody(DaraModel):
    def __init__(
        self,
        access_mode: str = None,
        access_scope: str = None,
        agentic_fs_mounts: List[main_models.UpdateManagedAgentRequestBodyAgenticFsMounts] = None,
        context_configuration: main_models.UpdateManagedAgentRequestBodyContextConfiguration = None,
        description: str = None,
        environment: main_models.UpdateManagedAgentRequestBodyEnvironment = None,
        harness: main_models.UpdateManagedAgentRequestBodyHarness = None,
        hitl: main_models.UpdateManagedAgentRequestBodyHitl = None,
        instruction: str = None,
        memory: main_models.UpdateManagedAgentRequestBodyMemory = None,
        model: main_models.UpdateManagedAgentRequestBodyModel = None,
        name: str = None,
        network: main_models.UpdateManagedAgentRequestBodyNetwork = None,
        oss_mounts: List[main_models.UpdateManagedAgentRequestBodyOssMounts] = None,
        prompt_variables: List[main_models.UpdateManagedAgentRequestBodyPromptVariables] = None,
        runtime: main_models.UpdateManagedAgentRequestBodyRuntime = None,
        skills: List[main_models.UpdateManagedAgentRequestBodySkills] = None,
        sub_agents: List[main_models.UpdateManagedAgentRequestBodySubAgents] = None,
        template: main_models.UpdateManagedAgentRequestBodyTemplate = None,
        tools: List[main_models.UpdateManagedAgentRequestBodyTools] = None,
    ):
        # The inbound access mode.
        self.access_mode = access_mode
        # The user access scope.
        self.access_scope = access_scope
        # The NAS storage mount configuration. Currently, the AgenticFS type is supported and used to mount file directories in access points to agent runtime instances. The AgenticFS directory mount list. The total number with ossMounts cannot exceed 10. Omitting this field or passing [] during creation indicates no mounts. Omitting it during an update retains the original configuration, and passing [] clears it. Null is not accepted.
        self.agentic_fs_mounts = agentic_fs_mounts
        # The optional JSON object. Null, stringified JSON, or the legacy contextSpaceId field is not accepted. Omitting the entire object or passing {} retains the existing configuration. Omitting enabled or bindings within the object retains their original values respectively. Setting enabled:true can reuse existing non-empty selections, while setting enabled:false only disables the feature and retains the selections. If bindings is a non-empty array, it is entirely replaced. If it is [], it is cleared only when the final state is disabled. To disable and clear, you can pass {enabled:false,bindings:[]}. Explicit null at any level is rejected. Default false or empty arrays must not be automatically filled.
        self.context_configuration = context_configuration
        # The description of the managed Harness agent.
        self.description = description
        # The environment configuration.
        self.environment = environment
        # The runtime framework object. If omitted, the original framework is retained. If provided, the type must be the same as that specified during creation. You can update the account binding for the same type of framework.
        self.harness = harness
        # The optional HITL configuration. Omitting the entire hitl field retains the original configuration. If hitl.askUser.enabled is set to true, questioning is enabled. If it is set to false, questioning is explicitly disabled. Explicitly passing hitl:null clears the configuration. Unpassed values must not be automatically filled with false.
        self.hitl = hitl
        # The agent instructions used to guide the behavior of the agent.
        self.instruction = instruction
        # 可选的记忆范围配置（memory.scope）。省略整个 memory 字段保留原配置；传入 memory.scope 整体替换记忆范围策略与映射；显式传 memory:null 清除该配置。
        self.memory = memory
        # The model configuration.
        self.model = model
        # The name of the managed Harness agent.
        self.name = name
        # The runtime network configuration. If provided, it must include both accessInternet.enabled and accessVpc.enabled. Actual access is subject to workspace network restrictions.
        self.network = network
        # The list of OSS directory mounts. The total number of OSS and AgenticFS mounts cannot exceed 10. When you update this parameter, the entire list is replaced. Pass an empty array to clear the list.
        self.oss_mounts = oss_mounts
        # The prompt variable declarations.
        self.prompt_variables = prompt_variables
        # The runtime configuration. If the entire object is omitted, the original configuration is retained. If provided, specify both compute and sessionPolicy. Omitted fields in hpa use default values.
        self.runtime = runtime
        # The list of skill configurations.
        self.skills = skills
        # The list of sub-agent configurations.
        self.sub_agents = sub_agents
        # The agent template configuration.
        self.template = template
        # The list of tool configurations.
        self.tools = tools

    def validate(self):
        if self.agentic_fs_mounts:
            for v1 in self.agentic_fs_mounts:
                 if v1:
                    v1.validate()
        if self.context_configuration:
            self.context_configuration.validate()
        if self.environment:
            self.environment.validate()
        if self.harness:
            self.harness.validate()
        if self.hitl:
            self.hitl.validate()
        if self.memory:
            self.memory.validate()
        if self.model:
            self.model.validate()
        if self.network:
            self.network.validate()
        if self.oss_mounts:
            for v1 in self.oss_mounts:
                 if v1:
                    v1.validate()
        if self.prompt_variables:
            for v1 in self.prompt_variables:
                 if v1:
                    v1.validate()
        if self.runtime:
            self.runtime.validate()
        if self.skills:
            for v1 in self.skills:
                 if v1:
                    v1.validate()
        if self.sub_agents:
            for v1 in self.sub_agents:
                 if v1:
                    v1.validate()
        if self.template:
            self.template.validate()
        if self.tools:
            for v1 in self.tools:
                 if v1:
                    v1.validate()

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

        if self.context_configuration is not None:
            result['contextConfiguration'] = self.context_configuration.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.environment is not None:
            result['environment'] = self.environment.to_map()

        if self.harness is not None:
            result['harness'] = self.harness.to_map()

        if self.hitl is not None:
            result['hitl'] = self.hitl.to_map()

        if self.instruction is not None:
            result['instruction'] = self.instruction

        if self.memory is not None:
            result['memory'] = self.memory.to_map()

        if self.model is not None:
            result['model'] = self.model.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.network is not None:
            result['network'] = self.network.to_map()

        result['ossMounts'] = []
        if self.oss_mounts is not None:
            for k1 in self.oss_mounts:
                result['ossMounts'].append(k1.to_map() if k1 else None)

        result['promptVariables'] = []
        if self.prompt_variables is not None:
            for k1 in self.prompt_variables:
                result['promptVariables'].append(k1.to_map() if k1 else None)

        if self.runtime is not None:
            result['runtime'] = self.runtime.to_map()

        result['skills'] = []
        if self.skills is not None:
            for k1 in self.skills:
                result['skills'].append(k1.to_map() if k1 else None)

        result['subAgents'] = []
        if self.sub_agents is not None:
            for k1 in self.sub_agents:
                result['subAgents'].append(k1.to_map() if k1 else None)

        if self.template is not None:
            result['template'] = self.template.to_map()

        result['tools'] = []
        if self.tools is not None:
            for k1 in self.tools:
                result['tools'].append(k1.to_map() if k1 else None)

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
                temp_model = main_models.UpdateManagedAgentRequestBodyAgenticFsMounts()
                self.agentic_fs_mounts.append(temp_model.from_map(k1))

        if m.get('contextConfiguration') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyContextConfiguration()
            self.context_configuration = temp_model.from_map(m.get('contextConfiguration'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('environment') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyEnvironment()
            self.environment = temp_model.from_map(m.get('environment'))

        if m.get('harness') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyHarness()
            self.harness = temp_model.from_map(m.get('harness'))

        if m.get('hitl') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyHitl()
            self.hitl = temp_model.from_map(m.get('hitl'))

        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')

        if m.get('memory') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyMemory()
            self.memory = temp_model.from_map(m.get('memory'))

        if m.get('model') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyModel()
            self.model = temp_model.from_map(m.get('model'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('network') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyNetwork()
            self.network = temp_model.from_map(m.get('network'))

        self.oss_mounts = []
        if m.get('ossMounts') is not None:
            for k1 in m.get('ossMounts'):
                temp_model = main_models.UpdateManagedAgentRequestBodyOssMounts()
                self.oss_mounts.append(temp_model.from_map(k1))

        self.prompt_variables = []
        if m.get('promptVariables') is not None:
            for k1 in m.get('promptVariables'):
                temp_model = main_models.UpdateManagedAgentRequestBodyPromptVariables()
                self.prompt_variables.append(temp_model.from_map(k1))

        if m.get('runtime') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyRuntime()
            self.runtime = temp_model.from_map(m.get('runtime'))

        self.skills = []
        if m.get('skills') is not None:
            for k1 in m.get('skills'):
                temp_model = main_models.UpdateManagedAgentRequestBodySkills()
                self.skills.append(temp_model.from_map(k1))

        self.sub_agents = []
        if m.get('subAgents') is not None:
            for k1 in m.get('subAgents'):
                temp_model = main_models.UpdateManagedAgentRequestBodySubAgents()
                self.sub_agents.append(temp_model.from_map(k1))

        if m.get('template') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyTemplate()
            self.template = temp_model.from_map(m.get('template'))

        self.tools = []
        if m.get('tools') is not None:
            for k1 in m.get('tools'):
                temp_model = main_models.UpdateManagedAgentRequestBodyTools()
                self.tools.append(temp_model.from_map(k1))

        return self

class UpdateManagedAgentRequestBodyTools(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
    ):
        # The name of the tool.
        # 
        # This parameter is required.
        self.name = name
        # The type of the tool.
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
        if self.name is not None:
            result['name'] = self.name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class UpdateManagedAgentRequestBodyTemplate(DaraModel):
    def __init__(
        self,
        ai_registry: main_models.UpdateManagedAgentRequestBodyTemplateAiRegistry = None,
    ):
        # The AI Registry template configuration.
        self.ai_registry = ai_registry

    def validate(self):
        if self.ai_registry:
            self.ai_registry.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_registry is not None:
            result['aiRegistry'] = self.ai_registry.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiRegistry') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyTemplateAiRegistry()
            self.ai_registry = temp_model.from_map(m.get('aiRegistry'))

        return self

class UpdateManagedAgentRequestBodyTemplateAiRegistry(DaraModel):
    def __init__(
        self,
        name: str = None,
        version: str = None,
    ):
        # The name of the template in the AI Registry.
        # 
        # This parameter is required.
        self.name = name
        # The version of the template in the AI Registry.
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

class UpdateManagedAgentRequestBodySubAgents(DaraModel):
    def __init__(
        self,
        instruction: str = None,
        name: str = None,
        skills: List[main_models.UpdateManagedAgentRequestBodySubAgentsSkills] = None,
    ):
        # The instruction for the sub-agent.
        # 
        # This parameter is required.
        self.instruction = instruction
        # The name of the sub-agent.
        # 
        # This parameter is required.
        self.name = name
        # The list of skills for the sub-agent.
        self.skills = skills

    def validate(self):
        if self.skills:
            for v1 in self.skills:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instruction is not None:
            result['instruction'] = self.instruction

        if self.name is not None:
            result['name'] = self.name

        result['skills'] = []
        if self.skills is not None:
            for k1 in self.skills:
                result['skills'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')

        if m.get('name') is not None:
            self.name = m.get('name')

        self.skills = []
        if m.get('skills') is not None:
            for k1 in m.get('skills'):
                temp_model = main_models.UpdateManagedAgentRequestBodySubAgentsSkills()
                self.skills.append(temp_model.from_map(k1))

        return self

class UpdateManagedAgentRequestBodySubAgentsSkills(DaraModel):
    def __init__(
        self,
        name: str = None,
        version: str = None,
    ):
        # The name of the skill.
        self.name = name
        # The version of the skill.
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

class UpdateManagedAgentRequestBodySkills(DaraModel):
    def __init__(
        self,
        name: str = None,
        source_type: str = None,
        version: str = None,
        version_selector: main_models.UpdateManagedAgentRequestBodySkillsVersionSelector = None,
    ):
        # The name of the skill.
        # 
        # This parameter is required.
        self.name = name
        # The source type of the skill.
        self.source_type = source_type
        # The skill version field for backward compatibility with legacy requests. For new requests, use sourceType and versionSelector. Do not submit this field in combination with sourceType.
        self.version = version
        # The version selector for the skill reference. Supports LABEL for tags and VERSION for specific versions. If omitted, LABEL/latest is used. Selectors are not provided for STATIC sources.
        self.version_selector = version_selector

    def validate(self):
        if self.version_selector:
            self.version_selector.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.version is not None:
            result['version'] = self.version

        if self.version_selector is not None:
            result['versionSelector'] = self.version_selector.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('versionSelector') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodySkillsVersionSelector()
            self.version_selector = temp_model.from_map(m.get('versionSelector'))

        return self

class UpdateManagedAgentRequestBodySkillsVersionSelector(DaraModel):
    def __init__(
        self,
        type: str = None,
        value: str = None,
    ):
        # The type of the version selector. LABEL indicates selection by tag. VERSION indicates selection by specific version.
        self.type = type
        # The value of the selector. For LABEL, it is the tag name, such as latest. For VERSION, it is the specific version number.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.type is not None:
            result['type'] = self.type

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class UpdateManagedAgentRequestBodyRuntime(DaraModel):
    def __init__(
        self,
        compute: main_models.UpdateManagedAgentRequestBodyRuntimeCompute = None,
        hpa: main_models.UpdateManagedAgentRequestBodyRuntimeHpa = None,
        session_policy: main_models.UpdateManagedAgentRequestBodyRuntimeSessionPolicy = None,
    ):
        # The compute configuration.
        # 
        # This parameter is required.
        self.compute = compute
        # The elastic scaling and session configuration. Omitted fields use default values. To retain the original policy during an update, submit the complete hpa object or omit the entire runtime object.
        self.hpa = hpa
        # The session policy configuration.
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
            temp_model = main_models.UpdateManagedAgentRequestBodyRuntimeCompute()
            self.compute = temp_model.from_map(m.get('compute'))

        if m.get('hpa') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyRuntimeHpa()
            self.hpa = temp_model.from_map(m.get('hpa'))

        if m.get('sessionPolicy') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyRuntimeSessionPolicy()
            self.session_policy = temp_model.from_map(m.get('sessionPolicy'))

        return self

class UpdateManagedAgentRequestBodyRuntimeSessionPolicy(DaraModel):
    def __init__(
        self,
        header_name: str = None,
        type: str = None,
    ):
        # The name of the request header for session identification. Required when type is set to ISOLATED_HEADER_FIELD. It must be a valid HTTP request header name. Do not specify this parameter for other policies.
        self.header_name = header_name
        # The type of the session policy.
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

class UpdateManagedAgentRequestBodyRuntimeHpa(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        max_concurrent_sessions_per_sandbox: int = None,
        max_sandbox_count: int = None,
        min_sandbox_count: int = None,
        session_ttl_seconds: int = None,
    ):
        # Specifies whether to enable elastic scaling. Default value: false.
        self.enabled = enabled
        # The maximum number of concurrent sessions allowed per instance. Valid values: 1 to 20. Default value: 20.
        self.max_concurrent_sessions_per_sandbox = max_concurrent_sessions_per_sandbox
        # The maximum number of instances. Valid values: 0 to 100. Default value: 10. The value cannot be less than minSandboxCount.
        self.max_sandbox_count = max_sandbox_count
        # The minimum number of instances. Valid values: 0 to 100. Default value: 1. The value cannot be greater than maxSandboxCount.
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

class UpdateManagedAgentRequestBodyRuntimeCompute(DaraModel):
    def __init__(
        self,
        compute_class: str = None,
    ):
        # The compute specifications.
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

class UpdateManagedAgentRequestBodyPromptVariables(DaraModel):
    def __init__(
        self,
        default_value: str = None,
        description: str = None,
        name: str = None,
    ):
        # The default value.
        self.default_value = default_value
        # The description of the variable.
        self.description = description
        # The name of the variable.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_value is not None:
            result['defaultValue'] = self.default_value

        if self.description is not None:
            result['description'] = self.description

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('defaultValue') is not None:
            self.default_value = m.get('defaultValue')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class UpdateManagedAgentRequestBodyOssMounts(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        mount_path: str = None,
        path: str = None,
        read_only: bool = None,
    ):
        # The name of the OSS bucket. This parameter is required for each mount item and is validated by the backend.
        self.bucket_name = bucket_name
        # The absolute mount path in the container, such as /data/train. Mount targets cannot be duplicated or form parent-child overwrites, and must avoid platform reserved directories.
        self.mount_path = mount_path
        # The non-empty relative object directory prefix in the bucket. This parameter is required for each mount item.
        self.path = path
        # Specifies whether the mount is read-only. Default value: false.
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

class UpdateManagedAgentRequestBodyNetwork(DaraModel):
    def __init__(
        self,
        access_internet: main_models.UpdateManagedAgentRequestBodyNetworkAccessInternet = None,
        access_vpc: main_models.UpdateManagedAgentRequestBodyNetworkAccessVpc = None,
    ):
        # The public network access configuration.
        self.access_internet = access_internet
        # The VPC access configuration.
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
            temp_model = main_models.UpdateManagedAgentRequestBodyNetworkAccessInternet()
            self.access_internet = temp_model.from_map(m.get('accessInternet'))

        if m.get('accessVpc') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyNetworkAccessVpc()
            self.access_vpc = temp_model.from_map(m.get('accessVpc'))

        return self

class UpdateManagedAgentRequestBodyNetworkAccessVpc(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to allow access to the VPC.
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

class UpdateManagedAgentRequestBodyNetworkAccessInternet(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to allow access to the Internet.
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

class UpdateManagedAgentRequestBodyModel(DaraModel):
    def __init__(
        self,
        model_connection_id: str = None,
        model_name: str = None,
        quota: main_models.UpdateManagedAgentRequestBodyModelQuota = None,
        thinking_level: str = None,
    ):
        # For qwenpaw, use the workspace model connection ID. For qodercli, use the available model identifier returned by ListConnectorModels.
        # 
        # This parameter is required.
        self.model_connection_id = model_connection_id
        # For qwenpaw, use the name of the upstream model created under the model connection. This field is required. For qodercli, this field can be omitted.
        self.model_name = model_name
        # The model token quota configuration. If not passed, no quota is configured.
        self.quota = quota
        # Valid values: off, low, medium, high, xhigh, and max. If not passed or set to null during creation, default is used. When updating and submitting the model configuration, if the thinking level is not passed or is null, it is restored to default. Except for off which is converted to none, the value is passed to the runtime framework as is. The model support status is not verified and no automatic downgrade is performed. If the model does not support the level, adjust the level.
        self.thinking_level = thinking_level

    def validate(self):
        if self.quota:
            self.quota.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_connection_id is not None:
            result['modelConnectionId'] = self.model_connection_id

        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.quota is not None:
            result['quota'] = self.quota.to_map()

        if self.thinking_level is not None:
            result['thinkingLevel'] = self.thinking_level

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelConnectionId') is not None:
            self.model_connection_id = m.get('modelConnectionId')

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('quota') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyModelQuota()
            self.quota = temp_model.from_map(m.get('quota'))

        if m.get('thinkingLevel') is not None:
            self.thinking_level = m.get('thinkingLevel')

        return self

class UpdateManagedAgentRequestBodyModelQuota(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        limit_type: str = None,
        period_type: str = None,
        usage_limit: int = None,
    ):
        # Specifies whether to enable the token quota. If not specified, the default value is true. Passing false indicates disabling the feature and deleting existing quota rules.
        self.enabled = enabled
        # The quota limit type. This field is required and verified by the backend when the quota is enabled. Fixed value: token.
        self.limit_type = limit_type
        # The quota statistical period. This field is required and verified by the backend when the quota is enabled. Valid values: day (daily) and month (monthly).
        self.period_type = period_type
        # The maximum number of tokens allowed to be consumed in a single period. This field is required and verified by the backend when the quota is enabled. The value must be greater than 0.
        self.usage_limit = usage_limit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.limit_type is not None:
            result['limitType'] = self.limit_type

        if self.period_type is not None:
            result['periodType'] = self.period_type

        if self.usage_limit is not None:
            result['usageLimit'] = self.usage_limit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('limitType') is not None:
            self.limit_type = m.get('limitType')

        if m.get('periodType') is not None:
            self.period_type = m.get('periodType')

        if m.get('usageLimit') is not None:
            self.usage_limit = m.get('usageLimit')

        return self

class UpdateManagedAgentRequestBodyMemory(DaraModel):
    def __init__(
        self,
        scope: main_models.UpdateManagedAgentRequestBodyMemoryScope = None,
    ):
        # 托管智能体的记忆范围配置，投影输出到 agent.yaml 的 spec.memory.scope。
        self.scope = scope

    def validate(self):
        if self.scope:
            self.scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.scope is not None:
            result['scope'] = self.scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('scope') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyMemoryScope()
            self.scope = temp_model.from_map(m.get('scope'))

        return self

class UpdateManagedAgentRequestBodyMemoryScope(DaraModel):
    def __init__(
        self,
        mapping: main_models.UpdateManagedAgentRequestBodyMemoryScopeMapping = None,
        mode: str = None,
    ):
        # 仅在 mode 为 custom_mapping 时有效（其他模式包括 custom 禁止传入）。通过单值 JSONPath 从请求体提取 agentId、userId、teamId（sessionId 为预留字段，当前运行时不消费，由系统自动管理）；省略、传 null 或 {} 时按 none 默认模式处理。
        self.mapping = mapping
        # 记忆范围策略模式，支持 none（默认模式）、agent_identity（用户认证）、appflow（IM 集成）、custom（显式传参）、custom_mapping（参数指定）。
        self.mode = mode

    def validate(self):
        if self.mapping:
            self.mapping.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mapping is not None:
            result['mapping'] = self.mapping.to_map()

        if self.mode is not None:
            result['mode'] = self.mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mapping') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyMemoryScopeMapping()
            self.mapping = temp_model.from_map(m.get('mapping'))

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        return self

class UpdateManagedAgentRequestBodyMemoryScopeMapping(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        session_id: str = None,
        team_id: str = None,
        user_id: str = None,
    ):
        # 可选的单值 JSONPath（以 $ 开头，≤ 256 字节），用于从请求体提取记忆隔离的 agentId；未配置或未命中时省略。
        self.agent_id = agent_id
        # 预留字段，当前运行时不消费（sessionId 由系统自动管理）。可选的单值 JSONPath（以 $ 开头，≤ 256 字节）；控制面校验格式并保留存储与返回，不投影到运行时配置。
        self.session_id = session_id
        # 可选的单值 JSONPath（以 $ 开头，≤ 256 字节），用于从请求体提取记忆隔离的 teamId；未配置或未命中时省略。
        self.team_id = team_id
        # 可选的单值 JSONPath（以 $ 开头，≤ 256 字节），用于从请求体提取记忆隔离的 userId；未配置或未命中时省略。
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        if self.team_id is not None:
            result['teamId'] = self.team_id

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('teamId') is not None:
            self.team_id = m.get('teamId')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

class UpdateManagedAgentRequestBodyHitl(DaraModel):
    def __init__(
        self,
        ask_user: main_models.UpdateManagedAgentRequestBodyHitlAskUser = None,
    ):
        # The optional Agent questioning configuration. Empty objects or null are allowed. The default value of enabled is not automatically filled.
        self.ask_user = ask_user

    def validate(self):
        if self.ask_user:
            self.ask_user.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ask_user is not None:
            result['askUser'] = self.ask_user.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('askUser') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyHitlAskUser()
            self.ask_user = temp_model.from_map(m.get('askUser'))

        return self

class UpdateManagedAgentRequestBodyHitlAskUser(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
    ):
        # Specifies whether to allow the agent to confirm details or collect required information through forms when executing tasks. A value of true indicates that the feature is enabled. A value of false indicates that the feature is explicitly disabled. Omitting the field or setting it to null indicates that the value is unspecified and cannot be automatically converted to false.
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

class UpdateManagedAgentRequestBodyHarness(DaraModel):
    def __init__(
        self,
        configuration: main_models.UpdateManagedAgentRequestBodyHarnessConfiguration = None,
        type: str = None,
    ):
        # The runtime framework configuration.
        self.configuration = configuration
        # The runtime framework type. This field is required when harness is provided and must be consistent with that specified during creation.
        self.type = type

    def validate(self):
        if self.configuration:
            self.configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.configuration is not None:
            result['configuration'] = self.configuration.to_map()

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('configuration') is not None:
            temp_model = main_models.UpdateManagedAgentRequestBodyHarnessConfiguration()
            self.configuration = temp_model.from_map(m.get('configuration'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class UpdateManagedAgentRequestBodyHarnessConfiguration(DaraModel):
    def __init__(
        self,
        connector_service_account_key: str = None,
        connector_service_account_name: str = None,
    ):
        # The account key record ID in the qodercli Connector. You can query it through ListConnectors. It is not the original key. This field can be omitted if there is only one record, but must be specified if there are multiple records. Do not specify this field for qwenpaw.
        self.connector_service_account_key = connector_service_account_key
        # The connector account name bound to qodercli. Do not specify this field for qwenpaw.
        self.connector_service_account_name = connector_service_account_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connector_service_account_key is not None:
            result['connectorServiceAccountKey'] = self.connector_service_account_key

        if self.connector_service_account_name is not None:
            result['connectorServiceAccountName'] = self.connector_service_account_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('connectorServiceAccountKey') is not None:
            self.connector_service_account_key = m.get('connectorServiceAccountKey')

        if m.get('connectorServiceAccountName') is not None:
            self.connector_service_account_name = m.get('connectorServiceAccountName')

        return self

class UpdateManagedAgentRequestBodyEnvironment(DaraModel):
    def __init__(
        self,
        credential_references: List[main_models.UpdateManagedAgentRequestBodyEnvironmentCredentialReferences] = None,
        variables: List[main_models.UpdateManagedAgentRequestBodyEnvironmentVariables] = None,
    ):
        # The list of credential references.
        self.credential_references = credential_references
        # The list of environment variables.
        self.variables = variables

    def validate(self):
        if self.credential_references:
            for v1 in self.credential_references:
                 if v1:
                    v1.validate()
        if self.variables:
            for v1 in self.variables:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['credentialReferences'] = []
        if self.credential_references is not None:
            for k1 in self.credential_references:
                result['credentialReferences'].append(k1.to_map() if k1 else None)

        result['variables'] = []
        if self.variables is not None:
            for k1 in self.variables:
                result['variables'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.credential_references = []
        if m.get('credentialReferences') is not None:
            for k1 in m.get('credentialReferences'):
                temp_model = main_models.UpdateManagedAgentRequestBodyEnvironmentCredentialReferences()
                self.credential_references.append(temp_model.from_map(k1))

        self.variables = []
        if m.get('variables') is not None:
            for k1 in m.get('variables'):
                temp_model = main_models.UpdateManagedAgentRequestBodyEnvironmentVariables()
                self.variables.append(temp_model.from_map(k1))

        return self

class UpdateManagedAgentRequestBodyEnvironmentVariables(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: str = None,
    ):
        # The name of the environment variable.
        # 
        # This parameter is required.
        self.name = name
        # The value of the environment variable.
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

class UpdateManagedAgentRequestBodyEnvironmentCredentialReferences(DaraModel):
    def __init__(
        self,
        credential_id: str = None,
    ):
        # The credential ID.
        # 
        # This parameter is required.
        self.credential_id = credential_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credential_id is not None:
            result['credentialId'] = self.credential_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('credentialId') is not None:
            self.credential_id = m.get('credentialId')

        return self

class UpdateManagedAgentRequestBodyContextConfiguration(DaraModel):
    def __init__(
        self,
        bindings: List[main_models.UpdateManagedAgentRequestBodyContextConfigurationBindings] = None,
        enabled: bool = None,
    ):
        # The optional array. Null or null items are not accepted. Each item only allows type and resourceId. The combination of the same type and normalized resource ID cannot be duplicated. Omitting this field during creation indicates no selection. Omitting it during an update retains the original selection, and a non-empty array entirely replaces it. An empty array can only be cleared when the merged enabled value is false. To disable and clear, you can pass enabled:false and bindings:[] simultaneously. Explicitly submitted non-empty selections verify resource ownership and readiness status, including selections saved when disabled.
        self.bindings = bindings
        # The optional Boolean value. Null is not accepted. If this field is omitted during creation, the default value is false. If it is omitted during an update, the current value is retained and cannot be automatically filled with false by the client. When updated to true, saved bindings can be reused. The merged enabled configuration must contain at least one resource. When updated to false, the feature is only disabled and the original resource selections are not cleared.
        self.enabled = enabled

    def validate(self):
        if self.bindings:
            for v1 in self.bindings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['bindings'] = []
        if self.bindings is not None:
            for k1 in self.bindings:
                result['bindings'].append(k1.to_map() if k1 else None)

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.bindings = []
        if m.get('bindings') is not None:
            for k1 in m.get('bindings'):
                temp_model = main_models.UpdateManagedAgentRequestBodyContextConfigurationBindings()
                self.bindings.append(temp_model.from_map(k1))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class UpdateManagedAgentRequestBodyContextConfigurationBindings(DaraModel):
    def __init__(
        self,
        resource_id: str = None,
        type: str = None,
    ):
        # Each binding item is verified as required by the backend. Null, blank, or control characters are not accepted. The backend removes leading and trailing spaces first, and then verifies that the length is 1 to 128 characters. The first character must be a letter or digit, and the remaining characters can contain letters, digits, periods, hyphens, or underscores. Only resources in the current workspace can be referenced.
        self.resource_id = resource_id
        # Each binding item is verified as required by the backend. Only KNOWLEDGE_BASE or DATA_CONNECTOR is accepted. The value is case-sensitive. Null or blank values are not accepted.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class UpdateManagedAgentRequestBodyAgenticFsMounts(DaraModel):
    def __init__(
        self,
        mount_path: str = None,
        path: str = None,
        read_only: bool = None,
        server: str = None,
    ):
        # The absolute mount path in the container, such as /data/train. Mount targets cannot be duplicated or form parent-child overwrites, and must avoid platform reserved directories.
        self.mount_path = mount_path
        # The existing non-empty relative directory under the AccessPoint. Each mount item is verified as required by the backend. Root directories, absolute paths, or parent directory segments are not allowed.
        self.path = path
        # Specifies whether to mount as read-only. If omitted, the default value is false. This is not a RAM role read-only policy.
        self.read_only = read_only
        # The AccessPoint domain name. Each mount item is verified as required by the backend. It does not contain a protocol, port, or path. Use the DomainName from the NAS ListAccessPoints response.
        self.server = server

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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
        if m.get('mountPath') is not None:
            self.mount_path = m.get('mountPath')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('readOnly') is not None:
            self.read_only = m.get('readOnly')

        if m.get('server') is not None:
            self.server = m.get('server')

        return self

