# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListIncidentTimelinesResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        timeline_list: List[main_models.IncidentTimelineForView] = None,
        total: int = None,
    ):
        # The maximum number of records returned for the current request.
        self.max_results = max_results
        # The pagination token used to retrieve the next page of results. To query the next page, pass this value as the nextToken request parameter.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The list of incident timeline events.
        self.timeline_list = timeline_list
        # The total number of records.
        self.total = total

    def validate(self):
        if self.timeline_list:
            for v1 in self.timeline_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['timelineList'] = []
        if self.timeline_list is not None:
            for k1 in self.timeline_list:
                result['timelineList'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.timeline_list = []
        if m.get('timelineList') is not None:
            for k1 in m.get('timelineList'):
                temp_model = main_models.IncidentTimelineForView()
                self.timeline_list.append(temp_model.from_map(k1))

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

