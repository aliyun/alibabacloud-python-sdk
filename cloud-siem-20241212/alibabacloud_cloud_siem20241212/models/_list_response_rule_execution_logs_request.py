# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListResponseRuleExecutionLogsRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        execution_mode: str = None,
        lang: str = None,
        match_result: str = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        response_rule_id: int = None,
        role_for: int = None,
        role_type: int = None,
        source_id: str = None,
        start_time: int = None,
    ):
        # The end time of the query, exclusive. Use a UNIX timestamp in milliseconds. The maximum query time span is 31 days.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The execution mode. If you do not specify this parameter, all modes are queried. Valid values:
        # 
        # - **EXECUTE**: Formal execution.
        # - **WATCH**: Records only the evaluation results without executing actions.
        self.execution_mode = execution_mode
        # The language of the response message. Valid values:
        # 
        # - **zh**: Chinese (default).
        # - **en**: English.
        self.lang = lang
        # The match result. If you do not specify this parameter, all results are queried. Valid values:
        # 
        # - **MATCHED**: Matched.
        # - **NOT_MATCHED**: Not matched.
        # - **UNKNOWN**: Unknown.
        # - **ERROR**: Evaluation error.
        self.match_result = match_result
        # A compatibility field. You do not need to specify this parameter. The number of entries per page is specified by PageSize.
        self.max_results = max_results
        # A compatibility field. You do not need to specify this parameter. Use PageNumber to specify the page number.
        self.next_token = next_token
        # The page number. Valid values: 1 to 100. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Valid values: 1 to 50. Default value: 20.
        self.page_size = page_size
        # The region where the data management center is located. Valid values:
        # 
        # - **cn-hangzhou**: Assets in the Chinese mainland and Hong Kong (China).
        # - **ap-southeast-1**: Assets outside China.
        self.region_id = region_id
        # The ID of the automatic response rule.
        # 
        # This parameter is required.
        self.response_rule_id = response_rule_id
        # The ID of the member accounts specified when an administrator views member data.
        self.role_for = role_for
        # The view type. Valid values:
        # 
        # - **0**: The current Alibaba Cloud account.
        # - **1**: All accounts in the enterprise.
        self.role_type = role_type
        # The alert ID or event ID. The maximum length is 256 characters.
        self.source_id = source_id
        # The start time of the query, inclusive. Use a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.execution_mode is not None:
            result['ExecutionMode'] = self.execution_mode

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.match_result is not None:
            result['MatchResult'] = self.match_result

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.response_rule_id is not None:
            result['ResponseRuleId'] = self.response_rule_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        if self.role_type is not None:
            result['RoleType'] = self.role_type

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ExecutionMode') is not None:
            self.execution_mode = m.get('ExecutionMode')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('MatchResult') is not None:
            self.match_result = m.get('MatchResult')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResponseRuleId') is not None:
            self.response_rule_id = m.get('ResponseRuleId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        if m.get('RoleType') is not None:
            self.role_type = m.get('RoleType')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

