# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PutCnameResponseBody(DaraModel):
    def __init__(
        self,
        cert_identifier: str = None,
    ):
        # The unique identifier of the associated certificate in Alibaba Cloud Certificate Management Service. This parameter is returned only when the managed certificate is associated through `certIdentifier` in the current request. In other modes, an empty JSON object `{}` is returned.
        self.cert_identifier = cert_identifier

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_identifier is not None:
            result['certIdentifier'] = self.cert_identifier

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('certIdentifier') is not None:
            self.cert_identifier = m.get('certIdentifier')

        return self

