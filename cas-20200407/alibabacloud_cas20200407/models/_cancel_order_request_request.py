# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelOrderRequestRequest(DaraModel):
    def __init__(
        self,
        order_id: int = None,
    ):
        # The order ID.
        # > You can obtain this ID by calling [ListUserCertificateOrder](https://help.aliyun.com/document_detail/455804.html).
        # 
        # OrderId is the certificate application order ID, not CertificateId. Only orders in the CHECKING state can be withdrawn. To obtain a withdrawable order, you must first create a certificate application by calling CreateCertificateForPackageRequest, which requires a purchased certificate resource plan.
        # 
        # This parameter is required.
        self.order_id = order_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order_id is not None:
            result['OrderId'] = self.order_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        return self

