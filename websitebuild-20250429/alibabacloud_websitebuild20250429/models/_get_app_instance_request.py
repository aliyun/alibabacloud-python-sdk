# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAppInstanceRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        include_instance_login_url: bool = None,
    ):
        # The business ID.
        self.biz_id = biz_id
        # Optional. Default value: false. If you explicitly set this parameter to true, you must specify BizId. Only the owner of the native instance can apply for a passwordless logon entry to the console.
        self.include_instance_login_url = include_instance_login_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.include_instance_login_url is not None:
            result['IncludeInstanceLoginUrl'] = self.include_instance_login_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('IncludeInstanceLoginUrl') is not None:
            self.include_instance_login_url = m.get('IncludeInstanceLoginUrl')

        return self

