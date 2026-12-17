# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateZoneRecordRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        lang: str = None,
        line: str = None,
        priority: int = None,
        record_id: int = None,
        rr: str = None,
        ttl: int = None,
        type: str = None,
        user_client_ip: str = None,
        value: str = None,
        weight: int = None,
    ):
        # A client token that is used to ensure the idempotence of the request. The client generates the value, which must be unique among different requests. The token can contain a maximum of 64 ASCII characters.
        self.client_token = client_token
        # The language of the response. Valid values:
        # 
        # - zh: Chinese.
        # 
        # - en: English.
        # 
        # Default value: en
        self.lang = lang
        # The DNS resolution line. The default value is default.
        self.line = line
        # The priority of the MX record. You can set different priorities for mail servers. Valid values: 1 to 99. A smaller value indicates a higher priority.
        # 
        # > This parameter is required if the record type is MX.
        self.priority = priority
        # The ID of the DNS record. To obtain the ID, call the DescribeZoneRecords operation to query a list of DNS records.
        # 
        # This parameter is required.
        self.record_id = record_id
        # The host record. This is the prefix of a domain name. Common examples include www, @, \* (for wildcard DNS), and mail (for mailboxes).
        # 
        # For example, to resolve @.example.com, set the host record to "@", not an empty string.
        # 
        # This parameter is required.
        self.rr = rr
        # The time to live (TTL) in seconds (s). Valid values: 5, 30, 60, 3600 (1 hour), 43200 (12 hours), and 86400 (1 day).
        self.ttl = ttl
        # The type of the DNS record. The following types are supported:
        # 
        # - **A**: Maps a domain name to an IPv4 address in dotted decimal notation.
        # 
        # - **AAAA**: Maps a domain name to an IPv6 address.
        # 
        # - **CNAME**: Maps a domain name to another domain name.
        # 
        # - **TXT**: A text record. The text can be up to 255 characters in length. TXT records are often used for Sender Policy Framework (SPF) records to prevent spam.
        # 
        # - **MX**: Maps a domain name to the domain name of a mail server.
        # 
        # - **PTR**: Maps an IP address to a domain name.
        # 
        # - **SRV**: A service record that specifies the server for a specific service. The format is: Priority Weight Port Target. Each part must be separated by a space.
        # 
        # > Before adding a PTR record, configure a reverse lookup zone. For more information, see [Reverse DNS lookup and PTR records](https://help.aliyun.com/document_detail/2592976.html)
        # 
        # This parameter is required.
        self.type = type
        # The IP address of the client.
        self.user_client_ip = user_client_ip
        # The record value. Enter a value that corresponds to the record type.
        # 
        # This parameter is required.
        self.value = value
        # The weight of the record. Valid values are integers from 1 to 100. The default value is 1. You can set different weights for records to return IP addresses in proportion to their weights.
        self.weight = weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.line is not None:
            result['Line'] = self.line

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.record_id is not None:
            result['RecordId'] = self.record_id

        if self.rr is not None:
            result['Rr'] = self.rr

        if self.ttl is not None:
            result['Ttl'] = self.ttl

        if self.type is not None:
            result['Type'] = self.type

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        if self.value is not None:
            result['Value'] = self.value

        if self.weight is not None:
            result['Weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Line') is not None:
            self.line = m.get('Line')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('RecordId') is not None:
            self.record_id = m.get('RecordId')

        if m.get('Rr') is not None:
            self.rr = m.get('Rr')

        if m.get('Ttl') is not None:
            self.ttl = m.get('Ttl')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

