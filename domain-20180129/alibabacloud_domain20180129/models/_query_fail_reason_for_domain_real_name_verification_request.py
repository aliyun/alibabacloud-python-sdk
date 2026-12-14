# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryFailReasonForDomainRealNameVerificationRequest(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        lang: str = None,
        real_name_verification_action: str = None,
        user_client_ip: str = None,
    ):
        # The domain name.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The review type. Valid values:
        # - **ACTIVATE**: New registration.
        # - **CHGHOLDER**: Ownership transfer.
        # - **TRANSFER**: Transfer-in.
        # 
        # This parameter is required.
        self.real_name_verification_action = real_name_verification_action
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

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.real_name_verification_action is not None:
            result['RealNameVerificationAction'] = self.real_name_verification_action

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RealNameVerificationAction') is not None:
            self.real_name_verification_action = m.get('RealNameVerificationAction')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

