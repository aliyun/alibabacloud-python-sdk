# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeQuestion(DaraModel):
    def __init__(
        self,
        prompt: str = None,
        purpose: str = None,
        question_type: str = None,
        topic: str = None,
    ):
        self.prompt = prompt
        self.purpose = purpose
        self.question_type = question_type
        self.topic = topic

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.purpose is not None:
            result['Purpose'] = self.purpose

        if self.question_type is not None:
            result['QuestionType'] = self.question_type

        if self.topic is not None:
            result['Topic'] = self.topic

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('Purpose') is not None:
            self.purpose = m.get('Purpose')

        if m.get('QuestionType') is not None:
            self.question_type = m.get('QuestionType')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        return self

