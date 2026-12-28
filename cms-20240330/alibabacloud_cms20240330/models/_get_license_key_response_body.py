# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetLicenseKeyResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetLicenseKeyResponseBodyData = None,
        request_id: str = None,
    ):
        # The access credential details.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetLicenseKeyResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetLicenseKeyResponseBodyData(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        is_default: bool = None,
        key_name: str = None,
        license_key: str = None,
        updated_at: str = None,
    ):
        # The creation time.
        self.created_at = created_at
        # The description of the purpose of the access credential. If not specified, null is returned.
        self.description = description
        # Indicates whether the access credential is the default credential.
        self.is_default = is_default
        # The name of the access credential. The name is case-sensitive and must be 1 to 32 characters in length.
        self.key_name = key_name
        # The plaintext value of the access credential. Keep it secure and avoid writing it to logs.
        self.license_key = license_key
        # The last modified time.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.is_default is not None:
            result['isDefault'] = self.is_default

        if self.key_name is not None:
            result['keyName'] = self.key_name

        if self.license_key is not None:
            result['licenseKey'] = self.license_key

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('isDefault') is not None:
            self.is_default = m.get('isDefault')

        if m.get('keyName') is not None:
            self.key_name = m.get('keyName')

        if m.get('licenseKey') is not None:
            self.license_key = m.get('licenseKey')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

