# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class CreateEvaluatorRequest(DaraModel):
    def __init__(
        self,
        annotations: List[str] = None,
        config: Dict[str, Any] = None,
        description: str = None,
        display_name: str = None,
        metric_name: str = None,
        name: str = None,
        properties: Dict[str, Any] = None,
        skills: List[main_models.CreateEvaluatorRequestSkills] = None,
        status: str = None,
        type: str = None,
        version: str = None,
        version_description: str = None,
        client_token: str = None,
    ):
        # The list of annotation tags.
        self.annotations = annotations
        # The evaluator configuration. For LLM or AGENT evaluators, the configuration typically includes prompt, variables, and outputSchema. For CODE evaluators, it typically includes codeType, faasConfig, variables, and parameters.
        self.config = config
        # The description of the evaluator. The description can be up to 256 characters in length.
        self.description = description
        # The display name. The name can be up to 128 characters in length.
        self.display_name = display_name
        # The name of the evaluation metric.
        # 
        # This parameter is required.
        self.metric_name = metric_name
        # The name of the evaluator. The name cannot start with a system-reserved prefix and can be up to 128 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The evaluator properties.
        self.properties = properties
        # The list of business skills for the initial version of a standard agent evaluator.
        self.skills = skills
        # The initial version status. Set this parameter to DRAFT to save the evaluator as a draft. If you omit this parameter, the initial version is directly published.
        self.status = status
        # The type of the evaluator. `LLM` indicates an inner join model evaluation tool for large language models, `AGENT` indicates a StarOps digital employee evaluator, and `CODE` indicates a code evaluator.
        # 
        # This parameter is required.
        self.type = type
        # The initial version number.
        # 
        # This parameter is required.
        self.version = version
        # The version description.
        self.version_description = version_description
        # The idempotency token. CloudSpec declares this query parameter, but the backend does not currently perform idempotency checks.
        self.client_token = client_token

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
        if self.annotations is not None:
            result['annotations'] = self.annotations

        if self.config is not None:
            result['config'] = self.config

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.metric_name is not None:
            result['metricName'] = self.metric_name

        if self.name is not None:
            result['name'] = self.name

        if self.properties is not None:
            result['properties'] = self.properties

        result['skills'] = []
        if self.skills is not None:
            for k1 in self.skills:
                result['skills'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        if self.version is not None:
            result['version'] = self.version

        if self.version_description is not None:
            result['versionDescription'] = self.version_description

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')

        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('metricName') is not None:
            self.metric_name = m.get('metricName')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('properties') is not None:
            self.properties = m.get('properties')

        self.skills = []
        if m.get('skills') is not None:
            for k1 in m.get('skills'):
                temp_model = main_models.CreateEvaluatorRequestSkills()
                self.skills.append(temp_model.from_map(k1))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('versionDescription') is not None:
            self.version_description = m.get('versionDescription')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateEvaluatorRequestSkills(DaraModel):
    def __init__(
        self,
        description: str = None,
        display_name: str = None,
        enable: bool = None,
        files: List[main_models.CreateEvaluatorRequestSkillsFiles] = None,
        skill_name: str = None,
    ):
        # The description of the skill purpose.
        self.description = description
        # The display name of the skill.
        self.display_name = display_name
        # Specifies whether to enable the skill. Default value: true.
        self.enable = enable
        # The complete list of files for the skill. The list must include SKILL.md in the root directory.
        self.files = files
        # The name of the skill. The name must be unique in the list of skills submitted in this request.
        self.skill_name = skill_name

    def validate(self):
        if self.files:
            for v1 in self.files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.enable is not None:
            result['enable'] = self.enable

        result['files'] = []
        if self.files is not None:
            for k1 in self.files:
                result['files'].append(k1.to_map() if k1 else None)

        if self.skill_name is not None:
            result['skillName'] = self.skill_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        self.files = []
        if m.get('files') is not None:
            for k1 in m.get('files'):
                temp_model = main_models.CreateEvaluatorRequestSkillsFiles()
                self.files.append(temp_model.from_map(k1))

        if m.get('skillName') is not None:
            self.skill_name = m.get('skillName')

        return self

class CreateEvaluatorRequestSkillsFiles(DaraModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
    ):
        # The text content of the file.
        self.content = content
        # The path of the file relative to the root directory of the skill.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

