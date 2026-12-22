# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_aic20230930 import models as main_models
from darabonba.model import DaraModel

class RunAgentTaskRequest(DaraModel):
    def __init__(
        self,
        biz_region_id: str = None,
        instance_ids: List[str] = None,
        max_steps: int = None,
        run_config: main_models.RunAgentTaskRequestRunConfig = None,
        save_artifacts: bool = None,
        schedule_id: str = None,
        targets: List[main_models.RunAgentTaskRequestTargets] = None,
        task_config_id: str = None,
        timeout_seconds: int = None,
        user_prompt: str = None,
    ):
        # The region ID of the mobile node.
        self.biz_region_id = biz_region_id
        # The list of mobile node IDs. A single request supports up to 100 nodes.
        self.instance_ids = instance_ids
        # The maximum number of execution steps for the task to prevent infinite loops. Valid values: 50 to 1000. Default value: 50.
        self.max_steps = max_steps
        # The runtime configuration that contains the runtime parameters for the current task, such as skills.
        self.run_config = run_config
        # Specifies whether to write the task artifacts to the user\"s OSS.
        self.save_artifacts = save_artifacts
        # The scheduling plan ID. If specified, the execution record is associated with the corresponding scheduled task to facilitate aggregation by scheduling dimension.
        self.schedule_id = schedule_id
        # The target array. Each element is an object that contains InstanceId and SessionId.
        self.targets = targets
        # The task configuration ID. This ID is used to trigger a task with the specified configuration.
        self.task_config_id = task_config_id
        # The task timeout period in seconds. Valid values: 300 to 3600. Default value: 3600.
        self.timeout_seconds = timeout_seconds
        # The user prompt in natural language. The agent performs operations based on this prompt.
        self.user_prompt = user_prompt

    def validate(self):
        if self.run_config:
            self.run_config.validate()
        if self.targets:
            for v1 in self.targets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.max_steps is not None:
            result['MaxSteps'] = self.max_steps

        if self.run_config is not None:
            result['RunConfig'] = self.run_config.to_map()

        if self.save_artifacts is not None:
            result['SaveArtifacts'] = self.save_artifacts

        if self.schedule_id is not None:
            result['ScheduleId'] = self.schedule_id

        result['Targets'] = []
        if self.targets is not None:
            for k1 in self.targets:
                result['Targets'].append(k1.to_map() if k1 else None)

        if self.task_config_id is not None:
            result['TaskConfigId'] = self.task_config_id

        if self.timeout_seconds is not None:
            result['TimeoutSeconds'] = self.timeout_seconds

        if self.user_prompt is not None:
            result['UserPrompt'] = self.user_prompt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('MaxSteps') is not None:
            self.max_steps = m.get('MaxSteps')

        if m.get('RunConfig') is not None:
            temp_model = main_models.RunAgentTaskRequestRunConfig()
            self.run_config = temp_model.from_map(m.get('RunConfig'))

        if m.get('SaveArtifacts') is not None:
            self.save_artifacts = m.get('SaveArtifacts')

        if m.get('ScheduleId') is not None:
            self.schedule_id = m.get('ScheduleId')

        self.targets = []
        if m.get('Targets') is not None:
            for k1 in m.get('Targets'):
                temp_model = main_models.RunAgentTaskRequestTargets()
                self.targets.append(temp_model.from_map(k1))

        if m.get('TaskConfigId') is not None:
            self.task_config_id = m.get('TaskConfigId')

        if m.get('TimeoutSeconds') is not None:
            self.timeout_seconds = m.get('TimeoutSeconds')

        if m.get('UserPrompt') is not None:
            self.user_prompt = m.get('UserPrompt')

        return self

class RunAgentTaskRequestTargets(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        session_id: str = None,
    ):
        # The mobile node ID, such as acp-xxx.
        self.instance_id = instance_id
        # The session ID. Tasks with the same session ID share the context, such as ses-260702-21b****.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        return self

class RunAgentTaskRequestRunConfig(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        artifact: main_models.RunAgentTaskRequestRunConfigArtifact = None,
        input_files: List[main_models.RunAgentTaskRequestRunConfigInputFiles] = None,
        model_id: str = None,
        skills: List[str] = None,
    ):
        # The custom agent ID. This parameter specifies the agent that executes the current task. If you do not specify this parameter, the agent parsed from the session or task configuration is used.
        self.agent_id = agent_id
        # The artifact destination. This parameter is optional. If this parameter is not specified, the existing semantics of SaveArtifacts are used, and artifacts are saved to the default instance directory of the bound workspace bucket. When Type is set to OSSFS_MOUNT, it is a canary release feature and is currently available only to user accounts. If a non-user account specifies this type, the request is synchronously rejected before the task is created, and the UnsupportedOssfsArtifactTarget error code is returned. CLOUD_PHONE_LOCAL is not subject to this restriction. Only version 2612W1 is supported.
        self.artifact = artifact
        # The list of task attachments. The SourceType of all attachments within the same task must be consistent, with a maximum of 5 attachments. By default, 15 file types are allowed: videos (mp4, mov, mkv, avi), images (jpg, jpeg, png), and plain text (txt, md, html, json, csv, xml, yaml, log), and the whitelist can be extended online. The size of a single file is validated by the frontend (videos and images ≤ 100 MB, plain text ≤ 500 MB). Authorization is borne by the address itself, and no AccessToken is required. Only version 2612W1 is supported.
        self.input_files = input_files
        # The model code. This parameter specifies the model used for the current task. If you do not specify this parameter, the model bound to the agent is used.
        self.model_id = model_id
        # The list of skill IDs. You can specify up to 10 skill IDs. Only the first skill ID is passed through when the command is issued. All skill IDs are stored in the task_skill_relation table for reverse lookup.
        self.skills = skills

    def validate(self):
        if self.artifact:
            self.artifact.validate()
        if self.input_files:
            for v1 in self.input_files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.artifact is not None:
            result['Artifact'] = self.artifact.to_map()

        result['InputFiles'] = []
        if self.input_files is not None:
            for k1 in self.input_files:
                result['InputFiles'].append(k1.to_map() if k1 else None)

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.skills is not None:
            result['Skills'] = self.skills

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('Artifact') is not None:
            temp_model = main_models.RunAgentTaskRequestRunConfigArtifact()
            self.artifact = temp_model.from_map(m.get('Artifact'))

        self.input_files = []
        if m.get('InputFiles') is not None:
            for k1 in m.get('InputFiles'):
                temp_model = main_models.RunAgentTaskRequestRunConfigInputFiles()
                self.input_files.append(temp_model.from_map(k1))

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Skills') is not None:
            self.skills = m.get('Skills')

        return self

class RunAgentTaskRequestRunConfigInputFiles(DaraModel):
    def __init__(
        self,
        source_type: str = None,
        uri: str = None,
    ):
        # The attachment source type: OSS, CLOUD_PHONE_LOCAL, or OSSFS_MOUNT. The attachment source does not verify the account whitelist. The path visibility of OSSFS_MOUNT is determined by the client-side runtime.
        self.source_type = source_type
        # The attachment address. When SourceType is set to OSS, this is an HTTPS presigned download URL that supports the GET method. When SourceType is set to CLOUD_PHONE_LOCAL or OSSFS_MOUNT, this is the absolute path on the device.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.uri is not None:
            result['Uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

class RunAgentTaskRequestRunConfigArtifact(DaraModel):
    def __init__(
        self,
        type: str = None,
        uri: str = None,
    ):
        # The artifact destination type: OSS, CLOUD_PHONE_LOCAL, or OSSFS_MOUNT. If this parameter is omitted, only OSS is identified by the Uri prefix, and the device path must be explicitly declared. OSSFS_MOUNT is currently rolled out as a canary release feature based on the account whitelist. If a non-whitelisted account specifies this type, the request is synchronously rejected before the task is created, and the UnsupportedOssfsArtifactTarget error code is returned. CLOUD_PHONE_LOCAL is not subject to the whitelist restriction.
        self.type = type
        # The artifact target directory. When Type is set to OSS, the value is in the oss://bucket/prefix/ format and must be the same as the bound workspace storage. Custom artifact buckets are not supported in the current phase. When Type is set to a local or mounted path, the value is the absolute directory on the device.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.type is not None:
            result['Type'] = self.type

        if self.uri is not None:
            result['Uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

