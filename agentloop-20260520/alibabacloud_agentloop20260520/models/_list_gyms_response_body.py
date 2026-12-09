# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class ListGymsResponseBody(DaraModel):
    def __init__(
        self,
        gyms: List[main_models.Gym] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The basic information about the training gyms on the current page. Deep-level fields such as params and result in config, assets, and actions are omitted.
        self.gyms = gyms
        # The maximum number of items per page used in the current query.
        self.max_results = max_results
        # The pagination token for the next page. A valid value is returned only when more matching results exist.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of training gyms that meet all filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.gyms:
            for v1 in self.gyms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['gyms'] = []
        if self.gyms is not None:
            for k1 in self.gyms:
                result['gyms'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.gyms = []
        if m.get('gyms') is not None:
            for k1 in m.get('gyms'):
                temp_model = main_models.Gym()
                self.gyms.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

