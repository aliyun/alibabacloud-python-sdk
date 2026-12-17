# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class IntelligenceListResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: List[main_models.IntelligenceListResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        next_token: str = None,
        page_info: main_models.IntelligenceListResponseBodyPageInfo = None,
        page_no: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The details of the access denial when the RAM user does not have the required permissions.
        self.access_denied_detail = access_denied_detail
        # The error code. Valid values:
        # - 200: OK.
        # - 1109: System error.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The message.
        self.message = message
        self.msg = msg
        # The cursor for the next page. An empty value indicates that all data has been read.
        self.next_token = next_token
        # The pagination information of the legacy API.
        self.page_info = page_info
        # The current page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total = total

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
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.msg is not None:
            result['Msg'] = self.msg

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.IntelligenceListResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageInfo') is not None:
            temp_model = main_models.IntelligenceListResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class IntelligenceListResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        page: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The current page number.
        self.page = page
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class IntelligenceListResponseBodyData(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        business_relation_type: int = None,
        customer_name: str = None,
        employee_account_name: str = None,
        follow_days: int = None,
        gmt_create: str = None,
        group_id: int = None,
        group_status: int = None,
        intelligence_count: int = None,
        intelligence_list: List[main_models.IntelligenceListResponseBodyDataIntelligenceList] = None,
        latest_intelligence_time: str = None,
        partner_pk: int = None,
        uid: int = None,
    ):
        # The Alibaba Cloud logon name of the customer that corresponds to the UID.
        self.account_name = account_name
        # The account relation type. Valid values:
        # - 1: Cloud relation.
        # - 2: MaaS relation.
        self.business_relation_type = business_relation_type
        # The customer name.
        self.customer_name = customer_name
        # The names of the employees following up. Multiple names are separated by commas.
        self.employee_account_name = employee_account_name
        # The follow-up duration in business days. This value is calculated only when GroupStatus is 2. Otherwise, the value is null.
        self.follow_days = follow_days
        # The time when the group was created.
        self.gmt_create = gmt_create
        # The group ID.
        self.group_id = group_id
        # The group status. Valid values:
        # - 1: Unprocessed.
        # - 2: Following up.
        # - 3: Not interested.
        # - 4: Interested.
        # - 5: Invalid.
        self.group_status = group_status
        # The number of intelligence items in the group.
        self.intelligence_count = intelligence_count
        # The intelligence details in the group.
        self.intelligence_list = intelligence_list
        # The time of the latest intelligence item. This field is used for sorting the list.
        self.latest_intelligence_time = latest_intelligence_time
        # The partner PK.
        self.partner_pk = partner_pk
        # The customer UID.
        self.uid = uid

    def validate(self):
        if self.intelligence_list:
            for v1 in self.intelligence_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.employee_account_name is not None:
            result['EmployeeAccountName'] = self.employee_account_name

        if self.follow_days is not None:
            result['FollowDays'] = self.follow_days

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.group_status is not None:
            result['GroupStatus'] = self.group_status

        if self.intelligence_count is not None:
            result['IntelligenceCount'] = self.intelligence_count

        result['IntelligenceList'] = []
        if self.intelligence_list is not None:
            for k1 in self.intelligence_list:
                result['IntelligenceList'].append(k1.to_map() if k1 else None)

        if self.latest_intelligence_time is not None:
            result['LatestIntelligenceTime'] = self.latest_intelligence_time

        if self.partner_pk is not None:
            result['PartnerPk'] = self.partner_pk

        if self.uid is not None:
            result['Uid'] = self.uid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('EmployeeAccountName') is not None:
            self.employee_account_name = m.get('EmployeeAccountName')

        if m.get('FollowDays') is not None:
            self.follow_days = m.get('FollowDays')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('GroupStatus') is not None:
            self.group_status = m.get('GroupStatus')

        if m.get('IntelligenceCount') is not None:
            self.intelligence_count = m.get('IntelligenceCount')

        self.intelligence_list = []
        if m.get('IntelligenceList') is not None:
            for k1 in m.get('IntelligenceList'):
                temp_model = main_models.IntelligenceListResponseBodyDataIntelligenceList()
                self.intelligence_list.append(temp_model.from_map(k1))

        if m.get('LatestIntelligenceTime') is not None:
            self.latest_intelligence_time = m.get('LatestIntelligenceTime')

        if m.get('PartnerPk') is not None:
            self.partner_pk = m.get('PartnerPk')

        if m.get('Uid') is not None:
            self.uid = m.get('Uid')

        return self

class IntelligenceListResponseBodyDataIntelligenceList(DaraModel):
    def __init__(
        self,
        business_relation_type: int = None,
        customer_name: str = None,
        gmt_create: str = None,
        id: int = None,
        intelligence_id: str = None,
        intelligence_name: str = None,
        intelligence_status: int = None,
        intelligence_type: int = None,
        recommend_reason: str = None,
        uid: int = None,
    ):
        # The account relation type. Valid values:
        # - 1: Cloud relation.
        # - 2: MaaS relation.
        self.business_relation_type = business_relation_type
        # The customer name.
        self.customer_name = customer_name
        # The creation time.
        self.gmt_create = gmt_create
        # The intelligence ID.
        self.id = id
        # The original intelligence ID in the intelligence system.
        self.intelligence_id = intelligence_id
        # The intelligence name.
        self.intelligence_name = intelligence_name
        # The intelligence status. Valid values:
        # - 1: Unprocessed.
        # - 2: Following up.
        # - 3: Not interested.
        # - 4: Interested.
        # - 5: Invalid.
        self.intelligence_status = intelligence_status
        # The intelligence type. Valid values:
        # - 1: Customer.
        self.intelligence_type = intelligence_type
        # The recommendation reason.
        self.recommend_reason = recommend_reason
        # The customer UID.
        self.uid = uid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.id is not None:
            result['Id'] = self.id

        if self.intelligence_id is not None:
            result['IntelligenceId'] = self.intelligence_id

        if self.intelligence_name is not None:
            result['IntelligenceName'] = self.intelligence_name

        if self.intelligence_status is not None:
            result['IntelligenceStatus'] = self.intelligence_status

        if self.intelligence_type is not None:
            result['IntelligenceType'] = self.intelligence_type

        if self.recommend_reason is not None:
            result['RecommendReason'] = self.recommend_reason

        if self.uid is not None:
            result['Uid'] = self.uid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IntelligenceId') is not None:
            self.intelligence_id = m.get('IntelligenceId')

        if m.get('IntelligenceName') is not None:
            self.intelligence_name = m.get('IntelligenceName')

        if m.get('IntelligenceStatus') is not None:
            self.intelligence_status = m.get('IntelligenceStatus')

        if m.get('IntelligenceType') is not None:
            self.intelligence_type = m.get('IntelligenceType')

        if m.get('RecommendReason') is not None:
            self.recommend_reason = m.get('RecommendReason')

        if m.get('Uid') is not None:
            self.uid = m.get('Uid')

        return self

