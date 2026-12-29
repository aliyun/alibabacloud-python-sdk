# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpListObjectsResponseBody(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        items: List[main_models.SddpListObjectsResponseBodyItems] = None,
        page_size: int = None,
        request_id: str = None,
        truncated: bool = None,
    ):
        # The current page number.
        self.current_page = current_page
        # The OSS object recognition results on the current page.
        self.items = items
        # The number of entries returned per page.
        self.page_size = page_size
        # The unique identifier of the request. You can use this ID to query call records.
        self.request_id = request_id
        # Indicates whether more pages are available under the current filter conditions. A value of true indicates that more data is available. A value of false indicates that the last page is returned.
        self.truncated = truncated

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.truncated is not None:
            result['Truncated'] = self.truncated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.SddpListObjectsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Truncated') is not None:
            self.truncated = m.get('Truncated')

        return self

class SddpListObjectsResponseBodyItems(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        file_category_code: int = None,
        file_category_name: str = None,
        id: str = None,
        last_scan_time: int = None,
        name: str = None,
        region_id: str = None,
        risk_level_id: int = None,
        rule_count: int = None,
        sensitive_count: int = None,
        size: int = None,
    ):
        # The name of the OSS bucket.
        self.bucket_name = bucket_name
        # The file category code. You can call the SddpListFileCategories operation to obtain the code.
        self.file_category_code = file_category_code
        # The name of the file category.
        self.file_category_name = file_category_name
        # The object identifier. The value is the same as the value of Name.
        self.id = id
        # The time when the object was last scanned. The value is a UNIX timestamp in milliseconds.
        self.last_scan_time = last_scan_time
        # The full name of the object, also known as the object key. The name includes the directory prefix and is case-sensitive.
        self.name = name
        # The ID of the OSS region.
        self.region_id = region_id
        # The risk level of the object recognition result. ID 1 corresponds to S0, and IDs 2 to 11 correspond to S1 to S10 in sequence. A larger number indicates a higher risk level.
        self.risk_level_id = risk_level_id
        # The number of recognition rules matched by the object.
        self.rule_count = rule_count
        # The number of sensitive data entries matched in the object.
        self.sensitive_count = sensitive_count
        # The size of the object, in bytes.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.file_category_code is not None:
            result['FileCategoryCode'] = self.file_category_code

        if self.file_category_name is not None:
            result['FileCategoryName'] = self.file_category_name

        if self.id is not None:
            result['Id'] = self.id

        if self.last_scan_time is not None:
            result['LastScanTime'] = self.last_scan_time

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.risk_level_id is not None:
            result['RiskLevelId'] = self.risk_level_id

        if self.rule_count is not None:
            result['RuleCount'] = self.rule_count

        if self.sensitive_count is not None:
            result['SensitiveCount'] = self.sensitive_count

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('FileCategoryCode') is not None:
            self.file_category_code = m.get('FileCategoryCode')

        if m.get('FileCategoryName') is not None:
            self.file_category_name = m.get('FileCategoryName')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastScanTime') is not None:
            self.last_scan_time = m.get('LastScanTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RiskLevelId') is not None:
            self.risk_level_id = m.get('RiskLevelId')

        if m.get('RuleCount') is not None:
            self.rule_count = m.get('RuleCount')

        if m.get('SensitiveCount') is not None:
            self.sensitive_count = m.get('SensitiveCount')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

