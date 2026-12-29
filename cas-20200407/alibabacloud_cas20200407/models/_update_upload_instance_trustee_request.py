# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateUploadInstanceTrusteeRequest(DaraModel):
    def __init__(
        self,
        certificate_id: int = None,
        instance_id: str = None,
        name: str = None,
        trustee_flag: int = None,
    ):
        # The ID of the certificate. You must specify either CertificateId or OrderId. They cannot both be empty.
        self.certificate_id = certificate_id
        # The ID of the instance. You can obtain the instance ID by purchasing a subscription instance in the Alibaba Cloud Management Console. The format is cas_dv-cn-XXX.
        self.instance_id = instance_id
        # The custom certificate name. The name can be up to 128 characters in length and can contain all types of characters, including letters, digits, and underscores.
        # > Certificate names must be unique within the same account.
        self.name = name
        # Specifies whether hosting is enabled. Valid values:
        # 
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
        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.name is not None:
            result['Name'] = self.name

        if self.trustee_flag is not None:
            result['TrusteeFlag'] = self.trustee_flag

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('TrusteeFlag') is not None:
            self.trustee_flag = m.get('TrusteeFlag')

        return self

