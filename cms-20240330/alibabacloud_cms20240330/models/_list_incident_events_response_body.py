# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListIncidentEventsResponseBody(DaraModel):
    def __init__(
        self,
        event_list: List[main_models.IncidentEventForView] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total: int = None,
    ):
        # The list of events associated with the incident.
        self.event_list = event_list
        # The maximum number of records returned for the current request.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The total number of records.
        self.total = total

    def validate(self):
        if self.event_list:
            for v1 in self.event_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['eventList'] = []
        if self.event_list is not None:
            for k1 in self.event_list:
                result['eventList'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.event_list = []
        if m.get('eventList') is not None:
            for k1 in m.get('eventList'):
                temp_model = main_models.IncidentEventForView()
                self.event_list.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

