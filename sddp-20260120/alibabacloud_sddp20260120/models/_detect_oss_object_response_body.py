# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sddp20260120 import models as main_models
from darabonba.model import DaraModel

class DetectOssObjectResponseBody(DaraModel):
    def __init__(
        self,
        error_message: str = None,
        request_id: str = None,
        result: main_models.DetectOssObjectResponseBodyResult = None,
        result_id: str = None,
        state: str = None,
    ):
        # The reason for the detection failure. This parameter is returned when State is FAILED.
        self.error_message = error_message
        # The unique identifier of the API request, which is used to troubleshoot request issues. A new request ID is generated for each call.
        self.request_id = request_id
        # The detection result of a single OSS object. This parameter is returned only when State is SUCCESS.
        self.result = result
        # The ID of the detection result. Multiple queries for the same task share this ID. Pass it as ResultId in the next call.
        self.result_id = result_id
        # The status of the task. PROCESSING indicates that the task is being processed and you can continue to query. SUCCESS indicates that the detection is successful and you can read Result. FAILED indicates that the detection failed and you can view ErrorMessage.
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
            temp_model = main_models.DetectOssObjectResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('ResultId') is not None:
            self.result_id = m.get('ResultId')

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

class DetectOssObjectResponseBodyResult(DaraModel):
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
        sensitive_data: List[main_models.DetectOssObjectResponseBodyResultSensitiveData] = None,
        size: int = None,
        template_id: int = None,
    ):
        # The name of the bucket where the detected object is located.
        self.bucket_name = bucket_name
        # The ID of the file format determined by the detection engine.
        self.category = category
        # The code of the category to which the file belongs.
        self.file_category_code = file_category_code
        # The MD5 digest of the file content.
        self.file_md_5 = file_md_5
        # Indicates whether the object contains sensitive data. A value of true indicates that sensitive data is detected. A value of false indicates that no sensitive data is detected.
        self.is_sensitive = is_sensitive
        # The MIME type of the file.
        self.mime_type = mime_type
        # The full name of the detected object, including the directory prefix.
        self.object_key = object_key
        # The ID of the object risk level evaluated by the detection template.
        self.risk_level_id = risk_level_id
        # The number of different detection rules matched by the object.
        self.rule_count = rule_count
        # The total number of sensitive data samples returned by all rule hits. For the actual number of hits for each rule, see the corresponding Count.
        self.sensitive_count = sensitive_count
        # The detection details of the rule hits, including the number of hits and samples.
        self.sensitive_data = sensitive_data
        # The size of the object, in bytes.
        self.size = size
        # The ID of the template actually used for this detection.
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
                temp_model = main_models.DetectOssObjectResponseBodyResultSensitiveData()
                self.sensitive_data.append(temp_model.from_map(k1))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

class DetectOssObjectResponseBodyResultSensitiveData(DaraModel):
    def __init__(
        self,
        category: str = None,
        count: int = None,
        data: List[str] = None,
        description: str = None,
        id: int = None,
        sensitive_level: int = None,
    ):
        # The category of the data matched by the rule. If no category name is returned, this field is an empty string.
        self.category = category
        # The number of times the rule is matched in the object, which may be greater than the number of samples in the Data array.
        self.count = count
        # The list of samples matched by the rule, which may contain the original sensitive text. Avoid recording samples directly in logs.
        self.data = data
        # The name of the matched detection rule.
        self.description = description
        # The ID of the matched detection rule.
        self.id = id
        # The sensitivity level of the data matched by the rule. For the overall risk level of the object, see RiskLevelId.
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

