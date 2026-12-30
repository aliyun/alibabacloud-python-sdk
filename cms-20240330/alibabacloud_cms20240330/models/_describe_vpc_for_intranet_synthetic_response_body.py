# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class DescribeVpcForIntranetSyntheticResponseBody(DaraModel):
    def __init__(
        self,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
        vpcs: List[main_models.DescribeVpcForIntranetSyntheticResponseBodyVpcs] = None,
    ):
        # The description of the processing result for this request.
        self.message = message
        # The page number of the current query result. When queryAll is set to true, the page number of the merged result is 1.
        self.page_number = page_number
        # The page size of the current query result. When queryAll is set to true, this value indicates the number of VPCs returned in the merged result.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request was processed successfully. Valid values:
        # - true: The request was processed successfully.
        # - false: The request failed.
        self.success = success
        # The total number of VPCs that meet the query conditions. When queryAll is set to true, this value indicates the number of VPCs returned in the merged result.
        self.total_count = total_count
        # The list of virtual private clouds (VPCs) returned by the query. Each item includes the VPC ID and name.
        self.vpcs = vpcs

    def validate(self):
        if self.vpcs:
            for v1 in self.vpcs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['message'] = self.message

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        result['vpcs'] = []
        if self.vpcs is not None:
            for k1 in self.vpcs:
                result['vpcs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        self.vpcs = []
        if m.get('vpcs') is not None:
            for k1 in m.get('vpcs'):
                temp_model = main_models.DescribeVpcForIntranetSyntheticResponseBodyVpcs()
                self.vpcs.append(temp_model.from_map(k1))

        return self

class DescribeVpcForIntranetSyntheticResponseBodyVpcs(DaraModel):
    def __init__(
        self,
        vpc_id: str = None,
        vpc_name: str = None,
    ):
        # The ID of the returned virtual private cloud (VPC).
        self.vpc_id = vpc_id
        # The name of the returned virtual private cloud (VPC).
        self.vpc_name = vpc_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        if self.vpc_name is not None:
            result['vpcName'] = self.vpc_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        if m.get('vpcName') is not None:
            self.vpc_name = m.get('vpcName')

        return self

