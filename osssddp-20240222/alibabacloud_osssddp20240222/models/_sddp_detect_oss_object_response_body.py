# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpDetectOssObjectResponseBody(DaraModel):
    def __init__(
        self,
        error_message: str = None,
        request_id: str = None,
        result: main_models.SddpDetectOssObjectResponseBodyResult = None,
        result_id: str = None,
        state: str = None,
    ):
        # The cause returned when the identification task fails.
        self.error_message = error_message
        # The unique identifier of the request. You can use the ID to query call records.
        self.request_id = request_id
        # The single-file identification results. This parameter is returned only when State is SUCCESS.
        self.result = result
        # The result ID of the identification task. Pass this ID back as the ResultId request parameter when you query the results.
        self.result_id = result_id
        # The asynchronous status of the single-file identification task. This status determines whether to continue querying the results. Valid values:
        # - `PROCESSING`: The task is submitted or being processed. Retain the ResultId and continue to query the results by using the same region, bucket, and object name.
        # - `SUCCESS`: The identification task is complete. Read Result to obtain the hit data and risk level.
        # - `FAILED`: The identification task failed. Read ErrorMessage and check object access or file format, or resubmit the task based on the cause.
        self.state = state

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.result_id is not None:
            result['ResultId'] = self.result_id

        if self.state is not None:
            result['State'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Result') is not None:
            temp_model = main_models.SddpDetectOssObjectResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('ResultId') is not None:
            self.result_id = m.get('ResultId')

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

class SddpDetectOssObjectResponseBodyResult(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        category: int = None,
        file_category_code: int = None,
        file_md_5: str = None,
        is_sensitive: bool = None,
        mime_type: str = None,
        object_key: str = None,
        risk_level_id: int = None,
        rule_count: int = None,
        sensitive_count: int = None,
        sensitive_data: List[main_models.SddpDetectOssObjectResponseBodyResultSensitiveData] = None,
        size: int = None,
        template_id: int = None,
    ):
        # The name of the OSS bucket.
        self.bucket_name = bucket_name
        # The file format ID determined by the identification engine.
        self.category = category
        # The file category code. You can call SddpListFileCategories to obtain this code.
        self.file_category_code = file_category_code
        # The MD5 digest of the object content.
        self.file_md_5 = file_md_5
        # Specifies whether sensitive data is identified. A value of true indicates that sensitive data is identified.
        self.is_sensitive = is_sensitive
        # The MIME type of the object.
        self.mime_type = mime_type
        # The full name of the object, including the directory prefix. The object key is case-sensitive.
        self.object_key = object_key
        # The risk level ID. ID `1` corresponds to `S0`, and IDs `2` to `11` correspond to `S1` to `S10` in sequence. A larger number indicates a higher risk level.
        self.risk_level_id = risk_level_id
        # The number of identification rules hit by the object.
        self.rule_count = rule_count
        # The number of sensitive data entries hit in the object.
        self.sensitive_count = sensitive_count
        # The hit sensitive data entries, including the identification rules and hit information.
        self.sensitive_data = sensitive_data
        # The size of the object. Unit: bytes.
        self.size = size
        # The ID of the identification template used for OSS.
        self.template_id = template_id

    def validate(self):
        if self.sensitive_data:
            for v1 in self.sensitive_data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.category is not None:
            result['Category'] = self.category

        if self.file_category_code is not None:
            result['FileCategoryCode'] = self.file_category_code

        if self.file_md_5 is not None:
            result['FileMd5'] = self.file_md_5

        if self.is_sensitive is not None:
            result['IsSensitive'] = self.is_sensitive

        if self.mime_type is not None:
            result['MimeType'] = self.mime_type

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.risk_level_id is not None:
            result['RiskLevelId'] = self.risk_level_id

        if self.rule_count is not None:
            result['RuleCount'] = self.rule_count

        if self.sensitive_count is not None:
            result['SensitiveCount'] = self.sensitive_count

        result['SensitiveData'] = []
        if self.sensitive_data is not None:
            for k1 in self.sensitive_data:
                result['SensitiveData'].append(k1.to_map() if k1 else None)

        if self.size is not None:
            result['Size'] = self.size

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('FileCategoryCode') is not None:
            self.file_category_code = m.get('FileCategoryCode')

        if m.get('FileMd5') is not None:
            self.file_md_5 = m.get('FileMd5')

        if m.get('IsSensitive') is not None:
            self.is_sensitive = m.get('IsSensitive')

        if m.get('MimeType') is not None:
            self.mime_type = m.get('MimeType')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('RiskLevelId') is not None:
            self.risk_level_id = m.get('RiskLevelId')

        if m.get('RuleCount') is not None:
            self.rule_count = m.get('RuleCount')

        if m.get('SensitiveCount') is not None:
            self.sensitive_count = m.get('SensitiveCount')

        self.sensitive_data = []
        if m.get('SensitiveData') is not None:
            for k1 in m.get('SensitiveData'):
                temp_model = main_models.SddpDetectOssObjectResponseBodyResultSensitiveData()
                self.sensitive_data.append(temp_model.from_map(k1))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

class SddpDetectOssObjectResponseBodyResultSensitiveData(DaraModel):
    def __init__(
        self,
        category: str = None,
        count: int = None,
        data: List[str] = None,
        description: str = None,
        id: int = None,
        sensitive_level: int = None,
    ):
        # The data category of the hit entry.
        self.category = category
        # The number of times the rule is hit.
        self.count = count
        # The hit samples returned for the entry.
        self.data = data
        # The description of the hit data category or rule.
        self.description = description
        # The ID of the identification rule associated with the hit entry.
        self.id = id
        # The sensitivity level of the hit entry.
        self.sensitive_level = sensitive_level

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.count is not None:
            result['Count'] = self.count

        if self.data is not None:
            result['Data'] = self.data

        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.sensitive_level is not None:
            result['SensitiveLevel'] = self.sensitive_level

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('SensitiveLevel') is not None:
            self.sensitive_level = m.get('SensitiveLevel')

        return self

