# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ConfirmTransferInEmailRequest(DaraModel):
    def __init__(
        self,
        domain_name: List[str] = None,
        email: str = None,
        lang: str = None,
        user_client_ip: str = None,
    ):
        # The list of domain names.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The email address.
        # 
        # This parameter is required.
        self.email = email
        # The language of the error message returned by the API. Valid values:
        # - zh: Chinese.
        # - en: English.
        # Default value: en.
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
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.email is not None:
            result['Email'] = self.email

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

