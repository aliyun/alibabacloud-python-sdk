# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CheckMaxYearOfServerLockRequest(DaraModel):
    def __init__(
        self,
        check_action: str = None,
        domain_name: str = None,
        lang: str = None,
        user_client_ip: str = None,
    ):
        # The service type to purchase. Valid values:
        # 
        # - activate: New registration
        # - renew: Renewal
        # 
        # This parameter is required.
        self.check_action = check_action
        # The domain name to be checked.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The language of the error message returned by the API operation. Valid values:
        # 
        # - zh: Chinese
        # - en: English
        # 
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
        if self.check_action is not None:
            result['CheckAction'] = self.check_action

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckAction') is not None:
            self.check_action = m.get('CheckAction')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

