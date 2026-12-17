# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vod20170321 import models as main_models
from darabonba.model import DaraModel

class ListMediaConvertTemplateGroupResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        template_group_list: List[main_models.ListMediaConvertTemplateGroupResponseBodyTemplateGroupList] = None,
        total_count: int = None,
    ):
        # The maximum number of entries returned in the current request.
        self.max_results = max_results
        # The pagination cursor for the next page, in the format of page_N. If this parameter is not returned, all data has been read.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The list of transcoding template groups.
        self.template_group_list = template_group_list
        # The total number of transcoding template groups that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.template_group_list:
            for v1 in self.template_group_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['TemplateGroupList'] = []
        if self.template_group_list is not None:
            for k1 in self.template_group_list:
                result['TemplateGroupList'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.template_group_list = []
        if m.get('TemplateGroupList') is not None:
            for k1 in m.get('TemplateGroupList'):
                temp_model = main_models.ListMediaConvertTemplateGroupResponseBodyTemplateGroupList()
                self.template_group_list.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListMediaConvertTemplateGroupResponseBodyTemplateGroupList(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        creation_time: str = None,
        group_config: str = None,
        modify_time: str = None,
        name: str = None,
        template_type: str = None,
        transcode_template_group_id: str = None,
    ):
        # The application ID. Default value: **app-1000000**. For more information, see [Multiple applications](https://help.aliyun.com/document_detail/113600.html).
        self.app_id = app_id
        # The creation time. The time is displayed in UTC in the yyyy-MM-ddTHH:mm:ssZ format.
        self.creation_time = creation_time
        # The group-level configuration.
        self.group_config = group_config
        # The modification time. The time is displayed in UTC in the yyyy-MM-ddTHH:mm:ssZ format.
        self.modify_time = modify_time
        # The name of the transcoding template group.
        self.name = name
        # The type of the template group. Valid values:
        # - **Normal**: normal transcoding template group
        # - **VideoPackage**: video packaging template group
        self.template_type = template_type
        # The ID of the transcoding template group.
        self.transcode_template_group_id = transcode_template_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.group_config is not None:
            result['GroupConfig'] = self.group_config

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.name is not None:
            result['Name'] = self.name

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        if self.transcode_template_group_id is not None:
            result['TranscodeTemplateGroupId'] = self.transcode_template_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('GroupConfig') is not None:
            self.group_config = m.get('GroupConfig')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        if m.get('TranscodeTemplateGroupId') is not None:
            self.transcode_template_group_id = m.get('TranscodeTemplateGroupId')

        return self

