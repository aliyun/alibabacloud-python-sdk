# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDataImportSQLRequest(DaraModel):
    def __init__(
        self,
        order_id: int = None,
        sql_id: int = None,
        tid: int = None,
    ):
        # The ID of the ticket. You can call the [ListOrders](https://help.aliyun.com/document_detail/144643.html) operation to query the value of this parameter.
        # 
        # This parameter is required.
        self.order_id = order_id
        # The SQL ID. You can call the [ListDataImportSQLPreCheckDetail](https://help.aliyun.com/document_detail/2249345.html) operation to query the value of this parameter.
        # 
        # This parameter is required.
        self.sql_id = sql_id
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) or [ListUserTenants](https://help.aliyun.com/document_detail/198074.html) operation to query the value of this parameter.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order_id is not None:
            result['OrderId'] = self.order_id

        if self.sql_id is not None:
            result['SqlId'] = self.sql_id

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        if m.get('SqlId') is not None:
            self.sql_id = m.get('SqlId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

