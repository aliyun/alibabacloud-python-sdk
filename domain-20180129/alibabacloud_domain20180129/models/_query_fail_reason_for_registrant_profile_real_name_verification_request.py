# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryFailReasonForRegistrantProfileRealNameVerificationRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        registrant_profile_id: int = None,
        user_client_ip: str = None,
    ):
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The ID of the registrant profile that failed the real-name verification. You can call the [QueryRegistrantProfiles](https://help.aliyun.com/document_detail/67701.html) operation to query the registrant profile ID.
        # 
        # This parameter is required.
        self.registrant_profile_id = registrant_profile_id
        # The IP address of the client. You can set this parameter to 127.0.0.1.
        self.user_client_ip = user_client_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.registrant_profile_id is not None:
            result['RegistrantProfileID'] = self.registrant_profile_id

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegistrantProfileID') is not None:
            self.registrant_profile_id = m.get('RegistrantProfileID')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

