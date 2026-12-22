# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeCertMatchStatusResponseBody(DaraModel):
    def __init__(
        self,
        match_status: bool = None,
        request_id: str = None,
    ):
        # Indicates whether the certificate and private key match.
        self.match_status = match_status
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.match_status is not None:
            result['MatchStatus'] = self.match_status

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MatchStatus') is not None:
            self.match_status = m.get('MatchStatus')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

