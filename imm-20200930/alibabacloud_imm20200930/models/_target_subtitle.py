# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class TargetSubtitle(DaraModel):
    def __init__(
        self,
        disable_subtitle: bool = None,
        extract_subtitle: main_models.TargetSubtitleExtractSubtitle = None,
        stream: List[int] = None,
    ):
        # Specifies whether to disable subtitle processing. Valid values:
        # 
        # - true: Disables subtitle processing. Subtitles will not be included in the output file.
        # - false: Does not disable subtitle processing. Default value.
        # 
        # > When the API operation is GenerateVideoPlaylist and subtitles are generated, this field is required and must be set to false.
        self.disable_subtitle = disable_subtitle
        # The subtitle extraction configuration.
        # > When the API operation is GenerateVideoPlaylist, this field is not supported.
        self.extract_subtitle = extract_subtitle
        # The list of subtitle stream index numbers in the source file to be processed. An empty value (default) or an index number greater than 100 indicates that all subtitle streams are processed.
        # 
        # - Example: `[0,1]` processes the subtitle streams with index numbers 0 and 1; `[1]` processes the subtitle stream with index number 1; `[101]` processes all subtitle streams.
        # 
        # > Only subtitle streams with existing index numbers are processed. If a subtitle stream corresponding to an index number does not exist, the index number is ignored.
        self.stream = stream

    def validate(self):
        if self.extract_subtitle:
            self.extract_subtitle.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disable_subtitle is not None:
            result['DisableSubtitle'] = self.disable_subtitle

        if self.extract_subtitle is not None:
            result['ExtractSubtitle'] = self.extract_subtitle.to_map()

        if self.stream is not None:
            result['Stream'] = self.stream

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DisableSubtitle') is not None:
            self.disable_subtitle = m.get('DisableSubtitle')

        if m.get('ExtractSubtitle') is not None:
            temp_model = main_models.TargetSubtitleExtractSubtitle()
            self.extract_subtitle = temp_model.from_map(m.get('ExtractSubtitle'))

        if m.get('Stream') is not None:
            self.stream = m.get('Stream')

        return self

class TargetSubtitleExtractSubtitle(DaraModel):
    def __init__(
        self,
        format: str = None,
        uri: str = None,
    ):
        # The output format for subtitle extraction. Valid values:
        # 
        # - ass
        # - srt
        # - webvtt
        self.format = format
        # The OSS URL prefix for saving extracted subtitles.
        # The URL format is oss://bucket/object, where bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the full path of the file including the file name extension.
        # - Example: If the URI is oss://examplebucket/outputSubtitle, multiple OSS files with URLs in the format of oss://examplebucket/outputSubtitle_${index}.${ext} are generated, where ${ext} is the file name extension of the subtitle file, and ${index} is the 0-based sequence number of the generated subtitle file corresponding to the subtitle stream of the source video.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.format is not None:
            result['Format'] = self.format

        if self.uri is not None:
            result['URI'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        return self

