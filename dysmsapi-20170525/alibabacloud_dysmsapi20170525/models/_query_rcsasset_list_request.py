# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryRCSAssetListRequest(DaraModel):
    def __init__(
        self,
        asset_code: str = None,
        expire_status: int = None,
        page_no: int = None,
        page_size: int = None,
        sign_name: str = None,
    ):
        # The asset code. This parameter is required and can be up to 64 characters in length. This code is returned when you create an asset by calling the [CreateRCSAsset](~~CreateRCSAsset~~) operation.
        self.asset_code = asset_code
        # The expiration status filter. If this parameter is not specified, all assets are returned. Valid values:
        # 
        # - **0**: not expired.
        # - **1**: expired.
        self.expire_status = expire_status
        # The current page number, starting from 1. The value must be greater than 0.
        # 
        # This parameter is required.
        self.page_no = page_no
        # The number of entries per page. Valid values: 1 to 50.
        # 
        # This parameter is required.
        self.page_size = page_size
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

        if self.expire_status is not None:
            result['ExpireStatus'] = self.expire_status

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetCode') is not None:
            self.asset_code = m.get('AssetCode')

        if m.get('ExpireStatus') is not None:
            self.expire_status = m.get('ExpireStatus')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        return self

