# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class SaveTaskForUpdatingRegistrantInfoByRegistrantProfileIDRequest(DaraModel):
    def __init__(
        self,
        domain_name: List[str] = None,
        lang: str = None,
        registrant_profile_id: int = None,
        transfer_out_prohibited: bool = None,
        user_client_ip: str = None,
    ):
        # The list of domain names. If multiple domain names are specified, pass them in a **list**. You can call the [QueryDomainList](https://help.aliyun.com/document_detail/69362.htm?spm=a2c4g.11186623.0.0.33f4253cSJy3m8) operation to obtain the domain name list.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The ID of the domain name registrant profile. You can call the [QueryRegistrantProfiles](https://help.aliyun.com/document_detail/67701.htm?spm=a2c4g.11186623.0.0.33f420daTwRQaO) operation to query the profile ID.
        # 
        # This parameter is required.
        self.registrant_profile_id = registrant_profile_id
        # Specifies whether to add a transfer prohibition lock, which restricts the domain name from being transferred out within 60 days after the registrant is modified. Valid values:
        # - **false**: Does not add the lock.
        # - **true**: Adds the lock.
        # 
        # Default value: **false**.
        # 
        # This parameter is required.
        self.transfer_out_prohibited = transfer_out_prohibited
        # The IP address of the user. You can set this parameter to **127.0.0.1**.
        self.user_client_ip = user_client_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.registrant_profile_id is not None:
            result['RegistrantProfileId'] = self.registrant_profile_id

        if self.transfer_out_prohibited is not None:
            result['TransferOutProhibited'] = self.transfer_out_prohibited

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegistrantProfileId') is not None:
            self.registrant_profile_id = m.get('RegistrantProfileId')

        if m.get('TransferOutProhibited') is not None:
            self.transfer_out_prohibited = m.get('TransferOutProhibited')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

