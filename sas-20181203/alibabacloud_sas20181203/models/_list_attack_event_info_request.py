# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAttackEventInfoRequest(DaraModel):
    def __init__(
        self,
        attack_instance: str = None,
        attack_type: str = None,
        current_page: int = None,
        dst_port: str = None,
        end_time: int = None,
        lang: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        src_ip: str = None,
        start_time: int = None,
    ):
        # The attacked asset. You can specify the instance name, public IP address, or private IP address.
        self.attack_instance = attack_instance
        # The attack type. Valid values:
        # - 9: SQL Server brute-force attacks
        # - 5: SSH brute-force attacks
        # - 6: RDP brute-force attacks
        # - 101: Java Struts2 attack interception
        # - 102: Redis attack interception
        # - 103: AntSword WebShell communication
        # - 104: China Chopper WebShell communication
        # - 133: XISE WebShell communication
        # - 161: WebShell upload
        # - 209: PHP WebShell upload
        # - 210: JSP WebShell upload
        # - 211: ASP WebShell upload
        # - 215: WebShell upload with special suffix
        # - ai_webshell: Intelligent defense against WebShell upload
        # - java_common_rce: Interception of common Java RCE vulnerabilities
        # - alinet_webrce: Adaptive web attack defense
        self.attack_type = attack_type
        # The page number of the current page for paging in a paged query.
        self.current_page = current_page
        # The Attack Target Ports.
        self.dst_port = dst_port
        # The timestamp of the end time.
        # 
        # This parameter is required. If you do not specify this parameter, the API returns an HTTP 400 error.
        self.end_time = end_time
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The maximum number of entries to return on each page for paging in a paged query.
        self.page_size = page_size
        # The ID of the member accounts in the Resource Directory folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The Attack Source IP Addresses.
        self.src_ip = src_ip
        # The timestamp of the start time.
        # 
        # The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required. If you do not specify this parameter, the API returns an HTTP 400 error.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attack_instance is not None:
            result['AttackInstance'] = self.attack_instance

        if self.attack_type is not None:
            result['AttackType'] = self.attack_type

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.dst_port is not None:
            result['DstPort'] = self.dst_port

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.src_ip is not None:
            result['SrcIp'] = self.src_ip

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttackInstance') is not None:
            self.attack_instance = m.get('AttackInstance')

        if m.get('AttackType') is not None:
            self.attack_type = m.get('AttackType')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('DstPort') is not None:
            self.dst_port = m.get('DstPort')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SrcIp') is not None:
            self.src_ip = m.get('SrcIp')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

