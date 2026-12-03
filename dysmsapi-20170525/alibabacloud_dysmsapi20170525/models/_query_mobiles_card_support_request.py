# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class QueryMobilesCardSupportRequest(DaraModel):
    def __init__(
        self,
        encrypt_type: str = None,
        mobiles: List[Dict[str, Any]] = None,
        template_code: str = None,
    ):
        # The encryption method for phone numbers. Valid values:
        # - SHA1: SHA1 encryption.
        # - NORMAL: No encryption. Phone numbers are transmitted in plaintext.
        self.encrypt_type = encrypt_type
        # The list of phone numbers.
        # 
        # This parameter is required.
        self.mobiles = mobiles
        # The code of the card SMS template. You can view the code on the China Mainland Message > [Template Management](https://dysms.console.aliyun.com/domestic/text/template) page in the console.
        # 
        # >The template must be a card SMS template that has been added and approved.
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
        if self.encrypt_type is not None:
            result['EncryptType'] = self.encrypt_type

        if self.mobiles is not None:
            result['Mobiles'] = self.mobiles

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EncryptType') is not None:
            self.encrypt_type = m.get('EncryptType')

        if m.get('Mobiles') is not None:
            self.mobiles = m.get('Mobiles')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        return self

