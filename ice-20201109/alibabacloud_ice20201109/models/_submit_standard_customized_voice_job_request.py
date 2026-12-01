# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitStandardCustomizedVoiceJobRequest(DaraModel):
    def __init__(
        self,
        audios: str = None,
        authentication: str = None,
        demo_audio_media_url: str = None,
        gender: str = None,
        voice_name: str = None,
    ):
        # The list of media asset IDs for training audio materials. Separate multiple media asset IDs with commas (,).
        # 
        # >Notice: The total duration of all materials must be between 15 and 30 minutes, and the duration of each individual material must be greater than 1 minute.
        self.audios = audios
        # The media asset ID of the authentication audio. Upload an audio clip to verify your identity. The task fails if the voiceprint does not match the training audio.
        # >Notice: Read and record the following statement clearly: I confirm that I am initiating voice cloning customization. The training audio is provided by me. I commit to being responsible for the customized content and guarantee that no illegal or non-compliant content will be created.
        self.authentication = authentication
        # The audio output address for the sample.  
        # - If you specify this parameter, a sample audio file is generated at the specified OSS address after training succeeds.  
        # - If you do not specify this parameter, no sample audio is generated.
        # >Notice: The address must be a valid public OSS URL under your account.
        self.demo_audio_media_url = demo_audio_media_url
        # The gender. Valid values:
        # 
        # - female
        # - male
        self.gender = gender
        # The voice name. The name can be up to 32 characters in length.
        self.voice_name = voice_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audios is not None:
            result['Audios'] = self.audios

        if self.authentication is not None:
            result['Authentication'] = self.authentication

        if self.demo_audio_media_url is not None:
            result['DemoAudioMediaURL'] = self.demo_audio_media_url

        if self.gender is not None:
            result['Gender'] = self.gender

        if self.voice_name is not None:
            result['VoiceName'] = self.voice_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Audios') is not None:
            self.audios = m.get('Audios')

        if m.get('Authentication') is not None:
            self.authentication = m.get('Authentication')

        if m.get('DemoAudioMediaURL') is not None:
            self.demo_audio_media_url = m.get('DemoAudioMediaURL')

        if m.get('Gender') is not None:
            self.gender = m.get('Gender')

        if m.get('VoiceName') is not None:
            self.voice_name = m.get('VoiceName')

        return self

