# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitLiveEditingJobRequest(DaraModel):
    def __init__(
        self,
        clips: str = None,
        live_stream_config: str = None,
        media_produce_config: str = None,
        output_media_config: str = None,
        output_media_target: str = None,
        project_id: str = None,
        user_data: str = None,
    ):
        # The list of clip segments. The output is produced by concatenating the segments in the list in order. JSON Array.
        # 
        # Each segment contains a start time and an end time. If no live stream parameters are specified, the outer-level live stream configuration is used. Both start and end timestamps are in UTC. For parameter details, see the Clip data structure below.
        # 
        # This parameter is required.
        self.clips = clips
        # The live stream configuration. JSON Object. The following configuration items are required:
        # 
        # - AppName: the name of the application to which the stream belongs. 
        # 
        # - DomainName: the domain name.
        # 
        # - StreamName: the name of the live stream.
        self.live_stream_config = live_stream_config
        # The composition configuration for generating segments, in JSON format. Mode specifies the editing mode. Valid values:
        # - **AccurateFast** (default): fast accurate editing. This mode is faster than the Accurate mode. The output file resolution is the same as the source stream resolution. Custom output width and height are not supported.
        # - **Accurate**: accurate editing. You can specify the output width and height.
        # - **Rough**: rough editing. The minimum precision is one TS segment. The output contains all segments within the specified start and end time. You can specify the output width and height.
        # - **RoughFast**: fast rough editing. This mode is faster than the Accurate mode. The minimum precision is one TS segment. The output contains all segments within the specified start and end time. The output file resolution is the same as the source stream resolution. Custom output width and height are not supported.
        self.media_produce_config = media_produce_config
        # The destination configuration for the output. JSON Object. You can specify the URL of the output on OSS or the storage location in a VOD bucket.
        # - When outputting to OSS, the MediaURL of the output destination is required.
        # - When outputting to VOD, the StorageLocation and FileName parameters are required.
        self.output_media_config = output_media_config
        # The target type of the output. Valid values:
        # - oss-object: an OSS object in an Alibaba Cloud OSS bucket.
        # - vod-media: a media asset in Alibaba Cloud VOD.
        self.output_media_target = output_media_target
        # The ID of the live editing project. If this parameter is not empty, the storage configuration associated with the project is used. If this parameter is empty, the storage configuration specified in the request parameters is used.
        self.project_id = project_id
        # The custom settings. JSON Object. Maximum length: 512 bytes.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clips is not None:
            result['Clips'] = self.clips

        if self.live_stream_config is not None:
            result['LiveStreamConfig'] = self.live_stream_config

        if self.media_produce_config is not None:
            result['MediaProduceConfig'] = self.media_produce_config

        if self.output_media_config is not None:
            result['OutputMediaConfig'] = self.output_media_config

        if self.output_media_target is not None:
            result['OutputMediaTarget'] = self.output_media_target

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Clips') is not None:
            self.clips = m.get('Clips')

        if m.get('LiveStreamConfig') is not None:
            self.live_stream_config = m.get('LiveStreamConfig')

        if m.get('MediaProduceConfig') is not None:
            self.media_produce_config = m.get('MediaProduceConfig')

        if m.get('OutputMediaConfig') is not None:
            self.output_media_config = m.get('OutputMediaConfig')

        if m.get('OutputMediaTarget') is not None:
            self.output_media_target = m.get('OutputMediaTarget')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

