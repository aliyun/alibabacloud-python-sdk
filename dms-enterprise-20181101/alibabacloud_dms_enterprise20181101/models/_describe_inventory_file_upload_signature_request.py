# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeInventoryFileUploadSignatureRequest(DaraModel):
    def __init__(
        self,
        job_token: str = None,
    ):
        # The idempotency token for the upload directory. You can pass an inventory task draft ID or a client-generated UUID. If not specified, the server generates a random directory.
        self.job_token = job_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_token is not None:
            result['JobToken'] = self.job_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobToken') is not None:
            self.job_token = m.get('JobToken')

        return self

