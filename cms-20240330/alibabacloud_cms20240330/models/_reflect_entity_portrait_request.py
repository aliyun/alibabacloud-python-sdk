# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class ReflectEntityPortraitRequest(DaraModel):
    def __init__(
        self,
        dimension: str = None,
        max_tokens: int = None,
        question: str = None,
        response_schema: Dict[str, Any] = None,
    ):
        # Specifies the cognitive dimension for inference. Only one dimension can be specified. Valid values: user_input, infrastructure, compute, workload, delivery, dependency, security, resilience, and observability.
        self.dimension = dimension
        # The maximum number of tokens for the answer. Default value: 3000.
        self.max_tokens = max_tokens
        # The question for inference.
        # 
        # This parameter is required.
        self.question = question
        # The JSON Schema that the answer is required to conform to.
        self.response_schema = response_schema

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.max_tokens is not None:
            result['maxTokens'] = self.max_tokens

        if self.question is not None:
            result['question'] = self.question

        if self.response_schema is not None:
            result['responseSchema'] = self.response_schema

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('maxTokens') is not None:
            self.max_tokens = m.get('maxTokens')

        if m.get('question') is not None:
            self.question = m.get('question')

        if m.get('responseSchema') is not None:
            self.response_schema = m.get('responseSchema')

        return self

