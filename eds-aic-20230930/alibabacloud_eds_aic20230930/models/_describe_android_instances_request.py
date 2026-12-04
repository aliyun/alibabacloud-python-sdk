# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_aic20230930 import models as main_models
from darabonba.model import DaraModel

class DescribeAndroidInstancesRequest(DaraModel):
    def __init__(
        self,
        android_instance_ids: List[str] = None,
        android_instance_name: str = None,
        app_manage_policy_id: str = None,
        authorized_user_id: str = None,
        biz_region_id: str = None,
        charge_type: str = None,
        instance_group_id: str = None,
        instance_group_ids: List[str] = None,
        instance_group_name: str = None,
        instance_version: str = None,
        key_pair_id: str = None,
        max_results: int = None,
        next_token: str = None,
        node_id: str = None,
        node_name: str = None,
        office_site_ids: List[str] = None,
        private_ip_address: str = None,
        qos_rule_ids: List[str] = None,
        sale_mode: str = None,
        sort_key: str = None,
        sort_type: str = None,
        status: str = None,
        tag: List[main_models.DescribeAndroidInstancesRequestTag] = None,
        zone_id: str = None,
    ):
        # The list of instance IDs.
        self.android_instance_ids = android_instance_ids
        # The name of the instance.
        self.android_instance_name = android_instance_name
        # The ID of the application control rule.
        self.app_manage_policy_id = app_manage_policy_id
        # The ID of the user assigned to the instance, which is the Wuying convenience account ID.
        self.authorized_user_id = authorized_user_id
        # <props="china">The region ID. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/2807298.html) operation to query the list of regions where different versions of cloud phones (Instance Edition and Matrix Edition) are available for purchase.
        # 
        # <props="intl">The region ID. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/2807298.html) operation to query the list of regions where cloud phones are available for purchase.
        self.biz_region_id = biz_region_id
        # The billing method.
        self.charge_type = charge_type
        # The ID of the instance group.
        self.instance_group_id = instance_group_id
        # The list of instance group IDs.
        self.instance_group_ids = instance_group_ids
        # The name of the instance group.
        self.instance_group_name = instance_group_name
        # The instance version. Default value: basic, which queries Wuying cloud phone instances.
        self.instance_version = instance_version
        # The ID of the associated key pair.
        self.key_pair_id = key_pair_id
        # The maximum number of entries per page for paging. Valid values: 1 to 100. Default value: 100.
        self.max_results = max_results
        # The token that specifies the starting position of the query. If you leave this parameter empty, the query starts from the beginning.
        self.next_token = next_token
        # <props="china">The matrix ID.
        # <props="intl">This parameter is not publicly available.
        self.node_id = node_id
        # <props="china">The name of the matrix.
        # <props="intl">This parameter is not publicly available.
        self.node_name = node_name
        # The ID of the cloud phone network.
        self.office_site_ids = office_site_ids
        # The private IP address of the instance.
        self.private_ip_address = private_ip_address
        # The ID of the public network throttling rule group. This specifies the throttling rules for instances in the basic shared network.
        self.qos_rule_ids = qos_rule_ids
        # The sales mode.
        self.sale_mode = sale_mode
        # The sort key used when querying resources. This parameter must be used together with SortType. Valid values: CreationTime and ExpiredTime. A value of CreationTime sorts the results by creation time. A value of ExpiredTime sorts the results by expiration time. By default, the results are sorted in descending order of creation time.
        self.sort_key = sort_key
        # The sort order. Default value: DESC. Valid values:
        # - ASC: Ascending order.
        # - DESC: Descending order.
        self.sort_type = sort_type
        # The instance status.
        self.status = status
        # The tags of the resource.
        self.tag = tag
        # The zone ID. This parameter is optional. If you specify this parameter, only instances in the specified zone are returned. If you leave this parameter empty, instances are not filtered by zone.
        self.zone_id = zone_id

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.android_instance_ids is not None:
            result['AndroidInstanceIds'] = self.android_instance_ids

        if self.android_instance_name is not None:
            result['AndroidInstanceName'] = self.android_instance_name

        if self.app_manage_policy_id is not None:
            result['AppManagePolicyId'] = self.app_manage_policy_id

        if self.authorized_user_id is not None:
            result['AuthorizedUserId'] = self.authorized_user_id

        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.instance_group_id is not None:
            result['InstanceGroupId'] = self.instance_group_id

        if self.instance_group_ids is not None:
            result['InstanceGroupIds'] = self.instance_group_ids

        if self.instance_group_name is not None:
            result['InstanceGroupName'] = self.instance_group_name

        if self.instance_version is not None:
            result['InstanceVersion'] = self.instance_version

        if self.key_pair_id is not None:
            result['KeyPairId'] = self.key_pair_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.office_site_ids is not None:
            result['OfficeSiteIds'] = self.office_site_ids

        if self.private_ip_address is not None:
            result['PrivateIpAddress'] = self.private_ip_address

        if self.qos_rule_ids is not None:
            result['QosRuleIds'] = self.qos_rule_ids

        if self.sale_mode is not None:
            result['SaleMode'] = self.sale_mode

        if self.sort_key is not None:
            result['SortKey'] = self.sort_key

        if self.sort_type is not None:
            result['SortType'] = self.sort_type

        if self.status is not None:
            result['Status'] = self.status

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AndroidInstanceIds') is not None:
            self.android_instance_ids = m.get('AndroidInstanceIds')

        if m.get('AndroidInstanceName') is not None:
            self.android_instance_name = m.get('AndroidInstanceName')

        if m.get('AppManagePolicyId') is not None:
            self.app_manage_policy_id = m.get('AppManagePolicyId')

        if m.get('AuthorizedUserId') is not None:
            self.authorized_user_id = m.get('AuthorizedUserId')

        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('InstanceGroupId') is not None:
            self.instance_group_id = m.get('InstanceGroupId')

        if m.get('InstanceGroupIds') is not None:
            self.instance_group_ids = m.get('InstanceGroupIds')

        if m.get('InstanceGroupName') is not None:
            self.instance_group_name = m.get('InstanceGroupName')

        if m.get('InstanceVersion') is not None:
            self.instance_version = m.get('InstanceVersion')

        if m.get('KeyPairId') is not None:
            self.key_pair_id = m.get('KeyPairId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('OfficeSiteIds') is not None:
            self.office_site_ids = m.get('OfficeSiteIds')

        if m.get('PrivateIpAddress') is not None:
            self.private_ip_address = m.get('PrivateIpAddress')

        if m.get('QosRuleIds') is not None:
            self.qos_rule_ids = m.get('QosRuleIds')

        if m.get('SaleMode') is not None:
            self.sale_mode = m.get('SaleMode')

        if m.get('SortKey') is not None:
            self.sort_key = m.get('SortKey')

        if m.get('SortType') is not None:
            self.sort_type = m.get('SortType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeAndroidInstancesRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribeAndroidInstancesRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

