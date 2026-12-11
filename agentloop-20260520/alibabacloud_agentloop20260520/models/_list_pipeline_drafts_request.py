# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListPipelineDraftsRequest(DaraModel):
    def __init__(
        self,
        draft_type: str = None,
        max_results: int = None,
        next_token: str = None,
        pipeline_name: str = None,
    ):
        # The draft type. Valid values: DRAFT (unpublished drafts) and PUBLISHED (published snapshots). Default value: DRAFT.
        self.draft_type = draft_type
        # The maximum number of drafts to return in this request. Default value: 20. Maximum value: 50. If you set this parameter to 0, the default value is used. If you set this parameter to a value greater than 50, the maximum value 50 is used.
        self.max_results = max_results
        # The reserved pagination parameter. The current version does not support pagination. Omit this parameter.
        self.next_token = next_token
        # The name of the associated pipeline. If this parameter is not specified or is empty, newly created drafts are queried.
        self.pipeline_name = pipeline_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.draft_type is not None:
            result['draftType'] = self.draft_type

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('draftType') is not None:
            self.draft_type = m.get('draftType')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        return self

