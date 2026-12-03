# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryRCSAssetDetailRequest(DaraModel):
    def __init__(
        self,
        asset_code: str = None,
        sign_name: str = None,
    ):
        # The asset code. This parameter is required and can be up to 64 characters in length. This code is returned when you create an asset by calling the CreateRCSAsset operation.
        # 
        # This parameter is required.
        self.asset_code = asset_code
        # The signature name. This parameter is required and can be up to 128 characters in length.
        # 
        # This parameter is required.
        self.sign_name = sign_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_code is not None:
            result['AssetCode'] = self.asset_code

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetCode') is not None:
            self.asset_code = m.get('AssetCode')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        return self

