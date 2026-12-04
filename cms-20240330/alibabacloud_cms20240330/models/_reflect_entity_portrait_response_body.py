# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ReflectEntityPortraitResponseBody(DaraModel):
    def __init__(
        self,
        answer: str = None,
        citations: main_models.ReflectEntityPortraitResponseBodyCitations = None,
        structured_output: Dict[str, Any] = None,
        ungrounded_warning: bool = None,
        workspace: str = None,
    ):
        # The inference answer.
        self.answer = answer
        # The evidence cited in the answer.
        self.citations = citations
        # The structured answer parsed according to the JSON Schema. This value is null if no structured answer is available.
        self.structured_output = structured_output
        # Indicates whether the answer lacks supporting evidence.
        self.ungrounded_warning = ungrounded_warning
        # The workspace.
        self.workspace = workspace

    def validate(self):
        if self.citations:
            self.citations.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.answer is not None:
            result['answer'] = self.answer

        if self.citations is not None:
            result['citations'] = self.citations.to_map()

        if self.structured_output is not None:
            result['structuredOutput'] = self.structured_output

        if self.ungrounded_warning is not None:
            result['ungroundedWarning'] = self.ungrounded_warning

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('answer') is not None:
            self.answer = m.get('answer')

        if m.get('citations') is not None:
            temp_model = main_models.ReflectEntityPortraitResponseBodyCitations()
            self.citations = temp_model.from_map(m.get('citations'))

        if m.get('structuredOutput') is not None:
            self.structured_output = m.get('structuredOutput')

        if m.get('ungroundedWarning') is not None:
            self.ungrounded_warning = m.get('ungroundedWarning')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class ReflectEntityPortraitResponseBodyCitations(DaraModel):
    def __init__(
        self,
        directive_names: List[str] = None,
        memory_ids: List[str] = None,
        mental_model_ids: List[str] = None,
    ):
        # The names of the cited directives.
        self.directive_names = directive_names
        # The IDs of the cited facts.
        self.memory_ids = memory_ids
        # The IDs of the cited mental models.
        self.mental_model_ids = mental_model_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directive_names is not None:
            result['directiveNames'] = self.directive_names

        if self.memory_ids is not None:
            result['memoryIds'] = self.memory_ids

        if self.mental_model_ids is not None:
            result['mentalModelIds'] = self.mental_model_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('directiveNames') is not None:
            self.directive_names = m.get('directiveNames')

        if m.get('memoryIds') is not None:
            self.memory_ids = m.get('memoryIds')

        if m.get('mentalModelIds') is not None:
            self.mental_model_ids = m.get('mentalModelIds')

        return self

