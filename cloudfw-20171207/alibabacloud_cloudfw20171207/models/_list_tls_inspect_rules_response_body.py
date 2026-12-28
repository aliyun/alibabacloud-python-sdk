# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cloudfw20171207 import models as main_models
from darabonba.model import DaraModel

class ListTlsInspectRulesResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        tls_inspect_rules: List[main_models.ListTlsInspectRulesResponseBodyTlsInspectRules] = None,
        total_count: int = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The list of TLS inspection rules.
        self.tls_inspect_rules = tls_inspect_rules
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.tls_inspect_rules:
            for v1 in self.tls_inspect_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['TlsInspectRules'] = []
        if self.tls_inspect_rules is not None:
            for k1 in self.tls_inspect_rules:
                result['TlsInspectRules'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.tls_inspect_rules = []
        if m.get('TlsInspectRules') is not None:
            for k1 in m.get('TlsInspectRules'):
                temp_model = main_models.ListTlsInspectRulesResponseBodyTlsInspectRules()
                self.tls_inspect_rules.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListTlsInspectRulesResponseBodyTlsInspectRules(DaraModel):
    def __init__(
        self,
        ali_uid: int = None,
        association_firewalls: List[main_models.ListTlsInspectRulesResponseBodyTlsInspectRulesAssociationFirewalls] = None,
        ca_cert_id: str = None,
        cert_verify_mode: str = None,
        domain_match_mode: str = None,
        domains: List[str] = None,
        ech_action: str = None,
        exclude_built_in_domains: bool = None,
        handshake_fail_bypass_ttl: int = None,
        handshake_fail_policy: str = None,
        inspect_mode: str = None,
        modify_time: int = None,
        product: str = None,
        sni_verify_mode: str = None,
        source: List[str] = None,
        spread_cnt: int = None,
        tls_inspect_rule_description: str = None,
        tls_inspect_rule_id: str = None,
        tls_inspect_rule_name: str = None,
        tls_inspect_rule_status: str = None,
    ):
        # The AliUid of the Cloud Firewall account.
        self.ali_uid = ali_uid
        # The list of firewall instances associated with the policy.
        self.association_firewalls = association_firewalls
        # The ID of the CA certificate.
        self.ca_cert_id = ca_cert_id
        # The server certificate verification mode of the policy. Valid values: enable (enables verification) and disable (disables verification).
        self.cert_verify_mode = cert_verify_mode
        # The matching mode for the custom domain name list. Valid values: exclusion (excludes the domain names in the list and performs TLS offloading only for the remaining domain names) and inclusion (performs TLS offloading only for the domain names in the list). An empty list does not exclude any custom domain names in exclusion mode, and does not offload any domain names in inclusion mode.
        self.domain_match_mode = domain_match_mode
        # The list of custom domain names configured for the policy. The domain names are included or excluded based on DomainMatchMode. A maximum of 1,000 domain names can be configured. An empty list indicates that no custom domain names are configured.
        self.domains = domains
        # The handling method of the policy for TLS connections that use Encrypted Client Hello (ECH). Valid values:
        # - **block**: Blocks the connection.
        # - **bypass**: Allows the connection and skips TLS inspection.
        # When InspectMode is set to offload, only block is supported.
        self.ech_action = ech_action
        # Specifies whether to add built-in domain names to the TLS offloading exclusion list. Valid values:
        # - **true**: Excludes built-in domain names.
        # - **false**: Does not automatically exclude built-in domain names.
        # This parameter takes effect only when DomainMatchMode is set to exclusion.
        self.exclude_built_in_domains = exclude_built_in_domains
        # The bypass validity period after a TLS handshake failure, in seconds. Valid values: 0 to 3153600000. When HandshakeFailPolicy is set to businessFirst, this value must be greater than 0.
        self.handshake_fail_bypass_ttl = handshake_fail_bypass_ttl
        # The handling method for TLS handshake failures of the policy. Valid values: securityFirst (prioritizes security and disconnects the session) and businessFirst (prioritizes business and skips TLS offloading for subsequent requests within the bypass validity period).
        self.handshake_fail_policy = handshake_fail_policy
        # The TLS inspection mode. Valid values:
        # - **offload**: TLS offload decryption inspection.
        # - **certOnly**: Certificate inspection only. Service traffic is not decrypted.
        self.inspect_mode = inspect_mode
        # The timestamp when the policy was modified.
        self.modify_time = modify_time
        # The firewall product to which the TLS inspection policy belongs. Valid values: cfw (Cloud Firewall) and afw (Agent Firewall).
        self.product = product
        # The verification mode for the consistency between the SNI and the server certificate of the policy. Valid values: disable (disables verification), enable (returns the SAN information in the certificate to the client when inconsistent), and strict (disconnects the session when inconsistent). The strict mode requires CertVerifyMode to be set to enable.
        self.sni_verify_mode = sni_verify_mode
        # The list of source IP addresses for all TLS inspection scopes under the current policy.
        self.source = source
        # The number of TLS inspection policy specifications consumed by the current policy. This value is the sum of the specifications consumed by each scope in the policy. The number of specifications consumed by a single scope = Number of source addresses (IP addresses) × Number of destination addresses (CIDR blocks) × Number of source port ranges × Number of destination port ranges.
        self.spread_cnt = spread_cnt
        # The description of the TLS inspection policy.
        self.tls_inspect_rule_description = tls_inspect_rule_description
        # The ID of the TLS inspection policy.
        self.tls_inspect_rule_id = tls_inspect_rule_id
        # The Policy Name of the TLS inspection policy.
        self.tls_inspect_rule_name = tls_inspect_rule_name
        # The status of the policy. Valid values:
        # - **enabled**: Enabled.
        # - **disabled**: Disabled.
        self.tls_inspect_rule_status = tls_inspect_rule_status

    def validate(self):
        if self.association_firewalls:
            for v1 in self.association_firewalls:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ali_uid is not None:
            result['AliUid'] = self.ali_uid

        result['AssociationFirewalls'] = []
        if self.association_firewalls is not None:
            for k1 in self.association_firewalls:
                result['AssociationFirewalls'].append(k1.to_map() if k1 else None)

        if self.ca_cert_id is not None:
            result['CaCertId'] = self.ca_cert_id

        if self.cert_verify_mode is not None:
            result['CertVerifyMode'] = self.cert_verify_mode

        if self.domain_match_mode is not None:
            result['DomainMatchMode'] = self.domain_match_mode

        if self.domains is not None:
            result['Domains'] = self.domains

        if self.ech_action is not None:
            result['EchAction'] = self.ech_action

        if self.exclude_built_in_domains is not None:
            result['ExcludeBuiltInDomains'] = self.exclude_built_in_domains

        if self.handshake_fail_bypass_ttl is not None:
            result['HandshakeFailBypassTtl'] = self.handshake_fail_bypass_ttl

        if self.handshake_fail_policy is not None:
            result['HandshakeFailPolicy'] = self.handshake_fail_policy

        if self.inspect_mode is not None:
            result['InspectMode'] = self.inspect_mode

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.product is not None:
            result['Product'] = self.product

        if self.sni_verify_mode is not None:
            result['SniVerifyMode'] = self.sni_verify_mode

        if self.source is not None:
            result['Source'] = self.source

        if self.spread_cnt is not None:
            result['SpreadCnt'] = self.spread_cnt

        if self.tls_inspect_rule_description is not None:
            result['TlsInspectRuleDescription'] = self.tls_inspect_rule_description

        if self.tls_inspect_rule_id is not None:
            result['TlsInspectRuleId'] = self.tls_inspect_rule_id

        if self.tls_inspect_rule_name is not None:
            result['TlsInspectRuleName'] = self.tls_inspect_rule_name

        if self.tls_inspect_rule_status is not None:
            result['TlsInspectRuleStatus'] = self.tls_inspect_rule_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliUid') is not None:
            self.ali_uid = m.get('AliUid')

        self.association_firewalls = []
        if m.get('AssociationFirewalls') is not None:
            for k1 in m.get('AssociationFirewalls'):
                temp_model = main_models.ListTlsInspectRulesResponseBodyTlsInspectRulesAssociationFirewalls()
                self.association_firewalls.append(temp_model.from_map(k1))

        if m.get('CaCertId') is not None:
            self.ca_cert_id = m.get('CaCertId')

        if m.get('CertVerifyMode') is not None:
            self.cert_verify_mode = m.get('CertVerifyMode')

        if m.get('DomainMatchMode') is not None:
            self.domain_match_mode = m.get('DomainMatchMode')

        if m.get('Domains') is not None:
            self.domains = m.get('Domains')

        if m.get('EchAction') is not None:
            self.ech_action = m.get('EchAction')

        if m.get('ExcludeBuiltInDomains') is not None:
            self.exclude_built_in_domains = m.get('ExcludeBuiltInDomains')

        if m.get('HandshakeFailBypassTtl') is not None:
            self.handshake_fail_bypass_ttl = m.get('HandshakeFailBypassTtl')

        if m.get('HandshakeFailPolicy') is not None:
            self.handshake_fail_policy = m.get('HandshakeFailPolicy')

        if m.get('InspectMode') is not None:
            self.inspect_mode = m.get('InspectMode')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('Product') is not None:
            self.product = m.get('Product')

        if m.get('SniVerifyMode') is not None:
            self.sni_verify_mode = m.get('SniVerifyMode')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SpreadCnt') is not None:
            self.spread_cnt = m.get('SpreadCnt')

        if m.get('TlsInspectRuleDescription') is not None:
            self.tls_inspect_rule_description = m.get('TlsInspectRuleDescription')

        if m.get('TlsInspectRuleId') is not None:
            self.tls_inspect_rule_id = m.get('TlsInspectRuleId')

        if m.get('TlsInspectRuleName') is not None:
            self.tls_inspect_rule_name = m.get('TlsInspectRuleName')

        if m.get('TlsInspectRuleStatus') is not None:
            self.tls_inspect_rule_status = m.get('TlsInspectRuleStatus')

        return self

class ListTlsInspectRulesResponseBodyTlsInspectRulesAssociationFirewalls(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        firewall_type: str = None,
    ):
        # The ID of the asset. The asset ID is empty for the Internet Border firewall.
        self.asset_id = asset_id
        # The type of the Cloud Firewall. Valid values:
        # - **internet**: the Internet Border firewall.
        self.firewall_type = firewall_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['AssetId'] = self.asset_id

        if self.firewall_type is not None:
            result['FirewallType'] = self.firewall_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetId') is not None:
            self.asset_id = m.get('AssetId')

        if m.get('FirewallType') is not None:
            self.firewall_type = m.get('FirewallType')

        return self

