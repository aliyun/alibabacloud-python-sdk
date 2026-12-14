# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryContactInfoRequest(DaraModel):
    def __init__(
        self,
        contact_type: str = None,
        domain_name: str = None,
        lang: str = None,
        user_client_ip: str = None,
    ):
        # The type of the contact. Valid values:
        # - **registrant**: The domain name registrant.
        # - **tech**: The technical contact.
        # - **admin**: The administrative contact.
        # - **billing**: The billing contact.
        # 
        # This parameter is required.
        self.contact_type = contact_type
        # The domain name.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The language of the error message returned by the API. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The IP address of the user.
        self.user_client_ip = user_client_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.contact_type is not None:
            result['ContactType'] = self.contact_type

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContactType') is not None:
            self.contact_type = m.get('ContactType')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

