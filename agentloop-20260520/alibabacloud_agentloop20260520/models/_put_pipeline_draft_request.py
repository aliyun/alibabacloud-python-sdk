# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class PutPipelineDraftRequest(DaraModel):
    def __init__(
        self,
        draft_type: str = None,
        payload: Any = None,
        pipeline_name: str = None,
        summary: Any = None,
    ):
        # The draft type. DRAFT indicates an unpublished draft, and PUBLISHED indicates a published snapshot. If omitted, the default value is DRAFT.
        self.draft_type = draft_type
        # The full JSON content of the draft used to restore the editing state. Maximum size: 2 MiB.
        self.payload = payload
        # The associated pipeline name. This parameter is required for PUBLISHED and must be omitted or left as an empty string for DRAFT.
        self.pipeline_name = pipeline_name
        # The optional JSON summary used to display information such as the source and field count. Maximum size: 16 KiB. If omitted, the server extracts it from the full content.
        self.summary = summary

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.draft_type is not None:
            result['draftType'] = self.draft_type

        if self.payload is not None:
            result['payload'] = self.payload

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.summary is not None:
            result['summary'] = self.summary

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('draftType') is not None:
            self.draft_type = m.get('draftType')

        if m.get('payload') is not None:
            self.payload = m.get('payload')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('summary') is not None:
            self.summary = m.get('summary')

        return self

