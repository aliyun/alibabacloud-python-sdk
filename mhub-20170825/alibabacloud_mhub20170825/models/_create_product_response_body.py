# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateProductResponseBody(DaraModel):
    def __init__(
        self,
        product_id: int = None,
        request_id: str = None,
    ):
        # The ID of the project, which uniquely identifies the project.
        self.product_id = product_id
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

