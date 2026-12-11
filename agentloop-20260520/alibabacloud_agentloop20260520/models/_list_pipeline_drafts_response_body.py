# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class ListPipelineDraftsResponseBody(DaraModel):
    def __init__(
        self,
        drafts: List[main_models.ListPipelineDraftsResponseBodyDrafts] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of draft summaries.
        self.drafts = drafts
        # The maximum number of results returned in this request.
        self.max_results = max_results
        # The reserved token for the next page. The current version always returns an empty string.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.drafts:
            for v1 in self.drafts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['drafts'] = []
        if self.drafts is not None:
            for k1 in self.drafts:
                result['drafts'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.drafts = []
        if m.get('drafts') is not None:
            for k1 in m.get('drafts'):
                temp_model = main_models.ListPipelineDraftsResponseBodyDrafts()
                self.drafts.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListPipelineDraftsResponseBodyDrafts(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        draft_id: str = None,
        draft_type: str = None,
        pipeline_name: str = None,
        summary: Any = None,
        update_time: str = None,
    ):
        # The time when the draft was created. The time is in the UTC RFC 3339 format.
        self.create_time = create_time
        # The unique identifier of the draft. For published snapshots, the value is in the published:<pipelineName> format.
        self.draft_id = draft_id
        # The draft type. Valid values: DRAFT and PUBLISHED.
        self.draft_type = draft_type
        # The name of the associated pipeline. An empty string is returned for newly created drafts.
        self.pipeline_name = pipeline_name
        # The lightweight JSON summary used to display the draft, which includes information such as the source, number of fields, and time.
        self.summary = summary
        # The time when the draft was last saved. The time is in the UTC RFC 3339 format.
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

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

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

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('summary') is not None:
            self.summary = m.get('summary')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

