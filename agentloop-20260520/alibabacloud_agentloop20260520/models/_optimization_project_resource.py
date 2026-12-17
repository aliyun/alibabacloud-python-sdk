# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class OptimizationProjectResource(DaraModel):
    def __init__(
        self,
        attributes: Dict[str, Any] = None,
        id: str = None,
        name: str = None,
        purpose: str = None,
        type: str = None,
    ):
        # The additional information that varies by resource type and purpose. For example, the project property of a Logstore indicates the Simple Log Service project to which it belongs.
        self.attributes = attributes
        # The identifier of the associated resource. For example, use this ID when querying evaluation tasks. Resources referenced only by name may not return an ID.
        self.id = id
        # The name of the associated resource. For example, use this name when querying datasets associated with the project. Resources referenced only by ID may not return a name.
        self.name = name
        # The purpose of the resource in the project. For evaluation tasks, defaultEvaluation indicates default evaluation, and customEvaluation indicates custom evaluation.
        self.purpose = purpose
        # The type of the associated resource. For example, Dataset indicates a dataset, and EvaluationTask indicates an evaluation task.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.purpose is not None:
            result['purpose'] = self.purpose

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('purpose') is not None:
            self.purpose = m.get('purpose')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

