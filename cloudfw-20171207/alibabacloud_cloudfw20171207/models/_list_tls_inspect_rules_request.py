# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTlsInspectRulesRequest(DaraModel):
    def __init__(
        self,
        association_status: str = None,
        current_page: int = None,
        inspect_mode: str = None,
        page_size: int = None,
        source: str = None,
        tls_inspect_rule_description: str = None,
        tls_inspect_rule_id: str = None,
        tls_inspect_rule_name: str = None,
        tls_inspect_rule_status: str = None,
        tls_inspect_scope_id: str = None,
    ):
        # The association status of the firewall for the TLS inspection policy. Valid values:
        # - **associated**: Associated.
        # - **unassociated**: Unassociated.
        self.association_status = association_status
        # The page number for the paging query. Default value: 1.
        self.current_page = current_page
        # The TLS inspection mode. Valid values:
        # - **offload**: TLS offload decryption inspection (default).
        # - **certOnly**: Certificate inspection only. Service traffic is not decrypted.
        self.inspect_mode = inspect_mode
        # The settings for the number of entries to return per page in a paging query.
        # 
        # Default value: 20, which indicates 20 entries per page. Maximum value: 50.
        self.page_size = page_size
        # The source address for TLS inspection.
        self.source = source
        # The description of the TLS inspection policy. The description can be up to 256 characters in length.
        self.tls_inspect_rule_description = tls_inspect_rule_description
        # The ID of the TLS inspection policy.
        self.tls_inspect_rule_id = tls_inspect_rule_id
        # Policy Name of the TLS inspection policy. Policy Name can be up to 256 characters in length.
        self.tls_inspect_rule_name = tls_inspect_rule_name
        # The status of the TLS inspection policy. Valid values:
        # - **enabled**: Enabled.
        # - **disabled**: Disabled.
        self.tls_inspect_rule_status = tls_inspect_rule_status
        # The ID of the TLS inspection scope.
        self.tls_inspect_scope_id = tls_inspect_scope_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.association_status is not None:
            result['AssociationStatus'] = self.association_status

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.inspect_mode is not None:
            result['InspectMode'] = self.inspect_mode

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.source is not None:
            result['Source'] = self.source

        if self.tls_inspect_rule_description is not None:
            result['TlsInspectRuleDescription'] = self.tls_inspect_rule_description

        if self.tls_inspect_rule_id is not None:
            result['TlsInspectRuleId'] = self.tls_inspect_rule_id

        if self.tls_inspect_rule_name is not None:
            result['TlsInspectRuleName'] = self.tls_inspect_rule_name

        if self.tls_inspect_rule_status is not None:
            result['TlsInspectRuleStatus'] = self.tls_inspect_rule_status

        if self.tls_inspect_scope_id is not None:
            result['TlsInspectScopeId'] = self.tls_inspect_scope_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssociationStatus') is not None:
            self.association_status = m.get('AssociationStatus')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('InspectMode') is not None:
            self.inspect_mode = m.get('InspectMode')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('TlsInspectRuleDescription') is not None:
            self.tls_inspect_rule_description = m.get('TlsInspectRuleDescription')

        if m.get('TlsInspectRuleId') is not None:
            self.tls_inspect_rule_id = m.get('TlsInspectRuleId')

        if m.get('TlsInspectRuleName') is not None:
            self.tls_inspect_rule_name = m.get('TlsInspectRuleName')

        if m.get('TlsInspectRuleStatus') is not None:
            self.tls_inspect_rule_status = m.get('TlsInspectRuleStatus')

        if m.get('TlsInspectScopeId') is not None:
            self.tls_inspect_scope_id = m.get('TlsInspectScopeId')

        return self

