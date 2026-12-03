# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryRCSMobileCapableRequest(DaraModel):
    def __init__(
        self,
        phone_numbers: str = None,
        sign_name: str = None,
        template_code: str = None,
    ):
        # The list of mobile phone numbers to query. Only 11-digit mobile phone numbers without country codes are supported. Separate multiple mobile phone numbers with commas (,). You can specify up to 100 mobile phone numbers.
        # 
        # This parameter is required.
        self.phone_numbers = phone_numbers
        # The name of the text message signature.
        # 
        # This parameter is required.
        self.sign_name = sign_name
        # The template code.
        # 
        # This parameter is required.
        self.template_code = template_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.phone_numbers is not None:
            result['PhoneNumbers'] = self.phone_numbers

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PhoneNumbers') is not None:
            self.phone_numbers = m.get('PhoneNumbers')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        return self

