# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateLivePackageChannelRequest(DaraModel):
    def __init__(
        self,
        channel_name: str = None,
        client_token: str = None,
        description: str = None,
        group_name: str = None,
        protocol: str = None,
        segment_count: int = None,
        segment_duration: int = None,
    ):
        # The name of the channel. The name can contain only uppercase and lowercase letters, digits, hyphens, and underscores. It must be 1 to 200 characters in length. Format: [A-Za-z0-9_-]+.
        # 
        # This parameter is required.
        self.channel_name = channel_name
        # The client token used to ensure request idempotence.
        self.client_token = client_token
        # The description of the channel. It can be up to 1,000 characters in length.
        self.description = description
        # The name of the channel group. The name can contain only uppercase and lowercase letters, digits, hyphens, and underscores. It must be 1 to 200 characters in length. Format: [A-Za-z0-9_-]+.
        # 
        # This parameter is required.
        self.group_name = group_name
        # The ingest protocol. Valid values: HLS, HLS_CMAF, and SRT_RTMP. If you select SRT_RTMP, you must output the stream to this MediaPackage channel through MediaLive.
        # 
        # This parameter is required.
        self.protocol = protocol
        # The number of m3u8 segments for the ingest stream. Valid values: 2 to 100. This parameter is required when the ingest protocol is HLS or HLS_CMAF.
        self.segment_count = segment_count
        # The segment duration for the ingest stream. Valid values: 1 to 30. This parameter is required when the ingest protocol is HLS or HLS_CMAF.
        self.segment_duration = segment_duration

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel_name is not None:
            result['ChannelName'] = self.channel_name

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.description is not None:
            result['Description'] = self.description

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.segment_count is not None:
            result['SegmentCount'] = self.segment_count

        if self.segment_duration is not None:
            result['SegmentDuration'] = self.segment_duration

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelName') is not None:
            self.channel_name = m.get('ChannelName')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('SegmentCount') is not None:
            self.segment_count = m.get('SegmentCount')

        if m.get('SegmentDuration') is not None:
            self.segment_duration = m.get('SegmentDuration')

        return self

