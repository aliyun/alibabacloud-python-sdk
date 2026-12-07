# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_user20210308 import models as main_models
from darabonba.model import DaraModel

class BatchSetUserPropertiesRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        properties: List[main_models.BatchSetUserPropertiesRequestProperties] = None,
        users: List[main_models.BatchSetUserPropertiesRequestUsers] = None,
    ):
        # The business channel.
        self.business_channel = business_channel
        # The list of custom user properties to set.
        # 
        # This parameter is required.
        self.properties = properties
        # The list of target users.
        # 
        # This parameter is required.
        self.users = users

    def validate(self):
        if self.properties:
            for v1 in self.properties:
                 if v1:
                    v1.validate()
        if self.users:
            for v1 in self.users:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        result['Properties'] = []
        if self.properties is not None:
            for k1 in self.properties:
                result['Properties'].append(k1.to_map() if k1 else None)

        result['Users'] = []
        if self.users is not None:
            for k1 in self.users:
                result['Users'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        self.properties = []
        if m.get('Properties') is not None:
            for k1 in m.get('Properties'):
                temp_model = main_models.BatchSetUserPropertiesRequestProperties()
                self.properties.append(temp_model.from_map(k1))

        self.users = []
        if m.get('Users') is not None:
            for k1 in m.get('Users'):
                temp_model = main_models.BatchSetUserPropertiesRequestUsers()
                self.users.append(temp_model.from_map(k1))

        return self

class BatchSetUserPropertiesRequestUsers(DaraModel):
    def __init__(
        self,
        user_id: int = None,
        user_name: str = None,
    ):
        # The user ID.
        # 
        # This parameter is required.
        self.user_id = user_id
        # The username.
        # 
        # This parameter is required.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.user_name is not None:
            result['UserName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        return self

class BatchSetUserPropertiesRequestProperties(DaraModel):
    def __init__(
        self,
        property_key: str = None,
        property_value: str = None,
    ):
        # The name of the custom user property.
        # 
        # This parameter is required.
        self.property_key = property_key
        # The value of the custom user property.
        # 
        # This parameter is required.
        self.property_value = property_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.property_key is not None:
            result['PropertyKey'] = self.property_key

        if self.property_value is not None:
            result['PropertyValue'] = self.property_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PropertyKey') is not None:
            self.property_key = m.get('PropertyKey')

        if m.get('PropertyValue') is not None:
            self.property_value = m.get('PropertyValue')

        return self

