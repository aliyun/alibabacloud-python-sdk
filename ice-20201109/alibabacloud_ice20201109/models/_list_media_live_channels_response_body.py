# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class ListMediaLiveChannelsResponseBody(DaraModel):
    def __init__(
        self,
        channels: List[main_models.ListMediaLiveChannelsResponseBodyChannels] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The channel configurations.
        self.channels = channels
        # The number of entries returned per page during paging in a paged query.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of entries that meet the conditions of a conditional query with paging.
        self.total_count = total_count

    def validate(self):
        if self.channels:
            for v1 in self.channels:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Channels'] = []
        if self.channels is not None:
            for k1 in self.channels:
                result['Channels'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.channels = []
        if m.get('Channels') is not None:
            for k1 in m.get('Channels'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannels()
                self.channels.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListMediaLiveChannelsResponseBodyChannels(DaraModel):
    def __init__(
        self,
        audio_settings: List[main_models.ListMediaLiveChannelsResponseBodyChannelsAudioSettings] = None,
        channel_id: str = None,
        create_time: str = None,
        input_attachments: List[main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachments] = None,
        last_start_time: str = None,
        last_stop_time: str = None,
        name: str = None,
        output_groups: List[main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroups] = None,
        state: str = None,
        video_settings: List[main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettings] = None,
    ):
        # The audio settings.
        self.audio_settings = audio_settings
        # The channel ID.
        self.channel_id = channel_id
        # The time when the channel was created. The time is displayed in the yyyy-MM-ddTHH:mm:ssZ format (RFC 3339 format) and in UTC+0.
        self.create_time = create_time
        # The input attachment settings.
        self.input_attachments = input_attachments
        # The last time when the channel was started. The time is displayed in the yyyy-MM-ddTHH:mm:ssZ format (RFC 3339 format) and in UTC+0. If the channel has never been started since it was created, an empty string is returned.
        self.last_start_time = last_start_time
        # The last time when the channel was stopped. The time is displayed in the yyyy-MM-ddTHH:mm:ssZ format (RFC 3339 format) and in UTC+0. If the channel has never been stopped since it was created, an empty string is returned.
        self.last_stop_time = last_stop_time
        # The channel name.
        self.name = name
        # The output group configurations.
        self.output_groups = output_groups
        # The channel status. Valid values: IDLE, STARTING, RUNNING, RECOVERING, and STOPPING.
        self.state = state
        # The video settings.
        self.video_settings = video_settings

    def validate(self):
        if self.audio_settings:
            for v1 in self.audio_settings:
                 if v1:
                    v1.validate()
        if self.input_attachments:
            for v1 in self.input_attachments:
                 if v1:
                    v1.validate()
        if self.output_groups:
            for v1 in self.output_groups:
                 if v1:
                    v1.validate()
        if self.video_settings:
            for v1 in self.video_settings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AudioSettings'] = []
        if self.audio_settings is not None:
            for k1 in self.audio_settings:
                result['AudioSettings'].append(k1.to_map() if k1 else None)

        if self.channel_id is not None:
            result['ChannelId'] = self.channel_id

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        result['InputAttachments'] = []
        if self.input_attachments is not None:
            for k1 in self.input_attachments:
                result['InputAttachments'].append(k1.to_map() if k1 else None)

        if self.last_start_time is not None:
            result['LastStartTime'] = self.last_start_time

        if self.last_stop_time is not None:
            result['LastStopTime'] = self.last_stop_time

        if self.name is not None:
            result['Name'] = self.name

        result['OutputGroups'] = []
        if self.output_groups is not None:
            for k1 in self.output_groups:
                result['OutputGroups'].append(k1.to_map() if k1 else None)

        if self.state is not None:
            result['State'] = self.state

        result['VideoSettings'] = []
        if self.video_settings is not None:
            for k1 in self.video_settings:
                result['VideoSettings'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.audio_settings = []
        if m.get('AudioSettings') is not None:
            for k1 in m.get('AudioSettings'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsAudioSettings()
                self.audio_settings.append(temp_model.from_map(k1))

        if m.get('ChannelId') is not None:
            self.channel_id = m.get('ChannelId')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        self.input_attachments = []
        if m.get('InputAttachments') is not None:
            for k1 in m.get('InputAttachments'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachments()
                self.input_attachments.append(temp_model.from_map(k1))

        if m.get('LastStartTime') is not None:
            self.last_start_time = m.get('LastStartTime')

        if m.get('LastStopTime') is not None:
            self.last_stop_time = m.get('LastStopTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.output_groups = []
        if m.get('OutputGroups') is not None:
            for k1 in m.get('OutputGroups'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroups()
                self.output_groups.append(temp_model.from_map(k1))

        if m.get('State') is not None:
            self.state = m.get('State')

        self.video_settings = []
        if m.get('VideoSettings') is not None:
            for k1 in m.get('VideoSettings'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettings()
                self.video_settings.append(temp_model.from_map(k1))

        return self

class ListMediaLiveChannelsResponseBodyChannelsVideoSettings(DaraModel):
    def __init__(
        self,
        height: int = None,
        name: str = None,
        video_codec: str = None,
        video_codec_setting: main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSetting = None,
        video_codec_type: str = None,
        width: int = None,
    ):
        # The height of the video resolution.
        self.height = height
        # The name of the video setting.
        self.name = name
        # The video codec type.
        self.video_codec = video_codec
        # The video codec settings.
        self.video_codec_setting = video_codec_setting
        # The video transcoding method, such as standard transcoding and Narrowband HD transcoding.
        self.video_codec_type = video_codec_type
        # The width of the video resolution.
        self.width = width

    def validate(self):
        if self.video_codec_setting:
            self.video_codec_setting.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.height is not None:
            result['Height'] = self.height

        if self.name is not None:
            result['Name'] = self.name

        if self.video_codec is not None:
            result['VideoCodec'] = self.video_codec

        if self.video_codec_setting is not None:
            result['VideoCodecSetting'] = self.video_codec_setting.to_map()

        if self.video_codec_type is not None:
            result['VideoCodecType'] = self.video_codec_type

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('VideoCodec') is not None:
            self.video_codec = m.get('VideoCodec')

        if m.get('VideoCodecSetting') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSetting()
            self.video_codec_setting = temp_model.from_map(m.get('VideoCodecSetting'))

        if m.get('VideoCodecType') is not None:
            self.video_codec_type = m.get('VideoCodecType')

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self

class ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSetting(DaraModel):
    def __init__(
        self,
        codec_detail: main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingCodecDetail = None,
        framerate: main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingFramerate = None,
        gop: main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingGop = None,
        rate: main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingRate = None,
    ):
        # The video codec detail settings.
        self.codec_detail = codec_detail
        # The video frame rate settings.
        self.framerate = framerate
        # The video GOP settings.
        self.gop = gop
        # The video codec rate settings.
        self.rate = rate

    def validate(self):
        if self.codec_detail:
            self.codec_detail.validate()
        if self.framerate:
            self.framerate.validate()
        if self.gop:
            self.gop.validate()
        if self.rate:
            self.rate.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.codec_detail is not None:
            result['CodecDetail'] = self.codec_detail.to_map()

        if self.framerate is not None:
            result['Framerate'] = self.framerate.to_map()

        if self.gop is not None:
            result['Gop'] = self.gop.to_map()

        if self.rate is not None:
            result['Rate'] = self.rate.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CodecDetail') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingCodecDetail()
            self.codec_detail = temp_model.from_map(m.get('CodecDetail'))

        if m.get('Framerate') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingFramerate()
            self.framerate = temp_model.from_map(m.get('Framerate'))

        if m.get('Gop') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingGop()
            self.gop = temp_model.from_map(m.get('Gop'))

        if m.get('Rate') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingRate()
            self.rate = temp_model.from_map(m.get('Rate'))

        return self

class ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingRate(DaraModel):
    def __init__(
        self,
        bitrate: int = None,
        buffer_size: int = None,
        max_bitrate: int = None,
        rate_control_mode: str = None,
    ):
        # The video bitrate.
        self.bitrate = bitrate
        # The video codec buffer size.
        self.buffer_size = buffer_size
        # The maximum video bitrate.
        self.max_bitrate = max_bitrate
        # The video codec rate control mode.
        self.rate_control_mode = rate_control_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bitrate is not None:
            result['Bitrate'] = self.bitrate

        if self.buffer_size is not None:
            result['BufferSize'] = self.buffer_size

        if self.max_bitrate is not None:
            result['MaxBitrate'] = self.max_bitrate

        if self.rate_control_mode is not None:
            result['RateControlMode'] = self.rate_control_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bitrate') is not None:
            self.bitrate = m.get('Bitrate')

        if m.get('BufferSize') is not None:
            self.buffer_size = m.get('BufferSize')

        if m.get('MaxBitrate') is not None:
            self.max_bitrate = m.get('MaxBitrate')

        if m.get('RateControlMode') is not None:
            self.rate_control_mode = m.get('RateControlMode')

        return self

class ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingGop(DaraModel):
    def __init__(
        self,
        bframes_num: int = None,
        gop_size: int = None,
        gop_size_units: str = None,
    ):
        # The number of B-frames.
        self.bframes_num = bframes_num
        # The video GOP size.
        self.gop_size = gop_size
        # The unit of the video GOP size.
        self.gop_size_units = gop_size_units

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bframes_num is not None:
            result['BframesNum'] = self.bframes_num

        if self.gop_size is not None:
            result['GopSize'] = self.gop_size

        if self.gop_size_units is not None:
            result['GopSizeUnits'] = self.gop_size_units

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BframesNum') is not None:
            self.bframes_num = m.get('BframesNum')

        if m.get('GopSize') is not None:
            self.gop_size = m.get('GopSize')

        if m.get('GopSizeUnits') is not None:
            self.gop_size_units = m.get('GopSizeUnits')

        return self

class ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingFramerate(DaraModel):
    def __init__(
        self,
        framerate_control: str = None,
        framerate_denominator: int = None,
        framerate_numerator: int = None,
    ):
        # The video frame rate control mode.
        self.framerate_control = framerate_control
        # The video frame rate denominator.
        self.framerate_denominator = framerate_denominator
        # The video frame rate numerator.
        self.framerate_numerator = framerate_numerator

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.framerate_control is not None:
            result['FramerateControl'] = self.framerate_control

        if self.framerate_denominator is not None:
            result['FramerateDenominator'] = self.framerate_denominator

        if self.framerate_numerator is not None:
            result['FramerateNumerator'] = self.framerate_numerator

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FramerateControl') is not None:
            self.framerate_control = m.get('FramerateControl')

        if m.get('FramerateDenominator') is not None:
            self.framerate_denominator = m.get('FramerateDenominator')

        if m.get('FramerateNumerator') is not None:
            self.framerate_numerator = m.get('FramerateNumerator')

        return self

class ListMediaLiveChannelsResponseBodyChannelsVideoSettingsVideoCodecSettingCodecDetail(DaraModel):
    def __init__(
        self,
        level: str = None,
        profile: str = None,
    ):
        # The video codec level. This parameter is not supported.
        self.level = level
        # The video codec profile.
        self.profile = profile

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.level is not None:
            result['Level'] = self.level

        if self.profile is not None:
            result['Profile'] = self.profile

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Profile') is not None:
            self.profile = m.get('Profile')

        return self

class ListMediaLiveChannelsResponseBodyChannelsOutputGroups(DaraModel):
    def __init__(
        self,
        media_package_group_setting: main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroupsMediaPackageGroupSetting = None,
        monitor_url: str = None,
        name: str = None,
        outputs: List[main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroupsOutputs] = None,
        type: str = None,
    ):
        # The output group settings when the output group type is MediaPackage.
        self.media_package_group_setting = media_package_group_setting
        # The output group monitoring URL for monitoring. This URL is returned only when the output group type is MediaPackage and you query the channel details.
        self.monitor_url = monitor_url
        # The output group name.
        self.name = name
        # The output settings.
        self.outputs = outputs
        # The output group type.
        self.type = type

    def validate(self):
        if self.media_package_group_setting:
            self.media_package_group_setting.validate()
        if self.outputs:
            for v1 in self.outputs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media_package_group_setting is not None:
            result['MediaPackageGroupSetting'] = self.media_package_group_setting.to_map()

        if self.monitor_url is not None:
            result['MonitorUrl'] = self.monitor_url

        if self.name is not None:
            result['Name'] = self.name

        result['Outputs'] = []
        if self.outputs is not None:
            for k1 in self.outputs:
                result['Outputs'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MediaPackageGroupSetting') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroupsMediaPackageGroupSetting()
            self.media_package_group_setting = temp_model.from_map(m.get('MediaPackageGroupSetting'))

        if m.get('MonitorUrl') is not None:
            self.monitor_url = m.get('MonitorUrl')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.outputs = []
        if m.get('Outputs') is not None:
            for k1 in m.get('Outputs'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroupsOutputs()
                self.outputs.append(temp_model.from_map(k1))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListMediaLiveChannelsResponseBodyChannelsOutputGroupsOutputs(DaraModel):
    def __init__(
        self,
        audio_setting_names: List[str] = None,
        media_package_output_setting: main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroupsOutputsMediaPackageOutputSetting = None,
        media_type: int = None,
        name: str = None,
        video_setting_name: str = None,
    ):
        # The list of referenced audio setting names.
        self.audio_setting_names = audio_setting_names
        # The output settings when the output group type is MediaPackage.
        self.media_package_output_setting = media_package_output_setting
        # The media type of the output.
        self.media_type = media_type
        # The output name.
        self.name = name
        # The name of the referenced video setting.
        self.video_setting_name = video_setting_name

    def validate(self):
        if self.media_package_output_setting:
            self.media_package_output_setting.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_setting_names is not None:
            result['AudioSettingNames'] = self.audio_setting_names

        if self.media_package_output_setting is not None:
            result['MediaPackageOutputSetting'] = self.media_package_output_setting.to_map()

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.name is not None:
            result['Name'] = self.name

        if self.video_setting_name is not None:
            result['VideoSettingName'] = self.video_setting_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioSettingNames') is not None:
            self.audio_setting_names = m.get('AudioSettingNames')

        if m.get('MediaPackageOutputSetting') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsOutputGroupsOutputsMediaPackageOutputSetting()
            self.media_package_output_setting = temp_model.from_map(m.get('MediaPackageOutputSetting'))

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('VideoSettingName') is not None:
            self.video_setting_name = m.get('VideoSettingName')

        return self

class ListMediaLiveChannelsResponseBodyChannelsOutputGroupsOutputsMediaPackageOutputSetting(DaraModel):
    def __init__(
        self,
        audio_group_id: str = None,
        name_modifier: str = None,
    ):
        # The audio group ID in the manifest.
        self.audio_group_id = audio_group_id
        # The manifest suffix.
        self.name_modifier = name_modifier

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_group_id is not None:
            result['AudioGroupId'] = self.audio_group_id

        if self.name_modifier is not None:
            result['NameModifier'] = self.name_modifier

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioGroupId') is not None:
            self.audio_group_id = m.get('AudioGroupId')

        if m.get('NameModifier') is not None:
            self.name_modifier = m.get('NameModifier')

        return self

class ListMediaLiveChannelsResponseBodyChannelsOutputGroupsMediaPackageGroupSetting(DaraModel):
    def __init__(
        self,
        channel_name: str = None,
        group_name: str = None,
    ):
        # The channel name of the referenced MediaPackage.
        self.channel_name = channel_name
        # The group name of the referenced MediaPackage.
        self.group_name = group_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel_name is not None:
            result['ChannelName'] = self.channel_name

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelName') is not None:
            self.channel_name = m.get('ChannelName')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        return self

class ListMediaLiveChannelsResponseBodyChannelsInputAttachments(DaraModel):
    def __init__(
        self,
        audio_selectors: List[main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectors] = None,
        input_id: str = None,
        input_name: str = None,
        language_name: str = None,
    ):
        # The audio selectors.
        self.audio_selectors = audio_selectors
        # The ID of the attached input.
        # 
        # This parameter is required.
        self.input_id = input_id
        # The input name.
        self.input_name = input_name
        # The language name. This parameter is valid only for RTMP inputs and specifies the name tag used by the output.
        self.language_name = language_name

    def validate(self):
        if self.audio_selectors:
            for v1 in self.audio_selectors:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AudioSelectors'] = []
        if self.audio_selectors is not None:
            for k1 in self.audio_selectors:
                result['AudioSelectors'].append(k1.to_map() if k1 else None)

        if self.input_id is not None:
            result['InputId'] = self.input_id

        if self.input_name is not None:
            result['InputName'] = self.input_name

        if self.language_name is not None:
            result['LanguageName'] = self.language_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.audio_selectors = []
        if m.get('AudioSelectors') is not None:
            for k1 in m.get('AudioSelectors'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectors()
                self.audio_selectors.append(temp_model.from_map(k1))

        if m.get('InputId') is not None:
            self.input_id = m.get('InputId')

        if m.get('InputName') is not None:
            self.input_name = m.get('InputName')

        if m.get('LanguageName') is not None:
            self.language_name = m.get('LanguageName')

        return self

class ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectors(DaraModel):
    def __init__(
        self,
        audio_language_selection: main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioLanguageSelection = None,
        audio_pid_selection: main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioPidSelection = None,
        audio_track_selection: List[main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioTrackSelection] = None,
        name: str = None,
    ):
        # The language selector.
        self.audio_language_selection = audio_language_selection
        # The PID selector.
        self.audio_pid_selection = audio_pid_selection
        # The audio track selector.
        self.audio_track_selection = audio_track_selection
        # The audio selector name.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        if self.audio_language_selection:
            self.audio_language_selection.validate()
        if self.audio_pid_selection:
            self.audio_pid_selection.validate()
        if self.audio_track_selection:
            for v1 in self.audio_track_selection:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_language_selection is not None:
            result['AudioLanguageSelection'] = self.audio_language_selection.to_map()

        if self.audio_pid_selection is not None:
            result['AudioPidSelection'] = self.audio_pid_selection.to_map()

        result['AudioTrackSelection'] = []
        if self.audio_track_selection is not None:
            for k1 in self.audio_track_selection:
                result['AudioTrackSelection'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioLanguageSelection') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioLanguageSelection()
            self.audio_language_selection = temp_model.from_map(m.get('AudioLanguageSelection'))

        if m.get('AudioPidSelection') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioPidSelection()
            self.audio_pid_selection = temp_model.from_map(m.get('AudioPidSelection'))

        self.audio_track_selection = []
        if m.get('AudioTrackSelection') is not None:
            for k1 in m.get('AudioTrackSelection'):
                temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioTrackSelection()
                self.audio_track_selection.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioTrackSelection(DaraModel):
    def __init__(
        self,
        track_id: int = None,
    ):
        # The track ID of the input source stream.
        # 
        # This parameter is required.
        self.track_id = track_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.track_id is not None:
            result['TrackId'] = self.track_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TrackId') is not None:
            self.track_id = m.get('TrackId')

        return self

class ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioPidSelection(DaraModel):
    def __init__(
        self,
        pid: int = None,
    ):
        # The PID of the input source stream.
        # 
        # This parameter is required.
        self.pid = pid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pid is not None:
            result['Pid'] = self.pid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Pid') is not None:
            self.pid = m.get('Pid')

        return self

class ListMediaLiveChannelsResponseBodyChannelsInputAttachmentsAudioSelectorsAudioLanguageSelection(DaraModel):
    def __init__(
        self,
        language_code: str = None,
    ):
        # The ISO 639-2 language code. The code consists of three characters.
        # 
        # This parameter is required.
        self.language_code = language_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.language_code is not None:
            result['LanguageCode'] = self.language_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LanguageCode') is not None:
            self.language_code = m.get('LanguageCode')

        return self

class ListMediaLiveChannelsResponseBodyChannelsAudioSettings(DaraModel):
    def __init__(
        self,
        audio_codec: str = None,
        audio_codec_setting: main_models.ListMediaLiveChannelsResponseBodyChannelsAudioSettingsAudioCodecSetting = None,
        audio_selector_name: str = None,
        language_code: str = None,
        language_name: str = None,
        name: str = None,
    ):
        # The audio codec.
        self.audio_codec = audio_codec
        # The audio codec settings.
        self.audio_codec_setting = audio_codec_setting
        # The audio selector name.
        self.audio_selector_name = audio_selector_name
        # The ISO 639-2 language code. The code consists of three characters.
        self.language_code = language_code
        # The language name. This parameter is valid only for RTMP inputs and specifies the name tag used by the output.
        self.language_name = language_name
        # The audio setting name.
        self.name = name

    def validate(self):
        if self.audio_codec_setting:
            self.audio_codec_setting.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_codec is not None:
            result['AudioCodec'] = self.audio_codec

        if self.audio_codec_setting is not None:
            result['AudioCodecSetting'] = self.audio_codec_setting.to_map()

        if self.audio_selector_name is not None:
            result['AudioSelectorName'] = self.audio_selector_name

        if self.language_code is not None:
            result['LanguageCode'] = self.language_code

        if self.language_name is not None:
            result['LanguageName'] = self.language_name

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioCodec') is not None:
            self.audio_codec = m.get('AudioCodec')

        if m.get('AudioCodecSetting') is not None:
            temp_model = main_models.ListMediaLiveChannelsResponseBodyChannelsAudioSettingsAudioCodecSetting()
            self.audio_codec_setting = temp_model.from_map(m.get('AudioCodecSetting'))

        if m.get('AudioSelectorName') is not None:
            self.audio_selector_name = m.get('AudioSelectorName')

        if m.get('LanguageCode') is not None:
            self.language_code = m.get('LanguageCode')

        if m.get('LanguageName') is not None:
            self.language_name = m.get('LanguageName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class ListMediaLiveChannelsResponseBodyChannelsAudioSettingsAudioCodecSetting(DaraModel):
    def __init__(
        self,
        bitrate: int = None,
        profile: str = None,
        sample_rate: int = None,
    ):
        # The audio bitrate.
        self.bitrate = bitrate
        # The audio codec profile.
        self.profile = profile
        # The audio sample rate.
        self.sample_rate = sample_rate

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bitrate is not None:
            result['Bitrate'] = self.bitrate

        if self.profile is not None:
            result['Profile'] = self.profile

        if self.sample_rate is not None:
            result['SampleRate'] = self.sample_rate

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bitrate') is not None:
            self.bitrate = m.get('Bitrate')

        if m.get('Profile') is not None:
            self.profile = m.get('Profile')

        if m.get('SampleRate') is not None:
            self.sample_rate = m.get('SampleRate')

        return self

