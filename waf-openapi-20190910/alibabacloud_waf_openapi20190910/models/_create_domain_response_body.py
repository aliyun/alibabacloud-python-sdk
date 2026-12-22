# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDomainResponseBody(DaraModel):
    def __init__(
        self,
        cname: str = None,
        request_id: str = None,
    ):
        # The CNAME address assigned by WAF to the domain name.
        # 
        # > This parameter is returned only when the domain name is added to WAF in CNAME mode, which means the **AccessType** request parameter is set to **waf-cloud-dns**.
        self.cname = cname
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cname is not None:
            result['Cname'] = self.cname

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cname') is not None:
            self.cname = m.get('Cname')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

