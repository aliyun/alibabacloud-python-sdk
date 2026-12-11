# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TogglePrimaryObjectFavoriteShrinkRequest(DaraModel):
    def __init__(
        self,
        action: str = None,
        app_token: str = None,
        object_ids_shrink: str = None,
        object_type: str = None,
        operating_object_name: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
    ):
        # The operation type. Valid values:
        # - **1**: Add to whitelist.
        # - **2**: Remove from whitelist.
        # 
        # This parameter is required.
        self.action = action
        # The platform application token issued by the console. If you specify this parameter, the operation is performed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The list of business IDs of the primary objects.
        # 
        # This parameter is required.
        self.object_ids_shrink = object_ids_shrink
        # The object type, such as customer. This parameter has a value when type is set to mention.
        # 
        # This parameter is required.
        self.object_type = object_type
        # The name of the digital employee (the name of the operating object, optional).
        # 
        # This parameter is required.
        self.operating_object_name = operating_object_name
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credential (winnexo_uid, source_uid, or user attribute code). You must specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credential (winnexo_uid, source_uid, or user attribute code). You must specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The effective tenant ID.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['action'] = self.action

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.object_ids_shrink is not None:
            result['objectIds'] = self.object_ids_shrink

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.operating_object_name is not None:
            result['operatingObjectName'] = self.operating_object_name

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('objectIds') is not None:
            self.object_ids_shrink = m.get('objectIds')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('operatingObjectName') is not None:
            self.operating_object_name = m.get('operatingObjectName')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

