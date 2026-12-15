# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListReceiversRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        page_token: str = None,
        receiver_name: str = None,
    ):
        # The maximum number of records to return in this request.
        self.max_results = max_results
        # The pagination token used to retrieve the next page of data. If the response does not provide a token, pass an empty string ("") or an empty character (\"\").
        self.page_token = page_token
        # The name of the recipient.
        self.receiver_name = receiver_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.page_token is not None:
            result['pageToken'] = self.page_token

        if self.receiver_name is not None:
            result['receiverName'] = self.receiver_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('pageToken') is not None:
            self.page_token = m.get('pageToken')

        if m.get('receiverName') is not None:
            self.receiver_name = m.get('receiverName')

        return self

