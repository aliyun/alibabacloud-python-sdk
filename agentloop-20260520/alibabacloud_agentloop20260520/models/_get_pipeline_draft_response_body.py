# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class GetPipelineDraftResponseBody(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        draft_id: str = None,
        draft_type: str = None,
        payload: Any = None,
        pipeline_name: str = None,
        request_id: str = None,
        summary: Any = None,
        update_time: str = None,
    ):
        # The creation time of the draft in UTC RFC 3339 format.
        self.create_time = create_time
        # The unique identifier of the draft. For published snapshots, use published:<pipelineName>.
        self.draft_id = draft_id
        # The draft type. DRAFT indicates an unpublished draft, and PUBLISHED indicates a published snapshot.
        self.draft_type = draft_type
        # The full JSON content of the draft, which is used to restore the editing state.
        self.payload = payload
        # The name of the associated pipeline. An empty string is returned for newly created drafts.
        self.pipeline_name = pipeline_name
        # The request ID used to trace the call.
        self.request_id = request_id
        # The lightweight JSON summary used to display the draft, which includes information such as the source, number of fields, and time.
        self.summary = summary
        # The time when the draft was last saved in UTC RFC 3339 format.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.draft_id is not None:
            result['draftId'] = self.draft_id

        if self.draft_type is not None:
            result['draftType'] = self.draft_type

        if self.payload is not None:
            result['payload'] = self.payload

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.summary is not None:
            result['summary'] = self.summary

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('draftId') is not None:
            self.draft_id = m.get('draftId')

        if m.get('draftType') is not None:
            self.draft_type = m.get('draftType')

        if m.get('payload') is not None:
            self.payload = m.get('payload')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('summary') is not None:
            self.summary = m.get('summary')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

