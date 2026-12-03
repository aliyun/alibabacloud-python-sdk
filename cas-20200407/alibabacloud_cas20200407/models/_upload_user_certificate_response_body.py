# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UploadUserCertificateResponseBody(DaraModel):
    def __init__(
        self,
        cert_id: int = None,
        request_id: str = None,
        resource_id: str = None,
        upload_instance_id: int = None,
        upload_instance_instance_id: str = None,
    ):
        # The certificate ID.
        self.cert_id = cert_id
        # The request ID.
        self.request_id = request_id
        # The instance ID of the certificate to be operated on.
        self.resource_id = resource_id
        # The primary key of the upload instance.
        self.upload_instance_id = upload_instance_id
        # The identifier of the upload instance.
        self.upload_instance_instance_id = upload_instance_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_id is not None:
            result['CertId'] = self.cert_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.upload_instance_id is not None:
            result['UploadInstanceId'] = self.upload_instance_id

        if self.upload_instance_instance_id is not None:
            result['UploadInstanceInstanceId'] = self.upload_instance_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertId') is not None:
            self.cert_id = m.get('CertId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('UploadInstanceId') is not None:
            self.upload_instance_id = m.get('UploadInstanceId')

        if m.get('UploadInstanceInstanceId') is not None:
            self.upload_instance_instance_id = m.get('UploadInstanceInstanceId')

        return self

