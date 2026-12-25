# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListEventMetaCacheAllKeysResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListEventMetaCacheAllKeysDataResult = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The lists of keys grouped by field type.
        self.data = data
        # The actual maximum number of cache keys applied to each type in the current query.
        self.max_results = max_results
        # This operation returns only the first batch of results for each type. The pagination token is empty.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListEventMetaCacheAllKeysDataResult()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

