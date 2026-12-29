# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListUploadInstancesRequest(DaraModel):
    def __init__(
        self,
        certificate_status: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        resource_group_id: str = None,
        trustee_flag: int = None,
    ):
        # The status of the certificate. Valid values:
        # - **issued**: Issued.
        # - **revoked**: Revoked.
        # - **willExpire**: Expiring soon.
        # - **expired**: Expired.
        self.certificate_status = certificate_status
        # The keyword for fuzzy match. The keyword matches domain names, instance names, or corresponding resource IDs.
        self.keyword = keyword
        # The maximum number of entries to return per page. Default value: 20.
        self.max_results = max_results
        # The token used to start the next query. An empty value indicates that no more results are available.
        self.next_token = next_token
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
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
        if self.certificate_status is not None:
            result['CertificateStatus'] = self.certificate_status

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.trustee_flag is not None:
            result['TrusteeFlag'] = self.trustee_flag

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateStatus') is not None:
            self.certificate_status = m.get('CertificateStatus')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('TrusteeFlag') is not None:
            self.trustee_flag = m.get('TrusteeFlag')

        return self

