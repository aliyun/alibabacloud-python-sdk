# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CheckMaxYearOfServerLockResponseBody(DaraModel):
    def __init__(
        self,
        max_year: int = None,
        request_id: str = None,
    ):
        # The maximum number of years for which the domain name can be purchased.
        self.max_year = max_year
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_year is not None:
            result['MaxYear'] = self.max_year

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxYear') is not None:
            self.max_year = m.get('MaxYear')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

