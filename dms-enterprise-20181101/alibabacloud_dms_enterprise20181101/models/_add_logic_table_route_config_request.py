# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddLogicTableRouteConfigRequest(DaraModel):
    def __init__(
        self,
        route_expr: str = None,
        route_key: str = None,
        table_id: int = None,
        tid: int = None,
    ):
        # The expression of the routing algorithm. You can refer to the DMS documentation to configure the routing algorithm expression. For more information, see [Routing algorithm configuration](https://help.aliyun.com/document_detail/107594.html).
        # 
        # This parameter is required.
        self.route_expr = route_expr
        # The unique key of the routing algorithm.
        # > - You can define a custom route algorithm unique key without any format constraints.
        # > - The unique keys of routing algorithm configurations under the same logical table must be unique.
        # 
        # This parameter is required.
        self.route_key = route_key
        # The ID of the table in the logical database. You can call the [ListLogicTables](https://help.aliyun.com/document_detail/141875.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.table_id = table_id
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) operation to obtain the value of this parameter.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.route_expr is not None:
            result['RouteExpr'] = self.route_expr

        if self.route_key is not None:
            result['RouteKey'] = self.route_key

        if self.table_id is not None:
            result['TableId'] = self.table_id

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RouteExpr') is not None:
            self.route_expr = m.get('RouteExpr')

        if m.get('RouteKey') is not None:
            self.route_key = m.get('RouteKey')

        if m.get('TableId') is not None:
            self.table_id = m.get('TableId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

