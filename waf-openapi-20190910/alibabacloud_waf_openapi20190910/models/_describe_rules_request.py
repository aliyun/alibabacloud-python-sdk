# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRulesRequest(DaraModel):
    def __init__(
        self,
        application_type: int = None,
        cve_id_key: str = None,
        instance_id: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
        protection_type: int = None,
        region: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        risk_level: int = None,
        rule_group_id: int = None,
        rule_id_key: str = None,
        source_ip: str = None,
    ):
        # The application type. Valid values:
        # -  **0**: general
        # -  **1**: WordPress
        # -  **2**: DedeCMS
        # -  **3**: Discuz
        # -  **4**: phpCMS
        # -  **5**: ECShop
        # -  **6**: ShopEx
        # -  **7**: Drupal
        # -  **8**: Joomla
        # -  **9**: MetInfo
        # -  **10**: Struts2
        # -  **11**: SpringBoot
        # -  **12**: JBoss
        # -  **13**: WebLogic
        # -  **14**: WebSphere
        # -  **15**: Tomcat
        # -  **16**: ES
        # -  **17**: ThinkPHP
        # -  **18**: Fastjson
        # -  **19**: ImageMagick
        # -  **20**: PHPWind
        # -  **21**: PHPAdmin
        # -  **99**: other
        self.application_type = application_type
        # CVE ID
        self.cve_id_key = cve_id_key
        # Instance ID of the Web Application Firewall (WAF) instance.
        # 
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query instance ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The language of the rule name. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The page number. Default value: **1**.
        self.page_number = page_number
        # The number of entries to return on each page during paging for a paged query. Default value: **10**.
        self.page_size = page_size
        # The protection type. Valid values:
        # -  **11**: SQL injection      
        # -  **12**: cross-site scripting (XSS)              
        # -  **13**: code execute    
        # -  **14**: CRLF      
        # -  **15**: local file inclusion (LFI) 
        # -  **16**: remote file inclusion (RFI)
        # -  **17**: webshell             
        # -  **19**: cross-site request forgery            
        # -  **20**: other               
        # -  **21**: SEMA
        self.protection_type = protection_type
        # The region ID. Valid values: 
        # - **cn**: Chinese mainland (default)
        # - **cn-hongkong**: outside the Chinese mainland
        self.region = region
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: Chinese mainland
        # 
        # - **ap-southeast-1**: outside the Chinese mainland
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management. Default value: empty, which indicates the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id
        # The risk level of the check item to query. Valid values:
        # 
        # - **0**: high risk
        # - **1**: medium risk
        # - **2**: low risk
        self.risk_level = risk_level
        # The ID of the regular expression rule group.
        # 
        # This parameter is required.
        self.rule_group_id = rule_group_id
        # The ID of the rule. Fuzzy search is supported.
        self.rule_id_key = rule_id_key
        # The source IP address of the request. You do not need to specify this parameter. The system automatically obtains the value.
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_type is not None:
            result['ApplicationType'] = self.application_type

        if self.cve_id_key is not None:
            result['CveIdKey'] = self.cve_id_key

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.protection_type is not None:
            result['ProtectionType'] = self.protection_type

        if self.region is not None:
            result['Region'] = self.region

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.rule_group_id is not None:
            result['RuleGroupId'] = self.rule_group_id

        if self.rule_id_key is not None:
            result['RuleIdKey'] = self.rule_id_key

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationType') is not None:
            self.application_type = m.get('ApplicationType')

        if m.get('CveIdKey') is not None:
            self.cve_id_key = m.get('CveIdKey')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProtectionType') is not None:
            self.protection_type = m.get('ProtectionType')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('RuleGroupId') is not None:
            self.rule_group_id = m.get('RuleGroupId')

        if m.get('RuleIdKey') is not None:
            self.rule_id_key = m.get('RuleIdKey')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

