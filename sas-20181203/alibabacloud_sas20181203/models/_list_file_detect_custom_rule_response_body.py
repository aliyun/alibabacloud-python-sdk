# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListFileDetectCustomRuleResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListFileDetectCustomRuleResponseBodyData] = None,
        page_info: main_models.ListFileDetectCustomRuleResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The data details.
        self.data = data
        # The pagination information.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListFileDetectCustomRuleResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('PageInfo') is not None:
            temp_model = main_models.ListFileDetectCustomRuleResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListFileDetectCustomRuleResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of entries returned on the current page.
        self.count = count
        # The current page number of the returned result.
        self.current_page = current_page
        # The maximum number of entries returned per page in a paging query.
        self.page_size = page_size
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListFileDetectCustomRuleResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_selection_flag: str = None,
        bucket_list: List[str] = None,
        description: str = None,
        event_name: str = None,
        gmt_modified: int = None,
        id: int = None,
        remark: str = None,
        risk_level: str = None,
        rule_content: List[main_models.ListFileDetectCustomRuleResponseBodyDataRuleContent] = None,
        source: str = None,
        status: int = None,
    ):
        # The selected asset scope. Valid values:
        # 
        # - **all_bucket**: All buckets.
        self.asset_selection_flag = asset_selection_flag
        # The list of buckets where the rule takes effect.
        self.bucket_list = bucket_list
        # The description.
        self.description = description
        # The name of the threat tag.
        self.event_name = event_name
        # The time when the rule was last modified. The value is a UNIX timestamp in milliseconds.
        self.gmt_modified = gmt_modified
        # The rule IDs.
        self.id = id
        # The remark.
        self.remark = remark
        # The risk level. Valid values:
        # 
        # - **high**: High-risk.
        # - **medium**: Medium-risk.
        # - **low**: Low-risk.
        self.risk_level = risk_level
        # The rule content.
        self.rule_content = rule_content
        # The product type for which the rule takes effect. Valid values:
        # - **OSS**: Object Storage Service (OSS).
        # - **NAS**: File Storage NAS.
        # This parameter may be empty for historical rules.
        self.source = source
        # The status of the rule. Valid values:
        # 
        # - **0**: Disabled.
        # 
        # - **1**: Enabled.
        self.status = status

    def validate(self):
        if self.rule_content:
            for v1 in self.rule_content:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_selection_flag is not None:
            result['AssetSelectionFlag'] = self.asset_selection_flag

        if self.bucket_list is not None:
            result['BucketList'] = self.bucket_list

        if self.description is not None:
            result['Description'] = self.description

        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        result['RuleContent'] = []
        if self.rule_content is not None:
            for k1 in self.rule_content:
                result['RuleContent'].append(k1.to_map() if k1 else None)

        if self.source is not None:
            result['Source'] = self.source

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSelectionFlag') is not None:
            self.asset_selection_flag = m.get('AssetSelectionFlag')

        if m.get('BucketList') is not None:
            self.bucket_list = m.get('BucketList')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        self.rule_content = []
        if m.get('RuleContent') is not None:
            for k1 in m.get('RuleContent'):
                temp_model = main_models.ListFileDetectCustomRuleResponseBodyDataRuleContent()
                self.rule_content.append(temp_model.from_map(k1))

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class ListFileDetectCustomRuleResponseBodyDataRuleContent(DaraModel):
    def __init__(
        self,
        item_type: str = None,
        item_value: str = None,
        operator: str = None,
    ):
        # The type of the matching item. Valid values:
        # 
        # - **MD5**: The MD5 hash of the file.
        # 
        # - **SHA256**: The SHA-256 hash of the file.
        # 
        # - **PATH**: The file path.
        self.item_type = item_type
        # The value of the matching item.
        self.item_value = item_value
        # The matching operator. Valid values:
        # 
        # - **str_equal**: Equal to.
        # 
        # - **str_not_equal**: Not equal to.
        # 
        # - **contains**: Contains.
        # 
        # - **not_contains**: Does not contain.
        # 
        # - **regex**: Regular expression match.
        self.operator = operator

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.item_type is not None:
            result['ItemType'] = self.item_type

        if self.item_value is not None:
            result['ItemValue'] = self.item_value

        if self.operator is not None:
            result['Operator'] = self.operator

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ItemType') is not None:
            self.item_type = m.get('ItemType')

        if m.get('ItemValue') is not None:
            self.item_value = m.get('ItemValue')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        return self

