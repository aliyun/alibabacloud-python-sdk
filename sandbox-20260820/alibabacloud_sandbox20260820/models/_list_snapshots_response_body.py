# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sandbox20260820 import models as main_models
from darabonba.model import DaraModel

class ListSnapshotsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        snapshots: List[main_models.E2BSnapshot] = None,
        total_count: int = None,
    ):
        # The response code. The value is 200 if the request is successful.
        self.code = code
        # The maximum number of entries returned for the current page.
        self.max_results = max_results
        # The response message. The value is success if the request is successful.
        self.message = message
        # The cursor for the next page. An empty value indicates that there is no next page.
        self.next_token = next_token
        # The unique identifier of the request.
        self.request_id = request_id
        # The list of snapshots on the current page.
        self.snapshots = snapshots
        # The total number of matched entries under the current filter conditions. This field may be omitted when filtering by name.
        self.total_count = total_count

    def validate(self):
        if self.snapshots:
            for v1 in self.snapshots:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.snapshots is not None:
            result['snapshots'] = []
            for k1 in self.snapshots:
                result['snapshots'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('snapshots') is not None:
            self.snapshots = []
            for k1 in m.get('snapshots'):
                temp_model = main_models.E2BSnapshot()
                self.snapshots.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

