# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_quickbi_public20220101 import models as main_models
from darabonba.model import DaraModel

class QueryUserCreditUsageResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        result: main_models.QueryUserCreditUsageResponseBodyResult = None,
        success: bool = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The actual result returned by the service.
        self.result = result
        # Indicates whether the request is successful. Valid values:
        # 
        # - true: The request is successful.
        # - false: The request fails.
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Result') is not None:
            temp_model = main_models.QueryUserCreditUsageResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QueryUserCreditUsageResponseBodyResult(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        page_num: int = None,
        page_size: int = None,
        records: List[main_models.QueryUserCreditUsageResponseBodyResultRecords] = None,
        total: int = None,
    ):
        # Indicates whether more pages exist.
        self.has_more = has_more
        # The current page number.
        self.page_num = page_num
        # The number of entries per page.
        self.page_size = page_size
        # The list of credit usage details for members on the current page.
        self.records = records
        # The total number of members that meet the filter conditions. If no valid credit cycle pool exists, 0 is returned.
        self.total = total

    def validate(self):
        if self.records:
            for v1 in self.records:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_more is not None:
            result['HasMore'] = self.has_more

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        result['Records'] = []
        if self.records is not None:
            for k1 in self.records:
                result['Records'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        self.records = []
        if m.get('Records') is not None:
            for k1 in m.get('Records'):
                temp_model = main_models.QueryUserCreditUsageResponseBodyResultRecords()
                self.records.append(temp_model.from_map(k1))

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class QueryUserCreditUsageResponseBodyResultRecords(DaraModel):
    def __init__(
        self,
        consume_progress: float = None,
        credit_limit: float = None,
        nick: str = None,
        remaining_credit: float = None,
        used_credit: float = None,
        user_id: str = None,
        yun_account: str = None,
    ):
        # The current consumption progress, represented as a decimal ratio without a cap. If a limit exists, the value is the used credit divided by the limit, rounded to four decimal places. If there is no limit, the value is null. If the account is locked, the value is 0.
        self.consume_progress = consume_progress
        # The current effective credit consumption limit for the user. Valid values:
        # 
        # - null: No limit.
        # - 0: Locked (consumption is prohibited).
        # - Greater than 0: The specific limit value.
        self.credit_limit = credit_limit
        # The username, which is the nickname of the organization member.
        self.nick = nick
        # The remaining available credit within the current usage cycle. If there is no limit, the value is null.
        self.remaining_credit = remaining_credit
        # The credit actually consumed within the current usage cycle.
        self.used_credit = used_credit
        # The Quick BI user ID.
        self.user_id = user_id
        # The user account name.
        self.yun_account = yun_account

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consume_progress is not None:
            result['ConsumeProgress'] = self.consume_progress

        if self.credit_limit is not None:
            result['CreditLimit'] = self.credit_limit

        if self.nick is not None:
            result['Nick'] = self.nick

        if self.remaining_credit is not None:
            result['RemainingCredit'] = self.remaining_credit

        if self.used_credit is not None:
            result['UsedCredit'] = self.used_credit

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.yun_account is not None:
            result['YunAccount'] = self.yun_account

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConsumeProgress') is not None:
            self.consume_progress = m.get('ConsumeProgress')

        if m.get('CreditLimit') is not None:
            self.credit_limit = m.get('CreditLimit')

        if m.get('Nick') is not None:
            self.nick = m.get('Nick')

        if m.get('RemainingCredit') is not None:
            self.remaining_credit = m.get('RemainingCredit')

        if m.get('UsedCredit') is not None:
            self.used_credit = m.get('UsedCredit')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('YunAccount') is not None:
            self.yun_account = m.get('YunAccount')

        return self

