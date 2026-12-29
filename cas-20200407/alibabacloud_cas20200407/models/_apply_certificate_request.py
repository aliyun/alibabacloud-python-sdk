# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ApplyCertificateRequest(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        instance_id: str = None,
    ):
        # Specifies whether to only precheck the request. Valid values:
        # 
        # - true: sends a check request without creating an instance. The check items include whether the required parameters are specified, the request format, service limits, and ECS inventory. If the check fails, the corresponding error is returned. If the check succeeds, the DryRunOperation error code is returned.
        # - false: sends a regular request. If the check succeeds, the instance is directly created.
        # 
        # Default value: false.
        self.dry_run = dry_run
        # The ID of the instance. You must first obtain an instance by subscribing to it in the Alibaba Cloud Management Console, and then invoke the UpdateInstance operation to ensure that all application information of the instance is updated and filled in before you can apply for a certificate by invoking the ApplyCertificate operation. <props="intl">You can subscribe to an instance in the [Digital Certificate Management Service console](https://common-buy-intl.alibabacloud.com/?commodityCode=cas_intl).
        # <props="china">You can subscribe to an instance in the [Digital Certificate Management Service console](https://common-buy.aliyun.com/?commodityCode=cas_dv_public_cn).
        # 
        # This parameter is required.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        return self

