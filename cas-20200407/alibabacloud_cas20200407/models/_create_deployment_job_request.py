# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDeploymentJobRequest(DaraModel):
    def __init__(
        self,
        cert_ids: str = None,
        contact_ids: str = None,
        job_type: str = None,
        name: str = None,
        resource_ids: str = None,
        schedule_time: int = None,
    ):
        # The certificate IDs. Separate multiple IDs with commas (,). The ID is the **CertificateId** returned by [ListUserCertificateOrder](https://help.aliyun.com/document_detail/455804.html).
        # 
        # This parameter is required.
        self.cert_ids = cert_ids
        # The contact IDs. Separate multiple IDs with commas (,). The ID is the primary key **Id** returned by [ListContact](https://help.aliyun.com/document_detail/2712221.html).
        # 
        # This parameter is required.
        self.contact_ids = contact_ids
        # The type of the task.
        # 
        # This parameter is required.
        self.job_type = job_type
        # The name of the deployment task.
        # 
        # This parameter is required.
        self.name = name
        # The IDs of the cloud service resources. Separate multiple IDs with commas (,). The ID is the primary key **Id** returned by [ListCloudResources](https://help.aliyun.com/document_detail/2712230.html).
        # 
        # [ListCloudResources](https://help.aliyun.com/document_detail/2712230.html) returns the existing cloud infrastructure resources (such as SLB, ALB, CDN, WAF, and DCDN instances) under your account. Certificate Management Service does not provide operations to create these resources. You must create the resources by using the API operations (such as CreateLoadBalancer) or the console of the corresponding cloud service before you can query them by calling [ListCloudResources](https://help.aliyun.com/document_detail/2712230.html) and use them in this operation.
        # 
        # This parameter is required.
        self.resource_ids = resource_ids
        # The time when the task is scheduled to start. The value is a UNIX timestamp. If you do not specify this parameter, the deployment is immediately executed when the task enters the pending execution state.
        self.schedule_time = schedule_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cert_ids is not None:
            result['CertIds'] = self.cert_ids

        if self.contact_ids is not None:
            result['ContactIds'] = self.contact_ids

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.name is not None:
            result['Name'] = self.name

        if self.resource_ids is not None:
            result['ResourceIds'] = self.resource_ids

        if self.schedule_time is not None:
            result['ScheduleTime'] = self.schedule_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertIds') is not None:
            self.cert_ids = m.get('CertIds')

        if m.get('ContactIds') is not None:
            self.contact_ids = m.get('ContactIds')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ResourceIds') is not None:
            self.resource_ids = m.get('ResourceIds')

        if m.get('ScheduleTime') is not None:
            self.schedule_time = m.get('ScheduleTime')

        return self

