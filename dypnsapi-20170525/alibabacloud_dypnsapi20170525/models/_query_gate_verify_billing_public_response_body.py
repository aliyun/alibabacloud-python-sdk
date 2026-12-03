# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class QueryGateVerifyBillingPublicResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.QueryGateVerifyBillingPublicResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The status code. Valid values:
        # 
        # - OK: The request is successful.
        # 
        # - Other error codes: For more information, see [Server API response codes](https://help.aliyun.com/document_detail/85198.html).
        self.code = code
        # The billable quantity and amount for each solution code.
        self.data = data
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.QueryGateVerifyBillingPublicResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryGateVerifyBillingPublicResponseBodyData(DaraModel):
    def __init__(
        self,
        amount_sum: str = None,
        scene_billing_list: List[main_models.QueryGateVerifyBillingPublicResponseBodyDataSceneBillingList] = None,
    ):
        # The total billing amount for the solution. Unit: CNY.
        self.amount_sum = amount_sum
        # The list of billing details.
        self.scene_billing_list = scene_billing_list

    def validate(self):
        if self.scene_billing_list:
            for v1 in self.scene_billing_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.amount_sum is not None:
            result['AmountSum'] = self.amount_sum

        result['SceneBillingList'] = []
        if self.scene_billing_list is not None:
            for k1 in self.scene_billing_list:
                result['SceneBillingList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AmountSum') is not None:
            self.amount_sum = m.get('AmountSum')

        self.scene_billing_list = []
        if m.get('SceneBillingList') is not None:
            for k1 in m.get('SceneBillingList'):
                temp_model = main_models.QueryGateVerifyBillingPublicResponseBodyDataSceneBillingList()
                self.scene_billing_list.append(temp_model.from_map(k1))

        return self

class QueryGateVerifyBillingPublicResponseBodyDataSceneBillingList(DaraModel):
    def __init__(
        self,
        add: str = None,
        amount: str = None,
        app_name: str = None,
        item_name: str = None,
        scene_code: str = None,
        scene_name: str = None,
        single_price: str = None,
    ):
        # The billable quantity.
        self.add = add
        # The total billing amount for the solution. Unit: CNY.
        self.amount = amount
        # The app name.
        self.app_name = app_name
        # The authentication method.
        self.item_name = item_name
        # The solution code.
        self.scene_code = scene_code
        # The solution name.
        self.scene_name = scene_name
        # The unit price. Unit: CNY.
        self.single_price = single_price

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add is not None:
            result['Add'] = self.add

        if self.amount is not None:
            result['Amount'] = self.amount

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.item_name is not None:
            result['ItemName'] = self.item_name

        if self.scene_code is not None:
            result['SceneCode'] = self.scene_code

        if self.scene_name is not None:
            result['SceneName'] = self.scene_name

        if self.single_price is not None:
            result['SinglePrice'] = self.single_price

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Add') is not None:
            self.add = m.get('Add')

        if m.get('Amount') is not None:
            self.amount = m.get('Amount')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('ItemName') is not None:
            self.item_name = m.get('ItemName')

        if m.get('SceneCode') is not None:
            self.scene_code = m.get('SceneCode')

        if m.get('SceneName') is not None:
            self.scene_name = m.get('SceneName')

        if m.get('SinglePrice') is not None:
            self.single_price = m.get('SinglePrice')

        return self

