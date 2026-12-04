# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListResourcePackageResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListResourcePackageResponseBodyData] = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The list of resource plans that belong to the current account.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code of the error response.
        self.http_code = http_code
        # The ID of the request. You can use the request ID to query request logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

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
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.ListResourcePackageResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListResourcePackageResponseBodyData(DaraModel):
    def __init__(
        self,
        commodity_code: str = None,
        create_time: int = None,
        expire_date: int = None,
        instance_id: str = None,
        instance_status: str = None,
        region_id: str = None,
        spec_code: str = None,
    ):
        # The commodity code of the instance.
        self.commodity_code = commodity_code
        # The time when the instance was created or took effect. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The time when the instance expires. The value is a UNIX timestamp in milliseconds.
        self.expire_date = expire_date
        # The ID of the commodity instance.
        self.instance_id = instance_id
        # The status of the commodity instance. A value of NORMAL indicates that the instance is normal.
        self.instance_status = instance_status
        # The region ID of the resource plan. This field may be omitted in the current API operation.
        self.region_id = region_id
        # The specification code of the commodity to which the instance belongs.
        self.spec_code = spec_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.commodity_code is not None:
            result['commodityCode'] = self.commodity_code

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.expire_date is not None:
            result['expireDate'] = self.expire_date

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.instance_status is not None:
            result['instanceStatus'] = self.instance_status

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.spec_code is not None:
            result['specCode'] = self.spec_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commodityCode') is not None:
            self.commodity_code = m.get('commodityCode')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('expireDate') is not None:
            self.expire_date = m.get('expireDate')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('instanceStatus') is not None:
            self.instance_status = m.get('instanceStatus')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('specCode') is not None:
            self.spec_code = m.get('specCode')

        return self

