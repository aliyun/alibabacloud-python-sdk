# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMetaTableDetailInfoRequest(DaraModel):
    def __init__(
        self,
        real_login_user_uid: str = None,
        table_guid: str = None,
        tid: int = None,
    ):
        # The user ID of the API caller.
        self.real_login_user_uid = real_login_user_uid
        # The GUID of the table in DMS.
        # 
        # > - For a logical database, call the [ListLogicTables](https://help.aliyun.com/document_detail/141875.html) operation and set the ReturnGuid parameter to true.
        # >
        # > - For a physical database, call the [ListTables](https://help.aliyun.com/document_detail/141878.html) operation and set the ReturnGuid parameter to true.
        # 
        # This parameter is required.
        self.table_guid = table_guid
        # The tenant ID.
        # 
        # > You can find the tenant ID by hovering over your profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.real_login_user_uid is not None:
            result['RealLoginUserUid'] = self.real_login_user_uid

        if self.table_guid is not None:
            result['TableGuid'] = self.table_guid

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RealLoginUserUid') is not None:
            self.real_login_user_uid = m.get('RealLoginUserUid')

        if m.get('TableGuid') is not None:
            self.table_guid = m.get('TableGuid')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

