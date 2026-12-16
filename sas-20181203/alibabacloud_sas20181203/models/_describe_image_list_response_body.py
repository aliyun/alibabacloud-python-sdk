# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeImageListResponseBody(DaraModel):
    def __init__(
        self,
        image_list: List[main_models.DescribeImageListResponseBodyImageList] = None,
        page_info: main_models.DescribeImageListResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The list of image assets. Each item represents an image record.
        self.image_list = image_list
        # The pagination information.
        self.page_info = page_info
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.image_list:
            for v1 in self.image_list:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ImageList'] = []
        if self.image_list is not None:
            for k1 in self.image_list:
                result['ImageList'].append(k1.to_map() if k1 else None)

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.image_list = []
        if m.get('ImageList') is not None:
            for k1 in m.get('ImageList'):
                temp_model = main_models.DescribeImageListResponseBodyImageList()
                self.image_list.append(temp_model.from_map(k1))

        if m.get('PageInfo') is not None:
            temp_model = main_models.DescribeImageListResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeImageListResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of images returned on the current page.
        self.count = count
        # The page number of the current page. Pages start from 1.
        self.current_page = current_page
        # The number of entries returned per page. Default value: 20.
        self.page_size = page_size
        # The total number of images that meet the query conditions.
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

class DescribeImageListResponseBodyImageList(DaraModel):
    def __init__(
        self,
        alarm_count: int = None,
        alarm_status: str = None,
        digest: str = None,
        endpoints: str = None,
        image_create: int = None,
        image_id: str = None,
        image_size: int = None,
        image_update: int = None,
        instance_id: str = None,
        region_id: str = None,
        repo_name: str = None,
        repo_namespace: str = None,
        repo_type: str = None,
        risk_status: str = None,
        status: str = None,
        tag: str = None,
        uuid: str = None,
        vul_count: int = None,
        vul_status: str = None,
    ):
        # The number of alerts for the image.
        self.alarm_count = alarm_count
        # The alert status of the image. Valid values:
        # - **YES**: Alerts exist.
        # - **NO**: No alerts exist.
        self.alarm_status = alarm_status
        # The SHA-256 value of the image digest.
        self.digest = digest
        # The network access endpoint information of the Container Registry Enterprise Edition instance. This parameter is empty for instances other than Container Registry Enterprise Edition.
        self.endpoints = endpoints
        # The time when the image was created. The value is a UNIX timestamp in milliseconds.
        self.image_create = image_create
        # The ID of the image returned by the image repository service. If the ID cannot be obtained, the value is unknown.
        self.image_id = image_id
        # The size of the image. The value is the original size returned by the image repository service without unit conversion. If the size cannot be obtained, the value is 0.
        self.image_size = image_size
        # The time when the image was updated. The value is a UNIX timestamp in milliseconds.
        self.image_update = image_update
        # Instance ID of the instance to which the image belongs. For Container Registry, this is instance ID of the Container Registry Enterprise Edition or Default Edition instance. For third-party registries, this is instance ID of the configuration record for the third-party private image repository.
        self.instance_id = instance_id
        # The region ID of the image instance.
        self.region_id = region_id
        # The name of the image repository.
        self.repo_name = repo_name
        # The namespace of the image repository.
        self.repo_namespace = repo_namespace
        # The type of the image repository. Valid values:
        # - **PRIVATE**: Private repository.
        # - **PUBLIC**: Public repository.
        self.repo_type = repo_type
        # The risk status of the image. Valid values:
        # - **YES**: Risks exist.
        # - **NO**: No risks exist.
        self.risk_status = risk_status
        # The status of the image returned by the image repository service, such as NORMAL.
        self.status = status
        # The tag of the image.
        self.tag = tag
        # The unique identifier of the image. The value is a 32-character hexadecimal string generated by using the MD5 algorithm to hash the regionId, instanceId, repoId, tag, and digest parameters.
        self.uuid = uuid
        # The number of vulnerabilities in the image.
        self.vul_count = vul_count
        # The vulnerability status of the image. Valid values:
        # - **YES**: Vulnerabilities exist.
        # - **NO**: No vulnerabilities exist.
        self.vul_status = vul_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alarm_count is not None:
            result['AlarmCount'] = self.alarm_count

        if self.alarm_status is not None:
            result['AlarmStatus'] = self.alarm_status

        if self.digest is not None:
            result['Digest'] = self.digest

        if self.endpoints is not None:
            result['Endpoints'] = self.endpoints

        if self.image_create is not None:
            result['ImageCreate'] = self.image_create

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_size is not None:
            result['ImageSize'] = self.image_size

        if self.image_update is not None:
            result['ImageUpdate'] = self.image_update

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.repo_name is not None:
            result['RepoName'] = self.repo_name

        if self.repo_namespace is not None:
            result['RepoNamespace'] = self.repo_namespace

        if self.repo_type is not None:
            result['RepoType'] = self.repo_type

        if self.risk_status is not None:
            result['RiskStatus'] = self.risk_status

        if self.status is not None:
            result['Status'] = self.status

        if self.tag is not None:
            result['Tag'] = self.tag

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.vul_count is not None:
            result['VulCount'] = self.vul_count

        if self.vul_status is not None:
            result['VulStatus'] = self.vul_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlarmCount') is not None:
            self.alarm_count = m.get('AlarmCount')

        if m.get('AlarmStatus') is not None:
            self.alarm_status = m.get('AlarmStatus')

        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('Endpoints') is not None:
            self.endpoints = m.get('Endpoints')

        if m.get('ImageCreate') is not None:
            self.image_create = m.get('ImageCreate')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageSize') is not None:
            self.image_size = m.get('ImageSize')

        if m.get('ImageUpdate') is not None:
            self.image_update = m.get('ImageUpdate')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RepoName') is not None:
            self.repo_name = m.get('RepoName')

        if m.get('RepoNamespace') is not None:
            self.repo_namespace = m.get('RepoNamespace')

        if m.get('RepoType') is not None:
            self.repo_type = m.get('RepoType')

        if m.get('RiskStatus') is not None:
            self.risk_status = m.get('RiskStatus')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('VulCount') is not None:
            self.vul_count = m.get('VulCount')

        if m.get('VulStatus') is not None:
            self.vul_status = m.get('VulStatus')

        return self

