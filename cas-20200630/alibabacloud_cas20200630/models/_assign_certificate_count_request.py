# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AssignCertificateCountRequest(DaraModel):
    def __init__(
        self,
        ca_identifier: str = None,
        cert_total_count: int = None,
        id: int = None,
    ):
        # The identifier of the CA certificate. Only end-entity (SUB_ROOT) CA instances are accepted. You can call the ListPcaCaCertificate operation to obtain a list of valid CAs that contain IssuerIdentifier. Required: You must specify at least one of Id and CaIdentifier. If neither is specified, the API returns MissingParameter.Id/CaIdentifier (400).
        self.ca_identifier = ca_identifier
        # The total number of certificate records. If this parameter is not specified, the API returns MissingParameter.CertTotalCount (400).
        self.cert_total_count = cert_total_count
        # The ID of the data source to which the certificate belongs. Required: You must specify at least one of Id and CaIdentifier. If neither is specified, the API returns MissingParameter.Id/CaIdentifier (400).
        self.id = id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ca_identifier is not None:
            result['CaIdentifier'] = self.ca_identifier

        if self.cert_total_count is not None:
            result['CertTotalCount'] = self.cert_total_count

        if self.id is not None:
            result['Id'] = self.id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CaIdentifier') is not None:
            self.ca_identifier = m.get('CaIdentifier')

        if m.get('CertTotalCount') is not None:
            self.cert_total_count = m.get('CertTotalCount')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        return self

