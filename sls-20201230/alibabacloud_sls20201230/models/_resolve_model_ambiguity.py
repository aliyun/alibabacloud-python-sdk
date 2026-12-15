# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class ResolveModelAmbiguity(DaraModel):
    def __init__(
        self,
        options: List[Dict[str, Any]] = None,
        question: str = None,
        type: str = None,
    ):
        # The list of candidate options. The structure is **determined by the type field**. Both structures include an id field (such as o1 or o2) for the caller to return the selection. When type is semantic, each item contains exactly four fields: id, label, description, and context. The context field is isomorphic to the top-level context in the response (**note that the candidate option itself is not the context, but a wrapper around it**). When type is data_source, each item contains exactly two fields: id and dataSource. The physical coordinates are embedded in the dataSource field (including region, project, and logstore) and **are not placed directly at the top level of the candidate option**. Each item is an **open object**. The server may add or remove fields as the semantic layer evolves. Read the fields as needed and tolerate unknown fields.
        # 
        # This parameter is required.
        self.options = options
        # The clarification question for the caller. You can display this question directly to users or downstream agents to make a selection from the options.
        # 
        # This parameter is required.
        self.question = question
        # The ambiguity type. Valid values: semantic (the question semantically points to multiple candidate contexts) and data_source (the semantics are unique, but correspond to multiple physical data source coordinates). Note that the data_source value of this field is different from the dataSource field at the top level of the response.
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
        if self.options is not None:
            result['options'] = self.options

        if self.question is not None:
            result['question'] = self.question

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('options') is not None:
            self.options = m.get('options')

        if m.get('question') is not None:
            self.question = m.get('question')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

