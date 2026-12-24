# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_realtranslationagent20260622 import models as main_models
from darabonba.model import DaraModel

class SubmitTranslationTaskRequest(DaraModel):
    def __init__(
        self,
        apikey: str = None,
        base_task_id: str = None,
        config: main_models.SubmitTranslationTaskRequestConfig = None,
        custom_terms: List[main_models.SubmitTranslationTaskRequestCustomTerms] = None,
        task_id: str = None,
        use_new_commercial_flow: bool = None,
    ):
        # The API key for the identity of member accounts. You can obtain the API key from the Ruiyibao console.
        self.apikey = apikey
        # The ID of a previously submitted translation task. Specify this parameter when you resubmit a translation task.
        # - Specify either this parameter or TaskId.
        self.base_task_id = base_task_id
        # The translation configuration.
        # 
        # This parameter is required.
        self.config = config
        # The custom terms.
        # >Notice: Custom terms are for reference only. The actual translation results may vary. The final output shall prevail.</notice>
        self.custom_terms = custom_terms
        # The translation task ID.
        # - The task ID obtained from UploadTranslationFile.
        # - Specify either this parameter or BaseTaskId.
        self.task_id = task_id
        self.use_new_commercial_flow = use_new_commercial_flow

    def validate(self):
        if self.config:
            self.config.validate()
        if self.custom_terms:
            for v1 in self.custom_terms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apikey is not None:
            result['APIKey'] = self.apikey

        if self.base_task_id is not None:
            result['BaseTaskId'] = self.base_task_id

        if self.config is not None:
            result['Config'] = self.config.to_map()

        result['CustomTerms'] = []
        if self.custom_terms is not None:
            for k1 in self.custom_terms:
                result['CustomTerms'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.use_new_commercial_flow is not None:
            result['UseNewCommercialFlow'] = self.use_new_commercial_flow

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('APIKey') is not None:
            self.apikey = m.get('APIKey')

        if m.get('BaseTaskId') is not None:
            self.base_task_id = m.get('BaseTaskId')

        if m.get('Config') is not None:
            temp_model = main_models.SubmitTranslationTaskRequestConfig()
            self.config = temp_model.from_map(m.get('Config'))

        self.custom_terms = []
        if m.get('CustomTerms') is not None:
            for k1 in m.get('CustomTerms'):
                temp_model = main_models.SubmitTranslationTaskRequestCustomTerms()
                self.custom_terms.append(temp_model.from_map(k1))

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UseNewCommercialFlow') is not None:
            self.use_new_commercial_flow = m.get('UseNewCommercialFlow')

        return self

class SubmitTranslationTaskRequestCustomTerms(DaraModel):
    def __init__(
        self,
        source_term: str = None,
        target_term: str = None,
    ):
        # The source term.
        self.source_term = source_term
        # The target term.
        self.target_term = target_term

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_term is not None:
            result['SourceTerm'] = self.source_term

        if self.target_term is not None:
            result['TargetTerm'] = self.target_term

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SourceTerm') is not None:
            self.source_term = m.get('SourceTerm')

        if m.get('TargetTerm') is not None:
            self.target_term = m.get('TargetTerm')

        return self

class SubmitTranslationTaskRequestConfig(DaraModel):
    def __init__(
        self,
        agent: str = None,
        agent_id: str = None,
        font: str = None,
        source_language: str = None,
        style: str = None,
        target_language: str = None,
    ):
        self.agent = agent
        # The agent ID of the Agent Console platform.
        self.agent_id = agent_id
        # The font.
        # - For a new task, obtain the font from UploadTranslationFile.
        # - For a resubmitted historical task, obtain the font from GetTranslationTask.
        self.font = font
        # The source language of the file.
        # 
        # This parameter is required.
        self.source_language = source_language
        # The translation style. This parameter takes effect only when the file to be translated is a PPT file.
        self.style = style
        # The target language.
        # 
        # This parameter is required.
        self.target_language = target_language

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent is not None:
            result['Agent'] = self.agent

        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.font is not None:
            result['Font'] = self.font

        if self.source_language is not None:
            result['SourceLanguage'] = self.source_language

        if self.style is not None:
            result['Style'] = self.style

        if self.target_language is not None:
            result['TargetLanguage'] = self.target_language

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Agent') is not None:
            self.agent = m.get('Agent')

        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('Font') is not None:
            self.font = m.get('Font')

        if m.get('SourceLanguage') is not None:
            self.source_language = m.get('SourceLanguage')

        if m.get('Style') is not None:
            self.style = m.get('Style')

        if m.get('TargetLanguage') is not None:
            self.target_language = m.get('TargetLanguage')

        return self

