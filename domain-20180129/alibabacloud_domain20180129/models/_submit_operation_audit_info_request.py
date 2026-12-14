# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitOperationAuditInfoRequest(DaraModel):
    def __init__(
        self,
        audit_info: str = None,
        audit_type: int = None,
        domain_name: str = None,
        id: int = None,
        lang: str = None,
    ):
        # The information to be audited. The displayed information varies based on the business type.
        self.audit_info = audit_info
        # The business type. Valid values:
        # 
        # **1**: Offline domain name transfer. This transfers a domain name from the current Alibaba Cloud account to another Alibaba Cloud account.
        # 
        # This parameter is required.
        self.audit_type = audit_type
        # The domain name. You can specify one or more domain names. Separate multiple domain names with commas (,).
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The audit ID.
        self.id = id
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_info is not None:
            result['AuditInfo'] = self.audit_info

        if self.audit_type is not None:
            result['AuditType'] = self.audit_type

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.id is not None:
            result['Id'] = self.id

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditInfo') is not None:
            self.audit_info = m.get('AuditInfo')

        if m.get('AuditType') is not None:
            self.audit_type = m.get('AuditType')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

