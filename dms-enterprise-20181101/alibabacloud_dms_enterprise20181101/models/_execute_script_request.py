# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExecuteScriptRequest(DaraModel):
    def __init__(
        self,
        db_id: int = None,
        logic: bool = None,
        real_login_user_uid: str = None,
        script: str = None,
        tid: int = None,
    ):
        # The database ID.
        # > This parameter corresponds to the DatabaseId parameter in API operations such as [SearchDatabase](https://help.aliyun.com/document_detail/141876.html), [ListDatabases](https://help.aliyun.com/document_detail/141873.html), and [GetDatabase](https://help.aliyun.com/document_detail/141869.html). You can call these API operations to obtain the database ID.
        # 
        # This parameter is required.
        self.db_id = db_id
        # Specifies whether the database is a logical database.
        # 
        # This parameter is required.
        self.logic = logic
        # The Alibaba Cloud account UID of the user who actually calls the API operation. <props="china">For more information, see [Specify the API caller](https://help.aliyun.com/document_detail/2835451.html).
        self.real_login_user_uid = real_login_user_uid
        # The SQL script to be executed. The script can include DQL, DDL, and DML statements. Whether DDL and DML statements are allowed depends on the security control configuration of the instance.
        # 
        # This parameter is required.
        self.script = script
        # The tenant ID.
        # > You can obtain the tenant ID by moving the pointer over the profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.logic is not None:
            result['Logic'] = self.logic

        if self.real_login_user_uid is not None:
            result['RealLoginUserUid'] = self.real_login_user_uid

        if self.script is not None:
            result['Script'] = self.script

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('Logic') is not None:
            self.logic = m.get('Logic')

        if m.get('RealLoginUserUid') is not None:
            self.real_login_user_uid = m.get('RealLoginUserUid')

        if m.get('Script') is not None:
            self.script = m.get('Script')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

