# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionModuleRulesRequest(DaraModel):
    def __init__(
        self,
        defense_type: str = None,
        domain: str = None,
        instance_id: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
        query: str = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The type of the protection feature configuration to query. Valid values:
        # 
        # - **waf-codec**: queries the decoding settings of the rule DPI engine.
        # 
        # - **tamperproof**: queries the website tamper-proofing rule configurations.
        # 
        # - **dlp**: queries the sensitive information leakage prevention rule configurations.
        # 
        # - **ng_account**: queries the account security rule configurations.
        # 
        # - **bot_crawler**: queries the allowed crawler rule configurations.
        # 
        # - **bot_intelligence**: queries the bot threat intelligence rule configurations.
        # 
        # - **antifraud**: queries the data risk control protection request configurations.
        # 
        # - **antifraud_js**: queries the data risk control JavaScript insertion page configurations.
        # 
        # - **bot_algorithm**: queries the intelligent algorithm rule configurations.
        # 
        # - **bot_wxbb_pkg**: queries the version protection rules for app protection.
        # 
        # - **bot_wxbb**: queries the path protection rules for app protection.
        # 
        # - **ac_blacklist**: queries the IP blacklist rule configurations.
        # 
        # - **ac_highfreq**: queries the automatic IP address blocking rule configurations for high-frequency web attacks.
        # 
        # - **ac_dirscan**: queries the folder scan protection rule configurations.
        # 
        # - **ac_custom**: queries the custom protection policy rule configurations.
        # 
        # - **whitelist**: queries the whitelist rule configurations.
        # 
        # This parameter is required.
        self.defense_type = defense_type
        # The domain name to query. Details:
        # 
        # - If the **DefenseType** setting is a value other than **ng_account** (which means you are querying website protection settings other than account security rules), you must specify this parameter.
        #     > You can invoke [DescribeDomainList](https://help.aliyun.com/document_detail/255880.html) to query all domain names that are added to WAF.
        # 
        # - If the **DefenseType** setting is **ng_account** (which means you are querying account security rules), do not specify this parameter. Otherwise, an error message is returned.
        self.domain = domain
        # The ID of the WAF instance.
        # 
        # > You can call [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) to query the ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The language of the rule name. Valid values:
        # 
        # - **zh**: Chinese.
        # - **en**: English.
        # - **ja**: Japanese.
        self.lang = lang
        # The page number of the current page during paging. Default value: **1**.
        self.page_number = page_number
        # The number of rules to return on each page during paging. Default value: **10**.
        self.page_size = page_size
        # The settings for the filtering and sorting of rules, expressed as a JSON format string. The JSON string contains the following parameters:
        # 
        # > This parameter must use the Base64 encoding format. Construct a JSON format string based on the following parameter description and then transform it into the Base64 encoding format.
        # 
        # - **filter**: JSON format string | Optional | The filter conditions, described as a JSON string format that contains the following parameters:
        # 
        #     - **nameId**: String | Optional | Queries rules whose rule ID is equal to this value or whose rule name contains this value.
        # 
        #     - **scene**: String | Optional | The settings for the protection module to query. The valid values are the same as those of the **DefenseType** parameter.
        # 
        #     - **enabled**: Boolean | Optional | The settings for the rule status to query. Valid values:
        #          - **false**: disabled.
        # 
        #         - **true**: enabled.
        # 
        #     - **status**: Integer | Optional | The settings for the rule status to query. This parameter has the same meaning as the **enabled** parameter. Valid values:
        # 
        #         - **0**: disabled.
        # 
        #         - **1**: enabled.
        # 
        #     - **ruleId**: Integer | Optional | The settings for the rule ID to query.
        # 
        #     - **ruleIdList**: Array | Optional | The settings for the list of rule IDs to query. Separate multiple rule IDs with commas (,).
        # 
        #     - **sceneList**: Array | Optional | The settings for the list of protection modules to query. The valid values are the same as those of the **DefenseType** parameter. Separate multiple protection modules with commas (,).
        # 
        #     - **originList**: Array | Optional | The settings for the rule sources. Valid values: **system** (automatically generated by the system) and **custom** (manually created). Separate multiple sources with commas (,).
        # 
        #     - **tag**: String | Optional | If the settings for the protection module to query is the Protection whitelist (**whitelist**), you can use this parameter to query whitelist rules that skip detection for a specified module. For the valid values and meanings of the **tag** parameter, see the description of whitelist rule configurations in the response parameters.
        # 
        #     - **origin**: String | Optional | If the settings for the protection module to query is the Protection whitelist (**whitelist**), you can use this parameter to query whitelist rules automatically added by the WAF intelligent rule hosting feature. Set the value to **ai**. If you do not set this parameter, all whitelist rules are queried, including manually added rules and rules automatically added by the intelligent rule hosting feature.
        # 
        #     - **category**: String | Optional | If the settings for the protection module to query is the Protection whitelist (**whitelist**), you can use this parameter to query a specified whitelist categorization. Valid values:
        # 
        #         - **waf**: website whitelist.
        # 
        #         - **ws**: web intrusion prevention whitelist.
        # 
        #         - **ac**: access control or throttling whitelist.
        # 
        #         - **ds**: data security whitelist.
        # 
        # - **orderBy**: String | Optional | The sorting field. Valid values:
        # 
        #     - **action**: the action of the rule. This value is valid only when you query custom protection policy rules.
        # 
        #     - **gmt_modified**: the last modification time. This is the default value.
        # 
        #     - **name**: the rule name.
        # 
        #     - **status**: the rule status.
        # 
        # - **desc**: Boolean | Optional | Specifies whether to sort the rules in descending order. Valid values:
        # 
        #     - **false**: sorts the rules in ascending order.
        # 
        #     - **true**: sorts the rules in descending order. This is the default value.
        self.query = query
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management.
        # 
        # If you do not specify this parameter, the default resource group is used.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.defense_type is not None:
            result['DefenseType'] = self.defense_type

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.query is not None:
            result['Query'] = self.query

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefenseType') is not None:
            self.defense_type = m.get('DefenseType')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

