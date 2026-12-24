# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class TargetAudio(DaraModel):
    def __init__(
        self,
        disable_audio: bool = None,
        filter_audio: main_models.TargetAudioFilterAudio = None,
        stream: List[int] = None,
        transcode_audio: main_models.TargetAudioTranscodeAudio = None,
    ):
        # DisableAudio
        self.disable_audio = disable_audio
        # FilterAudio
        self.filter_audio = filter_audio
        # Stream
        self.stream = stream
        # TranscodeAudio
        self.transcode_audio = transcode_audio

    def validate(self):
        if self.filter_audio:
            self.filter_audio.validate()
        if self.transcode_audio:
            self.transcode_audio.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disable_audio is not None:
            result['DisableAudio'] = self.disable_audio

        if self.filter_audio is not None:
            result['FilterAudio'] = self.filter_audio.to_map()

        if self.stream is not None:
            result['Stream'] = self.stream

        if self.transcode_audio is not None:
            result['TranscodeAudio'] = self.transcode_audio.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DisableAudio') is not None:
            self.disable_audio = m.get('DisableAudio')

        if m.get('FilterAudio') is not None:
            temp_model = main_models.TargetAudioFilterAudio()
            self.filter_audio = temp_model.from_map(m.get('FilterAudio'))

        if m.get('Stream') is not None:
            self.stream = m.get('Stream')

        if m.get('TranscodeAudio') is not None:
            temp_model = main_models.TargetAudioTranscodeAudio()
            self.transcode_audio = temp_model.from_map(m.get('TranscodeAudio'))

        return self

class TargetAudioTranscodeAudio(DaraModel):
    def __init__(
        self,
        bitrate: int = None,
        bitrate_option: str = None,
        bits_per_sample: int = None,
        channel: int = None,
        codec: str = None,
        quality: int = None,
        sample_rate: int = None,
        sample_rate_option: str = None,
    ):
        # Bitrate
        self.bitrate = bitrate
        # BitrateOption
        self.bitrate_option = bitrate_option
        # BitsPerSample
        self.bits_per_sample = bits_per_sample
        # Channel
        self.channel = channel
        # Codec
        self.codec = codec
        # Quality
        self.quality = quality
        # SampleRate
        self.sample_rate = sample_rate
        # SampleRateOption
        self.sample_rate_option = sample_rate_option

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bitrate is not None:
            result['Bitrate'] = self.bitrate

        if self.bitrate_option is not None:
            result['BitrateOption'] = self.bitrate_option

        if self.bits_per_sample is not None:
            result['BitsPerSample'] = self.bits_per_sample

        if self.channel is not None:
            result['Channel'] = self.channel

        if self.codec is not None:
            result['Codec'] = self.codec

        if self.quality is not None:
            result['Quality'] = self.quality

        if self.sample_rate is not None:
            result['SampleRate'] = self.sample_rate

        if self.sample_rate_option is not None:
            result['SampleRateOption'] = self.sample_rate_option

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bitrate') is not None:
            self.bitrate = m.get('Bitrate')

        if m.get('BitrateOption') is not None:
            self.bitrate_option = m.get('BitrateOption')

        if m.get('BitsPerSample') is not None:
            self.bits_per_sample = m.get('BitsPerSample')

        if m.get('Channel') is not None:
            self.channel = m.get('Channel')

        if m.get('Codec') is not None:
            self.codec = m.get('Codec')

        if m.get('Quality') is not None:
            self.quality = m.get('Quality')

        if m.get('SampleRate') is not None:
            self.sample_rate = m.get('SampleRate')

        if m.get('SampleRateOption') is not None:
            self.sample_rate_option = m.get('SampleRateOption')

        return self

class TargetAudioFilterAudio(DaraModel):
    def __init__(
        self,
        mixing: bool = None,
    ):
        # Mixing
        self.mixing = mixing

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mixing is not None:
            result['Mixing'] = self.mixing

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Mixing') is not None:
            self.mixing = m.get('Mixing')

        return self

