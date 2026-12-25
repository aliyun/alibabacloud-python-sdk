# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aidge20260428 import models as main_models
from darabonba.model import DaraModel

class ImageTranslationPlusResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ImageTranslationPlusResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. This parameter is not returned for successful calls.
        self.code = code
        # The submission result of the asynchronous task.
        self.data = data
        # The error message. This parameter is not returned for successful calls.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the call is successful. Valid values:
        # - true: The call is successful.
        # - false: The call fails.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.ImageTranslationPlusResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ImageTranslationPlusResponseBodyData(DaraModel):
    def __init__(
        self,
        gen_files: List[main_models.ImageTranslationPlusResponseBodyDataGenFiles] = None,
        result_list: List[main_models.ImageTranslationPlusResponseBodyDataResultList] = None,
        task_id: str = None,
        usage_map: main_models.ImageTranslationPlusResponseBodyDataUsageMap = None,
    ):
        # The editor protocol information. This parameter is returned only when UseImageEditor is set to true.
        self.gen_files = gen_files
        # The translated image result.
        self.result_list = result_list
        # The ID of the asynchronous task. You can use this ID to poll the result by calling the queryTaskResult operation.
        self.task_id = task_id
        # The usage information, which includes the number of processed images.
        self.usage_map = usage_map

    def validate(self):
        if self.gen_files:
            for v1 in self.gen_files:
                 if v1:
                    v1.validate()
        if self.result_list:
            for v1 in self.result_list:
                 if v1:
                    v1.validate()
        if self.usage_map:
            self.usage_map.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['GenFiles'] = []
        if self.gen_files is not None:
            for k1 in self.gen_files:
                result['GenFiles'].append(k1.to_map() if k1 else None)

        result['ResultList'] = []
        if self.result_list is not None:
            for k1 in self.result_list:
                result['ResultList'].append(k1.to_map() if k1 else None)

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.usage_map is not None:
            result['UsageMap'] = self.usage_map.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.gen_files = []
        if m.get('GenFiles') is not None:
            for k1 in m.get('GenFiles'):
                temp_model = main_models.ImageTranslationPlusResponseBodyDataGenFiles()
                self.gen_files.append(temp_model.from_map(k1))

        self.result_list = []
        if m.get('ResultList') is not None:
            for k1 in m.get('ResultList'):
                temp_model = main_models.ImageTranslationPlusResponseBodyDataResultList()
                self.result_list.append(temp_model.from_map(k1))

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UsageMap') is not None:
            temp_model = main_models.ImageTranslationPlusResponseBodyDataUsageMap()
            self.usage_map = temp_model.from_map(m.get('UsageMap'))

        return self

class ImageTranslationPlusResponseBodyDataUsageMap(DaraModel):
    def __init__(
        self,
        processed_image_count: int = None,
    ):
        # The number of processed images.
        self.processed_image_count = processed_image_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.processed_image_count is not None:
            result['ProcessedImageCount'] = self.processed_image_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProcessedImageCount') is not None:
            self.processed_image_count = m.get('ProcessedImageCount')

        return self

class ImageTranslationPlusResponseBodyDataResultList(DaraModel):
    def __init__(
        self,
        file_url: str = None,
    ):
        # The file path.
        self.file_url = file_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        return self

class ImageTranslationPlusResponseBodyDataGenFiles(DaraModel):
    def __init__(
        self,
        edit_info: str = None,
        result_list: List[main_models.ImageTranslationPlusResponseBodyDataGenFilesResultList] = None,
        src_image: str = None,
    ):
        # The editor details.
        self.edit_info = edit_info
        # The layer information result.
        self.result_list = result_list
        # The URL of the image.
        self.src_image = src_image

    def validate(self):
        if self.result_list:
            for v1 in self.result_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.edit_info is not None:
            result['EditInfo'] = self.edit_info

        result['ResultList'] = []
        if self.result_list is not None:
            for k1 in self.result_list:
                result['ResultList'].append(k1.to_map() if k1 else None)

        if self.src_image is not None:
            result['SrcImage'] = self.src_image

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EditInfo') is not None:
            self.edit_info = m.get('EditInfo')

        self.result_list = []
        if m.get('ResultList') is not None:
            for k1 in m.get('ResultList'):
                temp_model = main_models.ImageTranslationPlusResponseBodyDataGenFilesResultList()
                self.result_list.append(temp_model.from_map(k1))

        if m.get('SrcImage') is not None:
            self.src_image = m.get('SrcImage')

        return self

class ImageTranslationPlusResponseBodyDataGenFilesResultList(DaraModel):
    def __init__(
        self,
        file_url: str = None,
        language: str = None,
    ):
        # The URL of the translated image.
        self.file_url = file_url
        # The translation language.
        self.language = language

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.language is not None:
            result['Language'] = self.language

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        return self

