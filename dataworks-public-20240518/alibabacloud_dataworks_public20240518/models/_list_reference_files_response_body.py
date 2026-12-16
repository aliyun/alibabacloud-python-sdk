# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class ListReferenceFilesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListReferenceFilesResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The BFF response code. The string value `200` indicates success.
        self.code = code
        # The pagination result of the reference files.
        self.data = data
        # The BFF response message. This parameter may be empty if the request is successful.
        self.message = message
        # The ID of the request.
        self.request_id = request_id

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.ListReferenceFilesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListReferenceFilesResponseBodyData(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        reference_files: List[main_models.ListReferenceFilesResponseBodyDataReferenceFiles] = None,
        total_count: int = None,
    ):
        # The current page number.
        self.page_number = page_number
        # The current page size.
        self.page_size = page_size
        # The list of reference files.
        self.reference_files = reference_files
        # The total number of reference files.
        self.total_count = total_count

    def validate(self):
        if self.reference_files:
            for v1 in self.reference_files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        result['ReferenceFiles'] = []
        if self.reference_files is not None:
            for k1 in self.reference_files:
                result['ReferenceFiles'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        self.reference_files = []
        if m.get('ReferenceFiles') is not None:
            for k1 in m.get('ReferenceFiles'):
                temp_model = main_models.ListReferenceFilesResponseBodyDataReferenceFiles()
                self.reference_files.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListReferenceFilesResponseBodyDataReferenceFiles(DaraModel):
    def __init__(
        self,
        content_url: str = None,
        create_time: int = None,
        file_name: str = None,
        file_size: int = None,
        modify_time: int = None,
        object_id: str = None,
        project_id: int = None,
        region_id: str = None,
        uploading_status: str = None,
    ):
        # The temporary HTTPS download URL returned by the detail query. The URL is valid for 5 minutes. This parameter may be empty if the file is not uploaded successfully.
        self.content_url = content_url
        # The creation time. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The name of the reference file in the object, excluding the directory.
        self.file_name = file_name
        # The actual size of the file in bytes.
        self.file_size = file_size
        # The modification time. The value is a UNIX timestamp in milliseconds.
        self.modify_time = modify_time
        # The ID of the node or workflow.
        self.object_id = object_id
        # The ID of the workspace.
        self.project_id = project_id
        # The region ID.
        self.region_id = region_id
        # The upload status. Valid values: Uploading (processing), Uploaded (succeeded), and Failed (failed).
        self.uploading_status = uploading_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_url is not None:
            result['ContentUrl'] = self.content_url

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_size is not None:
            result['FileSize'] = self.file_size

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.uploading_status is not None:
            result['UploadingStatus'] = self.uploading_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentUrl') is not None:
            self.content_url = m.get('ContentUrl')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileSize') is not None:
            self.file_size = m.get('FileSize')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('UploadingStatus') is not None:
            self.uploading_status = m.get('UploadingStatus')

        return self

