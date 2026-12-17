# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class IntelligenceDetailResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.IntelligenceDetailResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        request_id: str = None,
    ):
        # The details of the access denial when the RAM user lacks the required permissions.
        self.access_denied_detail = access_denied_detail
        # The status code.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The message.
        self.message = message
        # The message.
        self.msg = msg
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
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.msg is not None:
            result['Msg'] = self.msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.IntelligenceDetailResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class IntelligenceDetailResponseBodyData(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        business_relation_type: int = None,
        customer_name: str = None,
        employee_account_name: str = None,
        feedback_info: str = None,
        feedback_operator: str = None,
        feedback_status: str = None,
        feedback_time: str = None,
        follow_days: int = None,
        gmt_create: str = None,
        group_id: int = None,
        group_status: int = None,
        intelligence_count: int = None,
        latest_intelligence_time: str = None,
        opportunity_id: str = None,
        opportunity_name: str = None,
        partner_pk: int = None,
        uid: int = None,
    ):
        # The Alibaba Cloud logon name of the customer that corresponds to the UID.
        self.account_name = account_name
        # The account association type. Valid values: 1: Cloud association. 2: MaaS association.
        self.business_relation_type = business_relation_type
        # The name of the customer.
        self.customer_name = customer_name
        # The names of the employees following up. Multiple names are separated by commas.
        self.employee_account_name = employee_account_name
        # The latest feedback information.
        self.feedback_info = feedback_info
        # The operator who provided the most recent feedback.
        self.feedback_operator = feedback_operator
        # The feedback status.
        self.feedback_status = feedback_status
        # The time of the first feedback.
        self.feedback_time = feedback_time
        # The follow-up duration in working days. This value is calculated only when GroupStatus is 2. Otherwise, the value is null.
        self.follow_days = follow_days
        # The creation time of the group.
        self.gmt_create = gmt_create
        # The ID of the group.
        self.group_id = group_id
        # The group status. Valid values: 1: Unprocessed. 2: Following up. 3: Not interested. 4: Interested. 5: Invalidated.
        self.group_status = group_status
        # The number of intelligence items in the group.
        self.intelligence_count = intelligence_count
        # The time of the latest intelligence. This field is used for sorting the list.
        self.latest_intelligence_time = latest_intelligence_time
        # The ID of the opportunity associated with the feedback.
        self.opportunity_id = opportunity_id
        # The name of the opportunity associated with the feedback.
        self.opportunity_name = opportunity_name
        # The partner PK.
        self.partner_pk = partner_pk
        # The customer UID.
        self.uid = uid

    def validate(self):
        pass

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

        if self.feedback_info is not None:
            result['FeedbackInfo'] = self.feedback_info

        if self.feedback_operator is not None:
            result['FeedbackOperator'] = self.feedback_operator

        if self.feedback_status is not None:
            result['FeedbackStatus'] = self.feedback_status

        if self.feedback_time is not None:
            result['FeedbackTime'] = self.feedback_time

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

        if self.latest_intelligence_time is not None:
            result['LatestIntelligenceTime'] = self.latest_intelligence_time

        if self.opportunity_id is not None:
            result['OpportunityId'] = self.opportunity_id

        if self.opportunity_name is not None:
            result['OpportunityName'] = self.opportunity_name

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

        if m.get('FeedbackInfo') is not None:
            self.feedback_info = m.get('FeedbackInfo')

        if m.get('FeedbackOperator') is not None:
            self.feedback_operator = m.get('FeedbackOperator')

        if m.get('FeedbackStatus') is not None:
            self.feedback_status = m.get('FeedbackStatus')

        if m.get('FeedbackTime') is not None:
            self.feedback_time = m.get('FeedbackTime')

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

        if m.get('LatestIntelligenceTime') is not None:
            self.latest_intelligence_time = m.get('LatestIntelligenceTime')

        if m.get('OpportunityId') is not None:
            self.opportunity_id = m.get('OpportunityId')

        if m.get('OpportunityName') is not None:
            self.opportunity_name = m.get('OpportunityName')

        if m.get('PartnerPk') is not None:
            self.partner_pk = m.get('PartnerPk')

        if m.get('Uid') is not None:
            self.uid = m.get('Uid')

        return self

