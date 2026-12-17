# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vod20170321 import models as main_models
from darabonba.model import DaraModel

class GetMediaConvertTemplateGroupResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        transcode_template_group: main_models.GetMediaConvertTemplateGroupResponseBodyTranscodeTemplateGroup = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The transcoding template group information.
        self.transcode_template_group = transcode_template_group

    def validate(self):
        if self.transcode_template_group:
            self.transcode_template_group.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.transcode_template_group is not None:
            result['TranscodeTemplateGroup'] = self.transcode_template_group.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TranscodeTemplateGroup') is not None:
            temp_model = main_models.GetMediaConvertTemplateGroupResponseBodyTranscodeTemplateGroup()
            self.transcode_template_group = temp_model.from_map(m.get('TranscodeTemplateGroup'))

        return self

class GetMediaConvertTemplateGroupResponseBodyTranscodeTemplateGroup(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        creation_time: str = None,
        group_config: str = None,
        modify_time: str = None,
        name: str = None,
        template_type: str = None,
        transcode_template_group_id: str = None,
        transcode_template_list: List[main_models.GetMediaConvertTemplateGroupResponseBodyTranscodeTemplateGroupTranscodeTemplateList] = None,
    ):
        # The application ID. Default value: **app-1000000**. For more information, see [Multi-application](https://help.aliyun.com/document_detail/113600.html).
        self.app_id = app_id
        # The creation time. The time follows the yyyy-MM-ddTHH:mm:ssZ format and is in UTC.
        self.creation_time = creation_time
        # The group-level configuration.
        self.group_config = group_config
        # The modification time. The time follows the yyyy-MM-ddTHH:mm:ssZ format and is in UTC.
        self.modify_time = modify_time
        # The name of the transcoding template group.
        self.name = name
        # The type of the template group, which is determined by the purpose of the first template in the group. Valid values:
        # - **Normal**: regular transcoding template group
        # - **VideoPackage**: video packaging template group
        self.template_type = template_type
        # The ID of the transcoding template group.
        self.transcode_template_group_id = transcode_template_group_id
        # The list of transcoding template configurations.
        self.transcode_template_list = transcode_template_list

    def validate(self):
        if self.transcode_template_list:
            for v1 in self.transcode_template_list:
                 if v1:
                    v1.validate()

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

        result['TranscodeTemplateList'] = []
        if self.transcode_template_list is not None:
            for k1 in self.transcode_template_list:
                result['TranscodeTemplateList'].append(k1.to_map() if k1 else None)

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

        self.transcode_template_list = []
        if m.get('TranscodeTemplateList') is not None:
            for k1 in m.get('TranscodeTemplateList'):
                temp_model = main_models.GetMediaConvertTemplateGroupResponseBodyTranscodeTemplateGroupTranscodeTemplateList()
                self.transcode_template_list.append(temp_model.from_map(k1))

        return self

class GetMediaConvertTemplateGroupResponseBodyTranscodeTemplateGroupTranscodeTemplateList(DaraModel):
    def __init__(
        self,
        audio: str = None,
        container: str = None,
        definition: str = None,
        encrypt_setting: str = None,
        mux_config: str = None,
        package_setting: str = None,
        subtitle_list: str = None,
        template_name: str = None,
        trans_config: str = None,
        transcode_template_id: str = None,
        type: str = None,
        video: str = None,
        watermark_ids: List[str] = None,
    ):
        # The transcoding parameters for the audio stream. The value is a JSON string that includes parameters such as Codec (default value: AAC), Bitrate, Samplerate, and Channels.
        self.audio = audio
        # The container format configuration. The value is a JSON string that contains the Format parameter. Valid values of Format: mp4, m3u8, and mpd.
        self.container = container
        # The definition identifier.
        self.definition = definition
        # The encryption configuration. The value is a JSON string that includes parameters such as EncryptType and EncryptConfig.
        self.encrypt_setting = encrypt_setting
        # The muxing parameters. The value is a JSON string. When you generate an M3U8 file, you can set the segment duration by using the Segment.Duration parameter.
        self.mux_config = mux_config
        # The packaging configuration. The value is a JSON string that is used for video and subtitle packaging templates and includes parameters such as PackageType.
        self.package_setting = package_setting
        # The list of subtitle configurations. The value is an array of JSON strings.
        self.subtitle_list = subtitle_list
        # The name of the transcoding template.
        self.template_name = template_name
        # The general transcoding configuration. The value is a JSON string that includes parameters such as TransMode.
        self.trans_config = trans_config
        # The ID of the transcoding template.
        self.transcode_template_id = transcode_template_id
        # The template type. Valid values: **Normal**: regular transcoding template. **VideoPackage**: video packaging template. **SubtitlePackage**: subtitle packaging template.
        self.type = type
        # The transcoding parameters for the video stream. The value is a JSON string that includes parameters such as Codec (default value: H.264), Bitrate, Width, Height, and Fps.
        self.video = video
        # The list of watermark template IDs.
        self.watermark_ids = watermark_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio is not None:
            result['Audio'] = self.audio

        if self.container is not None:
            result['Container'] = self.container

        if self.definition is not None:
            result['Definition'] = self.definition

        if self.encrypt_setting is not None:
            result['EncryptSetting'] = self.encrypt_setting

        if self.mux_config is not None:
            result['MuxConfig'] = self.mux_config

        if self.package_setting is not None:
            result['PackageSetting'] = self.package_setting

        if self.subtitle_list is not None:
            result['SubtitleList'] = self.subtitle_list

        if self.template_name is not None:
            result['TemplateName'] = self.template_name

        if self.trans_config is not None:
            result['TransConfig'] = self.trans_config

        if self.transcode_template_id is not None:
            result['TranscodeTemplateId'] = self.transcode_template_id

        if self.type is not None:
            result['Type'] = self.type

        if self.video is not None:
            result['Video'] = self.video

        if self.watermark_ids is not None:
            result['WatermarkIds'] = self.watermark_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Audio') is not None:
            self.audio = m.get('Audio')

        if m.get('Container') is not None:
            self.container = m.get('Container')

        if m.get('Definition') is not None:
            self.definition = m.get('Definition')

        if m.get('EncryptSetting') is not None:
            self.encrypt_setting = m.get('EncryptSetting')

        if m.get('MuxConfig') is not None:
            self.mux_config = m.get('MuxConfig')

        if m.get('PackageSetting') is not None:
            self.package_setting = m.get('PackageSetting')

        if m.get('SubtitleList') is not None:
            self.subtitle_list = m.get('SubtitleList')

        if m.get('TemplateName') is not None:
            self.template_name = m.get('TemplateName')

        if m.get('TransConfig') is not None:
            self.trans_config = m.get('TransConfig')

        if m.get('TranscodeTemplateId') is not None:
            self.transcode_template_id = m.get('TranscodeTemplateId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Video') is not None:
            self.video = m.get('Video')

        if m.get('WatermarkIds') is not None:
            self.watermark_ids = m.get('WatermarkIds')

        return self

