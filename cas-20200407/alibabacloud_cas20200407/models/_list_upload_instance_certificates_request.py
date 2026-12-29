# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListUploadInstanceCertificatesRequest(DaraModel):
    def __init__(
        self,
        certificate_status: str = None,
        instance_id: str = None,
        max_results: int = None,
        next_token: str = None,
        resource_group_id: str = None,
    ):
        # The status of the certificate. Valid values:
        # - **issued**: Issued.
        # - **revoked**: Revoked.
        # - **willExpire**: Expiring soon.
        # - **expired**: Expired.
        self.certificate_status = certificate_status
        # The identifier of the upload instance after uploaded certificate hosting is enabled.
        self.instance_id = instance_id
        # The maximum number of entries to return for the current request.
        self.max_results = max_results
        # The token used to start the next query. If NextToken is empty, no more results are available.
        self.next_token = next_token
        # The ID of the resource group. You can obtain the ID by calling the [ListResources](https://help.aliyun.com/document_detail/2716559.html) operation.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate_status is not None:
            result['CertificateStatus'] = self.certificate_status

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateStatus') is not None:
            self.certificate_status = m.get('CertificateStatus')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

