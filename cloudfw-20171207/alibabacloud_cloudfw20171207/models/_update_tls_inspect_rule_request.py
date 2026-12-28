# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateTlsInspectRuleRequest(DaraModel):
    def __init__(
        self,
        ca_cert_id: str = None,
        cert_verify_mode: str = None,
        clear_domains: bool = None,
        domain_match_mode: str = None,
        domains: List[str] = None,
        ech_action: str = None,
        exclude_built_in_domains: bool = None,
        handshake_fail_bypass_ttl: str = None,
        handshake_fail_policy: str = None,
        inspect_mode: str = None,
        sni_verify_mode: str = None,
        tls_inspect_rule_description: str = None,
        tls_inspect_rule_id: str = None,
        tls_inspect_rule_name: str = None,
        tls_inspect_rule_status: str = None,
    ):
        # The ID of the CA certificate.
        # 
        # > You can call the ListTlsInspectCACertificates operation to query existing CA certificates.
        self.ca_cert_id = ca_cert_id
        # The server certificate verification mode. Valid values: enable (enables verification) and disable (disables verification). If this parameter is not specified, the original value is retained. If an empty string is explicitly passed, the value is reset to disable. If SniVerifyMode is set to strict, this parameter must be set to enable.
        self.cert_verify_mode = cert_verify_mode
        # Specifies whether to clear the custom domain name list. Valid values: true (clears the list) and false (does not actively clear the list, and updates the list based on the Domains parameter). Default value: false. If this parameter is set to true, a non-empty Domains list must not be passed at the same time. This parameter does not modify DomainMatchMode or the built-in domain name exclusion settings.
        self.clear_domains = clear_domains
        # The matching mode for Domains. Valid values: exclusion (excludes the domain names in the list and performs TLS offloading only for the remaining domain names) and inclusion (performs TLS offloading only for the domain names in the list). If this parameter is not specified, the original value is retained. If an empty string is explicitly passed, the value is reset to exclusion. An empty list does not exclude any custom domain names in exclusion mode, and does not offload any domain names in inclusion mode.
        self.domain_match_mode = domain_match_mode
        # The list of custom domain names for TLS inspection. The domain names are included or excluded based on DomainMatchMode. If this parameter is not specified, the original list is retained. If an empty list is passed, the list is cleared. A maximum of 1,000 domain names are supported, and exact duplicates are not allowed. If ClearDomains is set to true, a non-empty list must not be passed.
        self.domains = domains
        # The processing method of the policy for TLS connections that use Encrypted Client Hello (ECH). Valid values:
        # 
        # - **block**: Blocks the connection (default).
        # - **bypass**: Allows the connection and skips TLS inspection.
        # 
        # When InspectMode is set to offload, the only valid value is block.
        self.ech_action = ech_action
        # Specifies whether to add built-in domain names to the TLS offloading exclusion list. Valid values: true (excludes built-in domain names) and false (does not automatically exclude built-in domain names). If this parameter is not specified, the original value is retained. This parameter takes effect only when DomainMatchMode is set to exclusion.
        self.exclude_built_in_domains = exclude_built_in_domains
        # The bypass validity period after a TLS handshake failure, in seconds. Valid values: 0 to 3153600000. If this parameter is not specified, the original value is retained. If an empty string is explicitly passed, the value is processed as 0. If HandshakeFailPolicy is set to businessFirst, this value must be greater than 0.
        self.handshake_fail_bypass_ttl = handshake_fail_bypass_ttl
        # The processing policy after a TLS handshake failure. Valid values: securityFirst (prioritizes security and disconnects the session) and businessFirst (prioritizes business and does not perform TLS offloading for subsequent requests within the bypass validity period). If this parameter is not specified, the original value is retained. If an empty string is explicitly passed, the value is reset to securityFirst. If this parameter is set to businessFirst, HandshakeFailBypassTtl must be greater than 0.
        self.handshake_fail_policy = handshake_fail_policy
        # The TLS inspection pattern. Valid values: 
        # 
        # - **offload**: TLS uninstall and decryption inspection (default).
        # - **certOnly**: Inspects only the certificate and does not decrypt service traffic.
        self.inspect_mode = inspect_mode
        # The consistency verification mode between the Server Name Indication (SNI) and the server certificate. Valid values: disable (disables verification), enable (returns the Subject Alternative Name (SAN) information in the certificate to the client if they are inconsistent), and strict (disconnects the session if they are inconsistent). If this parameter is not specified, the original value is retained. If an empty string is explicitly passed, the value is reset to disable. If this parameter is set to strict, CertVerifyMode must be set to enable.
        self.sni_verify_mode = sni_verify_mode
        # The description of the policy. The maximum length is 256 bytes.
        self.tls_inspect_rule_description = tls_inspect_rule_description
        # The ID of the TLS inspection policy.
        # 
        # > You can call the ListTlsInspectRules operation to query TLS inspection policies.
        # 
        # This parameter is required.
        self.tls_inspect_rule_id = tls_inspect_rule_id
        # The Policy Name. The maximum length is 256 bytes.
        self.tls_inspect_rule_name = tls_inspect_rule_name
        # The status of the policy. Valid values:
        # 
        # - **enabled**: Enabled.
        # - **disabled**: Disabled.
        self.tls_inspect_rule_status = tls_inspect_rule_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ca_cert_id is not None:
            result['CaCertId'] = self.ca_cert_id

        if self.cert_verify_mode is not None:
            result['CertVerifyMode'] = self.cert_verify_mode

        if self.clear_domains is not None:
            result['ClearDomains'] = self.clear_domains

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

        if self.sni_verify_mode is not None:
            result['SniVerifyMode'] = self.sni_verify_mode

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
        if m.get('CaCertId') is not None:
            self.ca_cert_id = m.get('CaCertId')

        if m.get('CertVerifyMode') is not None:
            self.cert_verify_mode = m.get('CertVerifyMode')

        if m.get('ClearDomains') is not None:
            self.clear_domains = m.get('ClearDomains')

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

        if m.get('SniVerifyMode') is not None:
            self.sni_verify_mode = m.get('SniVerifyMode')

        if m.get('TlsInspectRuleDescription') is not None:
            self.tls_inspect_rule_description = m.get('TlsInspectRuleDescription')

        if m.get('TlsInspectRuleId') is not None:
            self.tls_inspect_rule_id = m.get('TlsInspectRuleId')

        if m.get('TlsInspectRuleName') is not None:
            self.tls_inspect_rule_name = m.get('TlsInspectRuleName')

        if m.get('TlsInspectRuleStatus') is not None:
            self.tls_inspect_rule_status = m.get('TlsInspectRuleStatus')

        return self

