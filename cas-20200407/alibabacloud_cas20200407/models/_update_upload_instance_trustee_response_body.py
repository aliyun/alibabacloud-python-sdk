# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateUploadInstanceTrusteeResponseBody(DaraModel):
    def __init__(
        self,
        id: int = None,
        instance_id: str = None,
        name: str = None,
        request_id: str = None,
        status: str = None,
        trustee_flag: int = None,
    ):
        # The ID of the certificate.
        self.id = id
        # The instance ID of the external subordinate CA to be enabled.
        self.instance_id = instance_id
        # The custom certificate name. The name can be up to 128 characters in length and can contain all types of characters, including letters, digits, and underscores.
        # > Certificate names must be unique for the same user.
        self.name = name
        # The ID of the request.
        self.request_id = request_id
        # The operation performed on the CA certificate. The value is fixed as **REVOKE**, which indicates that the CA certificate is revoked and the status of the CA certificate is changed to **REVOKE**.
        # 
        # > This operation is supported only when the current status of the CA certificate is **ISSUE**. You can call the [DescribeCACertificate](https://help.aliyun.com/document_detail/465954.html) operation to query the current status of the CA certificate.
        self.status = status
        # Specifies whether hosting is enabled. Valid values:
        # - 1: Yes.
        # - 0: No.
        self.trustee_flag = trustee_flag

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.name is not None:
            result['Name'] = self.name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.trustee_flag is not None:
            result['TrusteeFlag'] = self.trustee_flag

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TrusteeFlag') is not None:
            self.trustee_flag = m.get('TrusteeFlag')

        return self

