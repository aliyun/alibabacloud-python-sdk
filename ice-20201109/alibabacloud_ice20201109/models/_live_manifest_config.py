# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class LiveManifestConfig(DaraModel):
    def __init__(
        self,
        ad_markers: str = None,
        date_time_interval: int = None,
        manifest_duration: int = None,
        max_video_bitrate: int = None,
        min_buffer_time: int = None,
        min_update_period: int = None,
        min_video_bitrate: int = None,
        part_hold_back_ms: int = None,
        presentation_delay: int = None,
        segment_count: int = None,
        segment_template_format: str = None,
        stream_order: str = None,
    ):
        # The ad markers supported in the playlist. Valid values:
        # - NONE: removes ad markers.
        # - DATE_RANGE: uses the EXT-X-DATERANGE marker in the HLS specification. Available when the endpoint protocol is HLS or HLS_CMAF.
        # - XML: uses XML ad markers in the DASH specification. Available when the endpoint protocol is DASH.
        self.ad_markers = ad_markers
        # The interval at which the EXT-X-PROGRAM-DATE-TIME time tag is inserted, in seconds. By default, no tag is inserted. Valid values: 1 to 3600. Applicable to the HLS and HLS_CMAF protocols.
        self.date_time_interval = date_time_interval
        # The maximum time-shift duration during live streaming, in seconds. Valid values: 1 to 3600. Default value: 60. Applicable to DASH.
        self.manifest_duration = manifest_duration
        # The maximum input bitrate threshold, in bit/s. The video track must have a bitrate less than or equal to this threshold to be played from this endpoint. Valid values: integers greater than 0. Default value: empty, which indicates that no maximum bitrate is set.
        self.max_video_bitrate = max_video_bitrate
        # The minimum buffer time, in seconds. Valid values: 1 to 30. Default value: the duration of two segments. Applicable only to DASH. Note: A small minimum buffer time may cause stuttering during playback. Set this value to no less than the duration of two segments.
        self.min_buffer_time = min_buffer_time
        # The minimum update interval, in seconds. Valid values: 1 to 3600. Default value: the duration of two segments. Applicable to DASH. Note: Set this parameter to a value less than the minimum buffer time. A large value may cause stuttering during DASH playback.
        self.min_update_period = min_update_period
        # The minimum input bitrate threshold, in bit/s. The video track must have a bitrate greater than or equal to this threshold to be played from this endpoint. Valid values: integers greater than 0. Default value: empty, which indicates that no minimum bitrate is set.
        self.min_video_bitrate = min_video_bitrate
        # The part segment cache duration, in milliseconds. The minimum value is twice the PartDurationMs, and the maximum value is three times the SegmentDuration. Applicable only to LL_HLS_CMAF.
        self.part_hold_back_ms = part_hold_back_ms
        # The recommended playback start delay, in seconds. Valid values: 1 to 60. Default value: the duration of three segments.
        self.presentation_delay = presentation_delay
        # The number of segments. Applicable to the HLS and HLS_CMAF protocols. By default, the configuration of the channel is used. Valid values: 2 to 100.
        self.segment_count = segment_count
        # The segment template. Currently, only NUMBER_TIMELINE is supported. Default value: NUMBER_TIMELINE. Applicable to DASH.
        self.segment_template_format = segment_template_format
        # The stream sorting rule. Valid values:
        # - ORIGINAL: keeps the sorting of the input sub-playlists.
        # - VIDEO_BITRATE_ASCENDING: sorts video streams in ascending order of bitrate.
        # - VIDEO_BITRATE_DESCENDING: sorts video streams in descending order of bitrate.
        self.stream_order = stream_order

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ad_markers is not None:
            result['AdMarkers'] = self.ad_markers

        if self.date_time_interval is not None:
            result['DateTimeInterval'] = self.date_time_interval

        if self.manifest_duration is not None:
            result['ManifestDuration'] = self.manifest_duration

        if self.max_video_bitrate is not None:
            result['MaxVideoBitrate'] = self.max_video_bitrate

        if self.min_buffer_time is not None:
            result['MinBufferTime'] = self.min_buffer_time

        if self.min_update_period is not None:
            result['MinUpdatePeriod'] = self.min_update_period

        if self.min_video_bitrate is not None:
            result['MinVideoBitrate'] = self.min_video_bitrate

        if self.part_hold_back_ms is not None:
            result['PartHoldBackMs'] = self.part_hold_back_ms

        if self.presentation_delay is not None:
            result['PresentationDelay'] = self.presentation_delay

        if self.segment_count is not None:
            result['SegmentCount'] = self.segment_count

        if self.segment_template_format is not None:
            result['SegmentTemplateFormat'] = self.segment_template_format

        if self.stream_order is not None:
            result['StreamOrder'] = self.stream_order

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdMarkers') is not None:
            self.ad_markers = m.get('AdMarkers')

        if m.get('DateTimeInterval') is not None:
            self.date_time_interval = m.get('DateTimeInterval')

        if m.get('ManifestDuration') is not None:
            self.manifest_duration = m.get('ManifestDuration')

        if m.get('MaxVideoBitrate') is not None:
            self.max_video_bitrate = m.get('MaxVideoBitrate')

        if m.get('MinBufferTime') is not None:
            self.min_buffer_time = m.get('MinBufferTime')

        if m.get('MinUpdatePeriod') is not None:
            self.min_update_period = m.get('MinUpdatePeriod')

        if m.get('MinVideoBitrate') is not None:
            self.min_video_bitrate = m.get('MinVideoBitrate')

        if m.get('PartHoldBackMs') is not None:
            self.part_hold_back_ms = m.get('PartHoldBackMs')

        if m.get('PresentationDelay') is not None:
            self.presentation_delay = m.get('PresentationDelay')

        if m.get('SegmentCount') is not None:
            self.segment_count = m.get('SegmentCount')

        if m.get('SegmentTemplateFormat') is not None:
            self.segment_template_format = m.get('SegmentTemplateFormat')

        if m.get('StreamOrder') is not None:
            self.stream_order = m.get('StreamOrder')

        return self

