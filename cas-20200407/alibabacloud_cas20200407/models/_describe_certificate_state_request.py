# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeCertificateStateRequest(DaraModel):
    def __init__(
        self,
        order_id: int = None,
    ):
        # The ID of the certificate application order to query.
        # 
        # > You can obtain this ID by calling the [ListUserCertificateOrder](https://help.aliyun.com/document_detail/455804.html) operation.
        # 
        # You must first purchase a certificate resource plan in the console, create a certificate application by using CreateCertificateForPackageRequest, and then use ListUserCertificateOrder (OrderType=CPACK or BUY) to obtain the OrderId. Make sure to distinguish between OrderId and CertificateId.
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

