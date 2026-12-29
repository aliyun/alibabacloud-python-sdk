# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RevokeCertificateRequest(DaraModel):
    def __init__(
        self,
        certificate_id: int = None,
        dry_run: bool = None,
        instance_id: str = None,
    ):
        # The ID of the certificate to be revoked.
        self.certificate_id = certificate_id
        # Specifies whether to perform a dry run on the request. Valid values:
        # - **true**: Performs a dry run without reserving resources. The system checks whether all required parameters are specified, validates the request format, and checks business limits. If the check fails, the corresponding error is returned. If the check passes, the `DryRunOperation` error code is returned.
        # - **false** (default): Sends a regular request. If the check passes, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The instance ID. This parameter only accepts V2.0 subscription certificate instances (certificates purchased from CAs such as DigiCert or GeoTrust, with the InstanceId format cas-cn-*). Uploaded certificates (cas-upload-*) are not supported.
        # 
        # This parameter is required.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate_id is not None:
            result['CertificateId'] = self.certificate_id

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateId') is not None:
            self.certificate_id = m.get('CertificateId')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        return self

