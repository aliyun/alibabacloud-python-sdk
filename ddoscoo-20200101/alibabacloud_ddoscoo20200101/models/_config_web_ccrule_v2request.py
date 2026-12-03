# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConfigWebCCRuleV2Request(DaraModel):
    def __init__(
        self,
        domain: str = None,
        expires: int = None,
        rule_list: str = None,
    ):
        # The domain name of the website service.
        # > The domain name must have a traffic forwarding rule configured for website services. You can call [DescribeDomains](https://help.aliyun.com/document_detail/91724.html) to query all domain names.
        # 
        # This parameter is required.
        self.domain = domain
        # The validity period of the rule. Unit: seconds. Default value: 0, which indicates that the rule permanently takes effect.
        self.expires = expires
        # The configuration of the frequency control rule, expressed as a JSON-formatted string. The structure is as follows:
        # - **action**: String type, required. The action to perform when a match occurs. Valid values:
        #     - **block**: Blocks the request.
        #     - **challenge**: JavaScript Challenge.
        #     - **watch**: Monitors the request.
        # - **name**: String type, required. The name of the rule.
        # - **condition**: Map type, required. The match conditions. The structure is as follows:
        # 
        #     > If multiple match conditions are specified, they are evaluated using the AND logical operator.
        # 
        #     - **field**: String type, required. The match field.
        #     - **match_method**: String type, required. The match method.
        #  
        #         > For more information about the valid values of **field** and **match_method**, see the supplementary description below the request parameter table.
        # 
        #     - **header_name**: String type, optional. The name of the custom HTTP header field.
        # 
        #         > This parameter is valid only when **field** is set to **header**.
        # 
        #     - **content**: String type, required. The match content.
        # - **ratelimit**: String type, required. The rate limiting field. You can collect frequency statistics based on IP addresses or custom headers. The structure is as follows:
        #   - **interval**: Integer type, required. The statistical period. Unit: seconds.
        #   - **ttl**: Integer type, required. The duration of the action. Unit: seconds.
        #   - **threshold**: Integer type, required. The threshold.
        #   - **subkey**: String type, optional. The name of the field. This parameter is required only when the statistical source is a header.
        #   - **target**: String type, required. The statistical source. Valid values: **ip** and **header**.
        # - **status_code**: String type, optional. Enabling status code field. You can collect statistics based on the number or frequency of status codes. The structure is as follows:
        #   - **enabled**: Boolean type, required. Specifies whether to enable status code statistics.
        #   - **code**: Integer type, required. Enabling status code. Valid values: **100** to **599**.
        #   - **use_ratio**: Boolean type, required. Specifies whether to use a ratio.
        #   - **ratio_threshold**: Integer type, optional. The ratio of enabling status code. When a ratio is used, the action is triggered only when the ratio of the corresponding status code reaches the **ratio_threshold**. Valid values: **1** to **100**.
        #   - **count_threshold**: Integer type, optional. The number of times enabling status code appears. When a ratio is not used, the action is triggered only when the number of times the corresponding status code appears reaches the **count_threshold**. Valid values: **2** to **50000**.
        # - **statistics**: String type, optional. The deduplication statistics. This parameter can be left empty. If it is left empty, deduplication is not performed. The structure is as follows:
        #   - **mode**: String type, required. Specifies whether to enable deduplication for statistics. Valid values:
        #     - **count**: no deduplication
        #     - **distinct**: deduplication
        #   - **field**: String type, required. The statistical source for deduplication. Valid values: **ip**, **header**, and **uri**.
        #   - **header_name**: String type, optional. The name of the field. This parameter is required only when the statistical source is **header**.
        # 
        # This parameter is required.
        self.rule_list = rule_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.expires is not None:
            result['Expires'] = self.expires

        if self.rule_list is not None:
            result['RuleList'] = self.rule_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('Expires') is not None:
            self.expires = m.get('Expires')

        if m.get('RuleList') is not None:
            self.rule_list = m.get('RuleList')

        return self

