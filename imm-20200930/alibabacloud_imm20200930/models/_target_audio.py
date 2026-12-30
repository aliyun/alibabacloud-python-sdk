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
        # Specifies whether to disable audio processing. Valid values:
        # 
        # - true: Disables audio processing. The output file does not contain an audio stream.
        # - false: Does not disable audio processing.
        # Default value: false.
        self.disable_audio = disable_audio
        # The audio processing parameters. This parameter is invalid when the **TranscodeAudio** parameter is empty or **TranscodeAudio.Codec** is set to copy.
        # 
        # > This parameter is not supported when the API is GenerateVideoPlaylist.
        self.filter_audio = filter_audio
        # The list of audio stream index numbers in the source file to be processed. An empty value indicates that the audio stream with the smallest index number (the first audio stream) is processed. This is the default value. An index number greater than 100 indicates that all audio streams are processed.
        # 
        # - Example: `[0,1]` processes the audio streams with index numbers 0 and 1. `[1]` processes the audio stream with index number 1. `[101]` processes all audio streams.
        # 
        # > Only audio streams with existing index numbers are processed. If the audio stream corresponding to an index number does not exist, the index number is ignored.
        self.stream = stream
        # The audio transcoding parameters. An empty value indicates that audio processing is disabled and the output file does not contain an audio stream.
        # 
        # > Do not disable audio processing by setting this parameter to an empty value.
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
        # The audio bitrate. This parameter is mutually exclusive with the **Quality** parameter. Unit: bits per second (bps). Valid values: 1000 to 10000000.
        self.bitrate = bitrate
        # The audio bitrate option. Valid values:
        # 
        # - fixed: Always uses the specified target audio bitrate.
        # - adaptive: Uses the source audio bitrate if it is lower than the specified target audio bitrate.
        # - fall: Returns a failure if the source audio bitrate is lower than the specified target audio bitrate.
        # 
        # Default value:
        # - When the API is CreateMediaConvert, the default value is fixed.
        # - When the API is GenerateVideoPlaylist, the default value is adaptive.
        # 
        # > This parameter must be set together with the **Bitrate** parameter.
        self.bitrate_option = bitrate_option
        # The audio sampling bit depth. Valid values: 16 and 24.
        # >Notice: This parameter is valid only when **Codec** is set to flac.
        self.bits_per_sample = bits_per_sample
        # The number of audio channels. By default, the number of channels in the source audio is retained. Valid values: 1 to 8.
        # 
        # > The number of supported channels varies by format. mp3 supports only mono and stereo. ac3 supports up to 6 channels (5.1). amr supports only mono.
        self.channel = channel
        # The audio encoding format. Valid values:
        # 
        # - When the API is CreateMediaConvert: copy (default), mp3, vorbis, aac, flac, ac3, opus, and amr.
        # - When the API is GenerateVideoPlaylist: aac (default).
        # 
        # > When this parameter is set to copy, the audio streams to be processed are directly copied to the output file. In this case, the other parameters under **TranscodeAudio** are invalid. The copy value cannot be used for audio concatenation and is typically used in remuxing scenarios.
        self.codec = codec
        # The audio quality. This parameter is mutually exclusive with the **Bitrate** parameter. Valid values: 0 to 100. A larger value indicates higher quality.
        self.quality = quality
        # The audio sampling rate. Unit: Hz. By default, the sampling rate of the source audio is retained. Valid values: 8000, 12025, 12000, 16000, 22050, 24000, 32000, 44100, 48000, 64000, 88200, and 96000.
        # 
        # > The supported sampling rates vary by format. mp3 supports only 48 kHz and below. opus supports 8 kHz, 12 kHz, 16 kHz, 24 kHz, and 48 kHz. ac3 supports 32 kHz, 44.1 kHz, and 48 kHz. amr supports only 8 kHz and 16 kHz.
        self.sample_rate = sample_rate
        # The audio sampling rate option. Valid values:
        # 
        # - fixed: Always uses the specified target audio sampling rate.
        # - adaptive: Uses the source audio sampling rate if it is lower than the specified target audio sampling rate.
        # - fall: Returns a failure if the source audio sampling rate is lower than the specified target audio sampling rate.
        # 
        # Default value:
        # - When the API is CreateMediaConvert, the default value is fixed.
        # - When the API is GenerateVideoPlaylist, the default value is adaptive.
        # 
        # > This parameter must be set together with the **SampleRate** parameter.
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
        # Specifies whether to mix all audio tracks into a single track. Valid values:
        # 
        # - false: No.
        # 
        # - true: Yes.
        # Default value: false.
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

