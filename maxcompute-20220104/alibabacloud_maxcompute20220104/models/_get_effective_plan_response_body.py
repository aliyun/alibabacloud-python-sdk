# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any, List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetEffectivePlanResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetEffectivePlanResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The information about the currently active quota plan.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code.
        self.http_code = http_code
        # The request ID, which can be used to locate server-side call logs.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetEffectivePlanResponseBodyData(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        name: str = None,
        quota: main_models.GetEffectivePlanResponseBodyDataQuota = None,
    ):
        # The time when the plan was created, in the yyyy-MM-dd HH:mm:ss format.
        self.create_time = create_time
        # The name of the currently active quota plan.
        self.name = name
        # The quota groups and their configurations in the quota plan.
        self.quota = quota

    def validate(self):
        if self.quota:
            self.quota.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.name is not None:
            result['name'] = self.name

        if self.quota is not None:
            result['quota'] = self.quota.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('quota') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyDataQuota()
            self.quota = temp_model.from_map(m.get('quota'))

        return self

class GetEffectivePlanResponseBodyDataQuota(DaraModel):
    def __init__(
        self,
        billing_policy: main_models.GetEffectivePlanResponseBodyDataQuotaBillingPolicy = None,
        cluster: str = None,
        create_time: int = None,
        creator_id: str = None,
        group_name: str = None,
        id: str = None,
        name: str = None,
        nick_name: str = None,
        parameter: Any = None,
        parent_id: str = None,
        region_id: str = None,
        sale_tag: main_models.GetEffectivePlanResponseBodyDataQuotaSaleTag = None,
        schedule_info: main_models.GetEffectivePlanResponseBodyDataQuotaScheduleInfo = None,
        status: str = None,
        sub_quota_info_list: List[main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoList] = None,
        tag: str = None,
        tenant_id: str = None,
        type: str = None,
        version: str = None,
    ):
        # The billing configuration of the quota.
        self.billing_policy = billing_policy
        # The name of the compute cluster to which the quota belongs.
        self.cluster = cluster
        # The UNIX timestamp when the quota was created, in milliseconds.
        self.create_time = create_time
        # The ID of the user who created the quota.
        self.creator_id = creator_id
        # The name of the resource group to which the quota belongs.
        self.group_name = group_name
        # The quota identifier.
        self.id = id
        # The quota name in the quota configuration.
        self.name = name
        # The display name of the quota.
        self.nick_name = nick_name
        # The extended configuration, which depends on the quota type.
        self.parameter = parameter
        # The ID of the parent quota to which the quota belongs.
        self.parent_id = parent_id
        # The ID of the region where the quota resides.
        self.region_id = region_id
        # The sales tag information associated with the purchased resources.
        self.sale_tag = sale_tag
        # The scheduling status of the quota plan, including the current plan and the next plan.
        self.schedule_info = schedule_info
        # The quota status. ON indicates that the quota is enabled, and OFF indicates that the quota is disabled.
        self.status = status
        # The configurations of each sub-quota in the quota group.
        self.sub_quota_info_list = sub_quota_info_list
        # The quota preference tag of the scheduler.
        self.tag = tag
        # The ID of the MaxCompute tenant to which the quota belongs.
        self.tenant_id = tenant_id
        # The compute resource system type corresponding to the quota.
        self.type = type
        # The configuration version of the quota.
        self.version = version

    def validate(self):
        if self.billing_policy:
            self.billing_policy.validate()
        if self.sale_tag:
            self.sale_tag.validate()
        if self.schedule_info:
            self.schedule_info.validate()
        if self.sub_quota_info_list:
            for v1 in self.sub_quota_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_policy is not None:
            result['billingPolicy'] = self.billing_policy.to_map()

        if self.cluster is not None:
            result['cluster'] = self.cluster

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.creator_id is not None:
            result['creatorId'] = self.creator_id

        if self.group_name is not None:
            result['groupName'] = self.group_name

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.nick_name is not None:
            result['nickName'] = self.nick_name

        if self.parameter is not None:
            result['parameter'] = self.parameter

        if self.parent_id is not None:
            result['parentId'] = self.parent_id

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.sale_tag is not None:
            result['saleTag'] = self.sale_tag.to_map()

        if self.schedule_info is not None:
            result['scheduleInfo'] = self.schedule_info.to_map()

        if self.status is not None:
            result['status'] = self.status

        result['subQuotaInfoList'] = []
        if self.sub_quota_info_list is not None:
            for k1 in self.sub_quota_info_list:
                result['subQuotaInfoList'].append(k1.to_map() if k1 else None)

        if self.tag is not None:
            result['tag'] = self.tag

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.type is not None:
            result['type'] = self.type

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('billingPolicy') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyDataQuotaBillingPolicy()
            self.billing_policy = temp_model.from_map(m.get('billingPolicy'))

        if m.get('cluster') is not None:
            self.cluster = m.get('cluster')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('creatorId') is not None:
            self.creator_id = m.get('creatorId')

        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nickName') is not None:
            self.nick_name = m.get('nickName')

        if m.get('parameter') is not None:
            self.parameter = m.get('parameter')

        if m.get('parentId') is not None:
            self.parent_id = m.get('parentId')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('saleTag') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyDataQuotaSaleTag()
            self.sale_tag = temp_model.from_map(m.get('saleTag'))

        if m.get('scheduleInfo') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyDataQuotaScheduleInfo()
            self.schedule_info = temp_model.from_map(m.get('scheduleInfo'))

        if m.get('status') is not None:
            self.status = m.get('status')

        self.sub_quota_info_list = []
        if m.get('subQuotaInfoList') is not None:
            for k1 in m.get('subQuotaInfoList'):
                temp_model = main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoList()
                self.sub_quota_info_list.append(temp_model.from_map(k1))

        if m.get('tag') is not None:
            self.tag = m.get('tag')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoList(DaraModel):
    def __init__(
        self,
        billing_policy: main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListBillingPolicy = None,
        cluster: str = None,
        create_time: int = None,
        creator_id: str = None,
        group_name: str = None,
        id: str = None,
        name: str = None,
        nick_name: str = None,
        parameter: Any = None,
        parent_id: str = None,
        region_id: str = None,
        sale_tag: main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListSaleTag = None,
        schedule_info: main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListScheduleInfo = None,
        status: str = None,
        tag: str = None,
        tenant_id: str = None,
        type: str = None,
        version: str = None,
    ):
        # The billing configuration of the quota.
        self.billing_policy = billing_policy
        # The name of the compute cluster to which the quota belongs.
        self.cluster = cluster
        # The UNIX timestamp when the quota was created, in milliseconds.
        self.create_time = create_time
        # The ID of the user who created the quota.
        self.creator_id = creator_id
        # The name of the resource group to which the quota belongs.
        self.group_name = group_name
        # The quota identifier.
        self.id = id
        # The quota name in the quota configuration.
        self.name = name
        # The display name of the quota.
        self.nick_name = nick_name
        # The extended configuration, which depends on the quota type.
        self.parameter = parameter
        # The ID of the parent quota to which the quota belongs.
        self.parent_id = parent_id
        # The ID of the region where the quota resides.
        self.region_id = region_id
        # The sales tag information associated with the purchased resources.
        self.sale_tag = sale_tag
        # The scheduling status of the quota plan, including the current plan and the next plan.
        self.schedule_info = schedule_info
        # The quota status. ON indicates that the quota is enabled, and OFF indicates that the quota is disabled.
        self.status = status
        # The quota preference tag of the scheduler.
        self.tag = tag
        # The ID of the MaxCompute tenant to which the quota belongs.
        self.tenant_id = tenant_id
        # The compute resource system type corresponding to the quota.
        self.type = type
        # The configuration version of the quota.
        self.version = version

    def validate(self):
        if self.billing_policy:
            self.billing_policy.validate()
        if self.sale_tag:
            self.sale_tag.validate()
        if self.schedule_info:
            self.schedule_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_policy is not None:
            result['billingPolicy'] = self.billing_policy.to_map()

        if self.cluster is not None:
            result['cluster'] = self.cluster

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.creator_id is not None:
            result['creatorId'] = self.creator_id

        if self.group_name is not None:
            result['groupName'] = self.group_name

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.nick_name is not None:
            result['nickName'] = self.nick_name

        if self.parameter is not None:
            result['parameter'] = self.parameter

        if self.parent_id is not None:
            result['parentId'] = self.parent_id

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.sale_tag is not None:
            result['saleTag'] = self.sale_tag.to_map()

        if self.schedule_info is not None:
            result['scheduleInfo'] = self.schedule_info.to_map()

        if self.status is not None:
            result['status'] = self.status

        if self.tag is not None:
            result['tag'] = self.tag

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.type is not None:
            result['type'] = self.type

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('billingPolicy') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListBillingPolicy()
            self.billing_policy = temp_model.from_map(m.get('billingPolicy'))

        if m.get('cluster') is not None:
            self.cluster = m.get('cluster')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('creatorId') is not None:
            self.creator_id = m.get('creatorId')

        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nickName') is not None:
            self.nick_name = m.get('nickName')

        if m.get('parameter') is not None:
            self.parameter = m.get('parameter')

        if m.get('parentId') is not None:
            self.parent_id = m.get('parentId')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('saleTag') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListSaleTag()
            self.sale_tag = temp_model.from_map(m.get('saleTag'))

        if m.get('scheduleInfo') is not None:
            temp_model = main_models.GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListScheduleInfo()
            self.schedule_info = temp_model.from_map(m.get('scheduleInfo'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tag') is not None:
            self.tag = m.get('tag')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListScheduleInfo(DaraModel):
    def __init__(
        self,
        curr_plan: str = None,
        curr_time: str = None,
        next_plan: str = None,
        next_time: str = None,
        once_plan: str = None,
        once_time: str = None,
        operator_name: str = None,
        timezone: str = None,
    ):
        # The name of the quota plan that is currently in effect based on the scheduling rule.
        self.curr_plan = curr_plan
        # The effective time of the current scheduling plan, in the 24-hour HH:mm:ss format.
        self.curr_time = curr_time
        # The name of the quota plan that will take effect in the next scheduling.
        self.next_plan = next_plan
        # The effective time of the next scheduling plan, in the 24-hour HH:mm:ss format.
        self.next_time = next_time
        # The name of the quota plan that is manually triggered to take effect.
        self.once_plan = once_plan
        # The time when the quota plan is manually triggered to take effect, in the 24-hour HH:mm:ss format.
        self.once_time = once_time
        # The name of the operator who manually triggers the quota plan to take effect.
        self.operator_name = operator_name
        # The time zone identifier used for the scheduling time.
        self.timezone = timezone

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.curr_plan is not None:
            result['currPlan'] = self.curr_plan

        if self.curr_time is not None:
            result['currTime'] = self.curr_time

        if self.next_plan is not None:
            result['nextPlan'] = self.next_plan

        if self.next_time is not None:
            result['nextTime'] = self.next_time

        if self.once_plan is not None:
            result['oncePlan'] = self.once_plan

        if self.once_time is not None:
            result['onceTime'] = self.once_time

        if self.operator_name is not None:
            result['operatorName'] = self.operator_name

        if self.timezone is not None:
            result['timezone'] = self.timezone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currPlan') is not None:
            self.curr_plan = m.get('currPlan')

        if m.get('currTime') is not None:
            self.curr_time = m.get('currTime')

        if m.get('nextPlan') is not None:
            self.next_plan = m.get('nextPlan')

        if m.get('nextTime') is not None:
            self.next_time = m.get('nextTime')

        if m.get('oncePlan') is not None:
            self.once_plan = m.get('oncePlan')

        if m.get('onceTime') is not None:
            self.once_time = m.get('onceTime')

        if m.get('operatorName') is not None:
            self.operator_name = m.get('operatorName')

        if m.get('timezone') is not None:
            self.timezone = m.get('timezone')

        return self

class GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListSaleTag(DaraModel):
    def __init__(
        self,
        resource_ids: List[str] = None,
        resource_type: str = None,
    ):
        # The list of IDs of the associated purchased resources.
        self.resource_ids = resource_ids
        # The type of the purchased resource.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_ids is not None:
            result['resourceIds'] = self.resource_ids

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resourceIds') is not None:
            self.resource_ids = m.get('resourceIds')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        return self

class GetEffectivePlanResponseBodyDataQuotaSubQuotaInfoListBillingPolicy(DaraModel):
    def __init__(
        self,
        billing_method: str = None,
        instance_id: str = None,
        odps_spec_code: str = None,
        order_id: str = None,
    ):
        # The billable methods of the quota. A value of PAYASYOUGO indicates the pay-as-you-go billing method.
        self.billing_method = billing_method
        # The ID of the associated billing instance.
        self.instance_id = instance_id
        # The specification code of the MaxCompute order.
        self.odps_spec_code = odps_spec_code
        # The ID of the associated order.
        self.order_id = order_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_method is not None:
            result['billingMethod'] = self.billing_method

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.odps_spec_code is not None:
            result['odpsSpecCode'] = self.odps_spec_code

        if self.order_id is not None:
            result['orderId'] = self.order_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('billingMethod') is not None:
            self.billing_method = m.get('billingMethod')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('odpsSpecCode') is not None:
            self.odps_spec_code = m.get('odpsSpecCode')

        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')

        return self

class GetEffectivePlanResponseBodyDataQuotaScheduleInfo(DaraModel):
    def __init__(
        self,
        curr_plan: str = None,
        curr_time: str = None,
        next_plan: str = None,
        next_time: str = None,
        once_plan: str = None,
        once_time: str = None,
        operator_name: str = None,
        timezone: str = None,
    ):
        # The name of the quota plan that is currently in effect based on the scheduling rule.
        self.curr_plan = curr_plan
        # The effective time of the current scheduling plan, in the 24-hour HH:mm:ss format.
        self.curr_time = curr_time
        # The name of the quota plan that will take effect in the next scheduling.
        self.next_plan = next_plan
        # The effective time of the next scheduling plan, in the 24-hour HH:mm:ss format.
        self.next_time = next_time
        # The name of the quota plan that is manually triggered to take effect.
        self.once_plan = once_plan
        # The time when the quota plan is manually triggered to take effect, in the 24-hour HH:mm:ss format.
        self.once_time = once_time
        # The name of the operator who manually triggers the quota plan to take effect.
        self.operator_name = operator_name
        # The time zone identifier used for the scheduling time.
        self.timezone = timezone

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.curr_plan is not None:
            result['currPlan'] = self.curr_plan

        if self.curr_time is not None:
            result['currTime'] = self.curr_time

        if self.next_plan is not None:
            result['nextPlan'] = self.next_plan

        if self.next_time is not None:
            result['nextTime'] = self.next_time

        if self.once_plan is not None:
            result['oncePlan'] = self.once_plan

        if self.once_time is not None:
            result['onceTime'] = self.once_time

        if self.operator_name is not None:
            result['operatorName'] = self.operator_name

        if self.timezone is not None:
            result['timezone'] = self.timezone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currPlan') is not None:
            self.curr_plan = m.get('currPlan')

        if m.get('currTime') is not None:
            self.curr_time = m.get('currTime')

        if m.get('nextPlan') is not None:
            self.next_plan = m.get('nextPlan')

        if m.get('nextTime') is not None:
            self.next_time = m.get('nextTime')

        if m.get('oncePlan') is not None:
            self.once_plan = m.get('oncePlan')

        if m.get('onceTime') is not None:
            self.once_time = m.get('onceTime')

        if m.get('operatorName') is not None:
            self.operator_name = m.get('operatorName')

        if m.get('timezone') is not None:
            self.timezone = m.get('timezone')

        return self

class GetEffectivePlanResponseBodyDataQuotaSaleTag(DaraModel):
    def __init__(
        self,
        resource_ids: List[str] = None,
        resource_type: str = None,
    ):
        # The list of IDs of the associated purchased resources.
        self.resource_ids = resource_ids
        # The type of the purchased resource.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_ids is not None:
            result['resourceIds'] = self.resource_ids

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resourceIds') is not None:
            self.resource_ids = m.get('resourceIds')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        return self

class GetEffectivePlanResponseBodyDataQuotaBillingPolicy(DaraModel):
    def __init__(
        self,
        billing_method: str = None,
        instance_id: str = None,
        odps_spec_code: str = None,
        order_id: str = None,
    ):
        # The billable methods of the quota. A value of PAYASYOUGO indicates the pay-as-you-go billing method.
        self.billing_method = billing_method
        # The ID of the associated billing instance.
        self.instance_id = instance_id
        # The specification code of the MaxCompute order.
        self.odps_spec_code = odps_spec_code
        # The ID of the associated order.
        self.order_id = order_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_method is not None:
            result['billingMethod'] = self.billing_method

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.odps_spec_code is not None:
            result['odpsSpecCode'] = self.odps_spec_code

        if self.order_id is not None:
            result['orderId'] = self.order_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('billingMethod') is not None:
            self.billing_method = m.get('billingMethod')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('odpsSpecCode') is not None:
            self.odps_spec_code = m.get('odpsSpecCode')

        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')

        return self

