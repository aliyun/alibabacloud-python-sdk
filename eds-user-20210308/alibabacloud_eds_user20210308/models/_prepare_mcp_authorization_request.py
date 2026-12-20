# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_eds_user20210308 import models as main_models
from darabonba.model import DaraModel

class PrepareMcpAuthorizationRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        end_user_id: str = None,
        expiration: int = None,
        resource: main_models.PrepareMcpAuthorizationRequestResource = None,
    ):
        # The business channel. Valid values: ENTERPRISE and BUSINESS. Default value: ENTERPRISE.
        self.business_channel = business_channel
        # The ID of the end user. If the user does not exist, automatic creation of a convenience account is performed.
        # 
        # This parameter is required.
        self.end_user_id = end_user_id
        # The validity period of the token, in seconds. Default value: 15552000 (180 days). Valid values: 1 to 15552000.
        self.expiration = expiration
        # The authorized resource. Currently, only a single cloud desktop pool (DESKTOP_GROUP) is supported.
        # 
        # This parameter is required.
        self.resource = resource

    def validate(self):
        if self.resource:
            self.resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.expiration is not None:
            result['Expiration'] = self.expiration

        if self.resource is not None:
            result['Resource'] = self.resource.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('Expiration') is not None:
            self.expiration = m.get('Expiration')

        if m.get('Resource') is not None:
            temp_model = main_models.PrepareMcpAuthorizationRequestResource()
            self.resource = temp_model.from_map(m.get('Resource'))

        return self

class PrepareMcpAuthorizationRequestResource(DaraModel):
    def __init__(
        self,
        resource_id: str = None,
        resource_type: str = None,
    ):
        # The resource ID, which is the cloud desktop pool ID.
        # 
        # This parameter is required.
        self.resource_id = resource_id
        # The resource type. Currently, only DESKTOP_GROUP is supported.
        # 
        # This parameter is required.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        return self

