# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SearchDatabaseRequest(DaraModel):
    def __init__(
        self,
        db_type: str = None,
        env_type: str = None,
        page_number: int = None,
        page_size: int = None,
        real_login_user_uid: str = None,
        search_key: str = None,
        search_range: str = None,
        search_target: str = None,
        tid: int = None,
    ):
        # The type of the database. For valid values, see [DbType parameter description](https://help.aliyun.com/document_detail/198106.html).
        self.db_type = db_type
        # The environment type of the database. For more information, see [Instance environments](https://help.aliyun.com/document_detail/163309.html).
        self.env_type = env_type
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The Alibaba Cloud account UID of the user who actually calls the API operation.
        self.real_login_user_uid = real_login_user_uid
        # The keyword used to search for database names.
        self.search_key = search_key
        # The permission scope. Valid values:
        # - **HAS_PERMSSION**: Databases on which you have permissions.
        # - **OWNER**: Databases that you own.
        # - **MY_FOCUS**: Databases that you follow.
        # - **UNKNOWN**: No limit.
        self.search_range = search_range
        # The search target. Valid values:
        # - **DB**: No limit. Physical and logical databases are not distinguished.
        # - **SINGLE_DB**: Physical databases.
        # - **LOGIC_DB**: Logical databases.
        self.search_target = search_target
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) operation to obtain the value of this parameter.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_type is not None:
            result['DbType'] = self.db_type

        if self.env_type is not None:
            result['EnvType'] = self.env_type

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.real_login_user_uid is not None:
            result['RealLoginUserUid'] = self.real_login_user_uid

        if self.search_key is not None:
            result['SearchKey'] = self.search_key

        if self.search_range is not None:
            result['SearchRange'] = self.search_range

        if self.search_target is not None:
            result['SearchTarget'] = self.search_target

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbType') is not None:
            self.db_type = m.get('DbType')

        if m.get('EnvType') is not None:
            self.env_type = m.get('EnvType')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RealLoginUserUid') is not None:
            self.real_login_user_uid = m.get('RealLoginUserUid')

        if m.get('SearchKey') is not None:
            self.search_key = m.get('SearchKey')

        if m.get('SearchRange') is not None:
            self.search_range = m.get('SearchRange')

        if m.get('SearchTarget') is not None:
            self.search_target = m.get('SearchTarget')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

