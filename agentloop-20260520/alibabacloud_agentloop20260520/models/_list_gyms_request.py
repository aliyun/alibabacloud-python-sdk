# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListGymsRequest(DaraModel):
    def __init__(
        self,
        desired_state: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        status: str = None,
        type: str = None,
    ):
        # The desired O&M state used for filtering. Valid values: active, draining, and disabled.
        self.desired_state = desired_state
        # The keyword used to match the displayName or gymId. Maximum length: 64 characters.
        self.keyword = keyword
        # The maximum number of training gyms to return per page. Valid values: 1 to 100. Default value: 50.
        self.max_results = max_results
        # The pagination token returned from the previous request. Omit this parameter for the first request.
        self.next_token = next_token
        # The running status used for filtering. The value is case-insensitive. Valid values: pending, online, degraded, and offline.
        self.status = status
        # The type of the training gym used for filtering. Currently, only local_gym is supported.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.desired_state is not None:
            result['desiredState'] = self.desired_state

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('desiredState') is not None:
            self.desired_state = m.get('desiredState')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

