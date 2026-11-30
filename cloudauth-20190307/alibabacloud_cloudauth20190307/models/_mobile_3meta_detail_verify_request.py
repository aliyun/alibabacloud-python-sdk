# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class Mobile3MetaDetailVerifyRequest(DaraModel):
    def __init__(
        self,
        identify_num: str = None,
        mobile: str = None,
        param_type: str = None,
        user_name: str = None,
    ):
        # The ID card number.
        # 
        # Note: Only the numbers of the second-generation resident identity card and the residence permit for Hong Kong, Macao, and Taiwan residents are supported.
        # 
        # - If ParamType is set to normal, enter the plaintext ID card number.
        # 
        # - If ParamType is set to md5, enter the ciphertext ID card number.
        self.identify_num = identify_num
        # The mobile phone number.
        # 
        # - If ParamType is set to normal, enter the plaintext mobile phone number.
        # 
        # - If ParamType is set to md5, enter the ciphertext mobile phone number.
        self.mobile = mobile
        # The encryption method. Valid values:
        # 
        # - normal: no encryption for plaintext
        # 
        # - md5: MD5 encryption
        # - sm2: SM2 encryption
        self.param_type = param_type
        # The name.
        # 
        # - If ParamType is set to normal, enter the plaintext name.
        # 
        # - If ParamType is set to md5, enter the ciphertext name.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identify_num is not None:
            result['IdentifyNum'] = self.identify_num

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.param_type is not None:
            result['ParamType'] = self.param_type

        if self.user_name is not None:
            result['UserName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentifyNum') is not None:
            self.identify_num = m.get('IdentifyNum')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('ParamType') is not None:
            self.param_type = m.get('ParamType')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        return self

