# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAuthTokenRequest(DaraModel):
    def __init__(
        self,
        biz_type: int = None,
        cm_api_code: int = None,
        ct_api_code: int = None,
        cu_api_code: int = None,
        origin: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        scene_code: str = None,
        url: str = None,
        version: str = None,
    ):
        # The business type. Valid values:
        # - 0: Local phone number verification.
        # - 1: One-click logon.
        # > Due to business process optimization, the number of calls to the client authentication API operation is reduced. This parameter is **required**.
        self.biz_type = biz_type
        self.cm_api_code = cm_api_code
        self.ct_api_code = ct_api_code
        self.cu_api_code = cu_api_code
        # The origin URL of the request. Specify the origin URL that you entered when creating the authentication scheme in the console. The format is **protocol + // + domain name**.
        # 
        # This parameter is required.
        self.origin = origin
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The scheme code.
        # 
        # > Due to scheme upgrades, this parameter is **required**. Create an authentication scheme in the console and specify the scheme code. For more information, see [Manage authentication schemes](https://help.aliyun.com/document_detail/615129.html).
        self.scene_code = scene_code
        # The URL of the requested page. Specify the page URL that you entered when creating the authentication scheme in the console. The format is **protocol + // + domain name + /**.
        # 
        # > For testing purposes, you can temporarily specify a public IP address. Use a domain name when the service goes live.
        # 
        # This parameter is required.
        self.url = url
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.cm_api_code is not None:
            result['CmApiCode'] = self.cm_api_code

        if self.ct_api_code is not None:
            result['CtApiCode'] = self.ct_api_code

        if self.cu_api_code is not None:
            result['CuApiCode'] = self.cu_api_code

        if self.origin is not None:
            result['Origin'] = self.origin

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.scene_code is not None:
            result['SceneCode'] = self.scene_code

        if self.url is not None:
            result['Url'] = self.url

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('CmApiCode') is not None:
            self.cm_api_code = m.get('CmApiCode')

        if m.get('CtApiCode') is not None:
            self.ct_api_code = m.get('CtApiCode')

        if m.get('CuApiCode') is not None:
            self.cu_api_code = m.get('CuApiCode')

        if m.get('Origin') is not None:
            self.origin = m.get('Origin')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SceneCode') is not None:
            self.scene_code = m.get('SceneCode')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

