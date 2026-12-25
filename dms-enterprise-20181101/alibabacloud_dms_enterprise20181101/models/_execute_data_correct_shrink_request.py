# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExecuteDataCorrectShrinkRequest(DaraModel):
    def __init__(
        self,
        action_detail_shrink: str = None,
        order_id: int = None,
        real_login_user_uid: str = None,
        tid: str = None,
    ):
        # Parameters for executing the data change:
        # 
        # ```
        # json
        # "actionDetail" : {
        #     "grayType": "FIRST", // Grayscale type. Valid values: "NONE", "FIRST", and "EACH". NONE means no grayscale. FIRST means pause after the first SQL statement runs successfully. EACH means pause after each SQL statement runs successfully.
        #     "startTime" :"2021-07-01 00:00:00", // Start time for scheduled execution. Omit this parameter if you run immediately.
        #     "endTime" : "2021-07-01 01:00:00", // End time for scheduled execution. Omit this parameter if you run immediately.
        #     "transaction" : false,  // Run in transaction mode.
        #     "backupData" : true, // Back up data.
        #     "readOnlyCheckEnable": true // Enable primary/secondary check. Set to true to enable or false to disable.
        #   }
        # ```
        self.action_detail_shrink = action_detail_shrink
        # Ticket ID. Call [ListOrders](https://help.aliyun.com/document_detail/144643.html) to get this value.
        # 
        # This parameter is required.
        self.order_id = order_id
        # Alibaba Cloud account UID of the user who calls the API.
        self.real_login_user_uid = real_login_user_uid
        # Tenant ID. Call [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) to get this value.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_detail_shrink is not None:
            result['ActionDetail'] = self.action_detail_shrink

        if self.order_id is not None:
            result['OrderId'] = self.order_id

        if self.real_login_user_uid is not None:
            result['RealLoginUserUid'] = self.real_login_user_uid

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionDetail') is not None:
            self.action_detail_shrink = m.get('ActionDetail')

        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        if m.get('RealLoginUserUid') is not None:
            self.real_login_user_uid = m.get('RealLoginUserUid')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

