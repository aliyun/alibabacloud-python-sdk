# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dyplsapi20170525 import models as main_models
from darabonba.model import DaraModel

class QuerySecretTransferDetailsResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.QuerySecretTransferDetailsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denial.
        self.access_denied_detail = access_denied_detail
        # The status code of the request.
        # 
        # - A value of OK indicates that the request is successful.
        # - For other error codes, see [Error codes](https://help.aliyun.com/document_detail/109196.html).
        self.code = code
        # The struct returned after a successful query.
        self.data = data
        # The message returned in the response.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # 
        # - true: The request is successful. 
        # 
        # - false: The request fails.
        self.success = success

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

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.QuerySecretTransferDetailsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class QuerySecretTransferDetailsResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.QuerySecretTransferDetailsResponseBodyDataList] = None,
        page_no: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The key-value pairs of each data item.
        self.list = list
        # The current page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total = total

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.QuerySecretTransferDetailsResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class QuerySecretTransferDetailsResponseBodyDataList(DaraModel):
    def __init__(
        self,
        city: str = None,
        fail_reason: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        record_id: int = None,
        secret_no: str = None,
        status: int = None,
    ):
        # The city.
        self.city = city
        # The reason for the failure.
        self.fail_reason = fail_reason
        # The creation time of the number migration record.
        self.gmt_create = gmt_create
        # The last modification time of the number migration record.
        self.gmt_modified = gmt_modified
        # id
        self.id = id
        # The ID of the migration record.
        self.record_id = record_id
        # The privacy number.
        self.secret_no = secret_no
        # The status of the number migration. Valid values:
        # - **0**: The migration failed.
        # - **1**: The migration succeeded.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.city is not None:
            result['City'] = self.city

        if self.fail_reason is not None:
            result['FailReason'] = self.fail_reason

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.record_id is not None:
            result['RecordId'] = self.record_id

        if self.secret_no is not None:
            result['SecretNo'] = self.secret_no

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('City') is not None:
            self.city = m.get('City')

        if m.get('FailReason') is not None:
            self.fail_reason = m.get('FailReason')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('RecordId') is not None:
            self.record_id = m.get('RecordId')

        if m.get('SecretNo') is not None:
            self.secret_no = m.get('SecretNo')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

