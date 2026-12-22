# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeRulesResponseBody(DaraModel):
    def __init__(
        self,
        is_subscribe: int = None,
        request_id: str = None,
        rule_group_name: str = None,
        rule_group_template_id: str = None,
        rule_group_template_name: str = None,
        rules: List[main_models.DescribeRulesResponseBodyRules] = None,
        total_count: int = None,
    ):
        # The automatic update status of the rule group. Valid values:
        # 
        # - 1: automatic update
        # 
        # - 2: no automatic update
        self.is_subscribe = is_subscribe
        # The ID of the request.
        self.request_id = request_id
        # The name of the regular expression rule group.
        self.rule_group_name = rule_group_name
        # The ID of the regular expression rule group.
        self.rule_group_template_id = rule_group_template_id
        # The name of the rule group.
        self.rule_group_template_name = rule_group_template_name
        # The list of rules.
        self.rules = rules
        # The total number of rules returned.
        self.total_count = total_count

    def validate(self):
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_subscribe is not None:
            result['IsSubscribe'] = self.is_subscribe

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.rule_group_name is not None:
            result['RuleGroupName'] = self.rule_group_name

        if self.rule_group_template_id is not None:
            result['RuleGroupTemplateId'] = self.rule_group_template_id

        if self.rule_group_template_name is not None:
            result['RuleGroupTemplateName'] = self.rule_group_template_name

        result['Rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['Rules'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IsSubscribe') is not None:
            self.is_subscribe = m.get('IsSubscribe')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RuleGroupName') is not None:
            self.rule_group_name = m.get('RuleGroupName')

        if m.get('RuleGroupTemplateId') is not None:
            self.rule_group_template_id = m.get('RuleGroupTemplateId')

        if m.get('RuleGroupTemplateName') is not None:
            self.rule_group_template_name = m.get('RuleGroupTemplateName')

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.DescribeRulesResponseBodyRules()
                self.rules.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeRulesResponseBodyRules(DaraModel):
    def __init__(
        self,
        application_type: int = None,
        cve_id: str = None,
        cve_url: str = None,
        description: str = None,
        protection_type: int = None,
        risk_level: int = None,
        rule_id: int = None,
        rule_name: str = None,
        update_time: int = None,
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
        # The CVE ID.
        self.cve_id = cve_id
        # The CVE link.
        self.cve_url = cve_url
        # The description of the rule.
        self.description = description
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
        # The risk level of the rule. Valid values:
        # 
        # - **0**: high risk
        # - **1**: medium risk
        # - **2**: low risk
        self.risk_level = risk_level
        # The ID of the rule.
        self.rule_id = rule_id
        # The name of the rule.
        self.rule_name = rule_name
        # The time when the rule was updated.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_type is not None:
            result['ApplicationType'] = self.application_type

        if self.cve_id is not None:
            result['CveId'] = self.cve_id

        if self.cve_url is not None:
            result['CveUrl'] = self.cve_url

        if self.description is not None:
            result['Description'] = self.description

        if self.protection_type is not None:
            result['ProtectionType'] = self.protection_type

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationType') is not None:
            self.application_type = m.get('ApplicationType')

        if m.get('CveId') is not None:
            self.cve_id = m.get('CveId')

        if m.get('CveUrl') is not None:
            self.cve_url = m.get('CveUrl')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ProtectionType') is not None:
            self.protection_type = m.get('ProtectionType')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

