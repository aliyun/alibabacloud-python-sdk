# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddZoneRecordRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        lang: str = None,
        line: str = None,
        priority: int = None,
        remark: str = None,
        rr: str = None,
        ttl: int = None,
        type: str = None,
        user_client_ip: str = None,
        value: str = None,
        weight: int = None,
        zone_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The token can contain a maximum of 64 ASCII characters.
        self.client_token = client_token
        # The language of the response. Valid values:
        # 
        # - zh: Chinese.
        # 
        # - en: English.
        # 
        # Default value: en.
        self.lang = lang
        # The source of the DNS query. Valid values:
        # 
        # - default: The default DNS line, which is equivalent to a global line. We recommend that you configure the default line as a fallback to ensure that a DNS record is returned when no intelligent line is matched.
        # - Alibaba Cloud line: Indicates that the DNS query originates from Alibaba Cloud, including the public cloud, Finance Cloud, and Gov Cloud.
        # - Custom line: Allows you to customize internal domain name resolution to return specific IP addresses for DNS queries from a specific CIDR block.
        # 
        # > - Only domain names in built-in authoritative accelerated zones support adding DNS query source lines.
        # > - To select the default resolution, enter default. For the Alibaba Cloud line and custom lines, you must enter the specified line code.
        # 
        # Example: aliyun_r_cn-beijing-a.
        self.line = line
        # The priority of the MX record. A smaller value indicates a higher priority. Valid values: **[1,99]**.
        self.priority = priority
        # The remark.
        self.remark = remark
        # The hostname record. The hostname record is the prefix of the domain name. Common values include www, @, * (wildcard DNS record), and mail (commonly used for email).
        # 
        # For example, to resolve @.example.com, set the hostname record to @ instead of leaving it empty.
        # 
        # This parameter is required.
        self.rr = rr
        # The local cache time-to-live (TTL). Valid values: 5, 30, 60, 3600 (1 hour), 43200 (12 hours), and 86400 (24 hours). Unit: seconds. Default value: 60.
        self.ttl = ttl
        # The type of the DNS record. Valid values:
        # 
        # - **A**: Maps the domain name to an IPv4 address in dotted-decimal format.
        # - **AAAA**: Maps the domain name to an IPv6 address.
        # - **CNAME**: Maps the domain name to another domain name.
        # - **TXT**: Specifies a text string up to 255 characters in length. It is typically used for Sender Policy Framework (SPF) records to prevent spam.
        # - **MX**: Maps the domain name to the domain name of a mail server.
        # - **PTR**: Maps an IP address to a domain name.
        # - **SRV**: Records the server that provides a specific service. The format is priority weight port target address, with each item separated by a space.
        # 
        # > Before adding a PTR record, you must configure a reverse resolution zone. For more information, see [Reverse resolution and PTR records](https://help.aliyun.com/document_detail/2592976.html).
        # 
        # This parameter is required.
        self.type = type
        # The IP address of the user.
        self.user_client_ip = user_client_ip
        # The record value. Specify the record value based on the DNS record type.
        # 
        # This parameter is required.
        self.value = value
        # The weight value. The value must be an integer from 1 to 100. Default value: 1. You can set different weight values for each address so that DNS queries return addresses based on the weight ratio.
        self.weight = weight
        # The zone ID, which is the unique identifier of the zone.
        # 
        # This parameter is required.
        self.zone_id = zone_id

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

        if self.remark is not None:
            result['Remark'] = self.remark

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

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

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

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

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

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

