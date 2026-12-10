# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AiccsSmartCallRequest(DaraModel):
    def __init__(
        self,
        action_code_break: bool = None,
        action_code_time_break: int = None,
        asr_als_am_id: str = None,
        asr_base_id: str = None,
        asr_model_id: str = None,
        asr_vocabulary_id: str = None,
        background_file_code: str = None,
        background_speed: int = None,
        background_volume: int = None,
        called_number: str = None,
        called_show_number: str = None,
        dynamic_id: str = None,
        early_media_asr: bool = None,
        enable_itn: bool = None,
        mute_time: int = None,
        out_id: str = None,
        owner_id: int = None,
        pause_time: int = None,
        play_times: int = None,
        prod_code: str = None,
        record_flag: bool = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        session_timeout: int = None,
        speed: int = None,
        tts_conf: bool = None,
        tts_speed: int = None,
        tts_style: str = None,
        tts_volume: int = None,
        voice_code: str = None,
        voice_code_param: str = None,
        volume: int = None,
    ):
        # Specifies whether the opening audio file can be interrupted. Default value: **true**, which indicates that the opening audio file can be interrupted.
        self.action_code_break = action_code_break
        # The continuous speaking duration of the user that triggers an interruption. This parameter takes effect only when ActionCodeBreak is set to **true**. Unit: milliseconds.
        self.action_code_time_break = action_code_time_break
        # The ID of the acoustic model.
        self.asr_als_am_id = asr_als_am_id
        # The ASR foundation model. Valid values:
        # 
        # - **customer_service_8k**: Mandarin.
        # - **dialect_customer_service_8k**: Heavy accent.
        # 
        # > - When you call the **SendCcoSmartCall** operation, you must specify the ASR model to use. We recommend that you specify either **asrModelId** or **AsrBaseId**.
        # - If you specify only **asrModelId**, the specified ASR model is used.
        # - If you specify only **AsrBaseId**, the specified ASR foundation model is used.
        # - If you specify neither, the default ASR foundation model is used. The default value of **AsrBaseId** is **customer_service_8k**, which indicates the ASR Mandarin foundation model.
        # - If you specify both, make sure that they correctly correspond to each other.
        self.asr_base_id = asr_base_id
        # The ID of the automatic speech recognition (ASR) model. You can view the ASR model ID on the [ASR Model Management page](https://aiccs.console.aliyun.com/sentence/model/private?spm=a2c4g.11186623.0.0.7f9b2964fYSGv4).
        self.asr_model_id = asr_model_id
        # The ID of the hot word. You can view the ASR hot word ID on the [ASR Hot Word Management page](https://aiccs.console.aliyun.com/sentence/vocab?spm=a2c4g.11186623.0.0.7f9bf965IKBpsi).
        self.asr_vocabulary_id = asr_vocabulary_id
        # The ID of the background audio file played when the user talks to the robot.
        # 
        # You can log on to the [Artificial Intelligence Cloud Call Service console](https://aiccs.console.aliyun.com/overview), choose **Intelligent Interaction > Voice File Management**, and click **Details** to view the corresponding voice ID.
        self.background_file_code = background_file_code
        # This parameter is not supported.
        self.background_speed = background_speed
        # This parameter is not supported.
        self.background_volume = background_volume
        # The called number. Only phone numbers in the Chinese mainland are supported.
        # 
        # This parameter is required.
        self.called_number = called_number
        # The caller ID displayed to the called party. It must be a purchased phone number.
        # 
        # You can log on to the [Contact Center console](https://aiccs.console.aliyun.com/overview?spm=a2c4g.11186623.0.0.7f9bf9658X6jte) to view purchased phone numbers.
        # 
        # This parameter is required.
        self.called_show_number = called_show_number
        # The dynamic extension ID reserved for the caller. This ID is returned in the callback URL and used as a development identifier for the customer.
        self.dynamic_id = dynamic_id
        # The early media speech recognition identifier. If you set this parameter to **true**, the reason why the call is not answered is recorded. Default value: **false**, which indicates that this feature is disabled.
        # 
        # > To enable the early media speech recognition identifier, manually set this parameter to **true**.
        self.early_media_asr = early_media_asr
        # Specifies whether to perform inverse text normalization (ITN) in post-processing.
        # 
        # > If you set this parameter to **true**, Chinese numerals are converted to Arabic numerals in the output. Default value: **false**.
        self.enable_itn = enable_itn
        # The mute duration. This parameter specifies how long a user remains silent before the call ends. Unit: milliseconds. Valid values: **1000** to **20000**.
        # 
        # - If the specified value is out of the valid range, the default value **10000** is used.
        # - This parameter can be dynamically set during the call. The last setting takes effect.
        self.mute_time = mute_time
        # The ID reserved for the caller. This ID is returned to the caller in the receipt message. The value must be a string and 1 to 15 bytes in length.
        self.out_id = out_id
        self.owner_id = owner_id
        # The pause duration. This parameter specifies how long a user pauses to indicate the end of a sentence. Unit: milliseconds. Valid values: **300** to **1200**.
        # 
        # - If the specified value is out of the valid range, the default value **800** is used.
        # - Only the first setting takes effect. Subsequent settings are invalid.
        self.pause_time = pause_time
        # This parameter is not supported.
        self.play_times = play_times
        # The product name. Default value: **aiccs**.
        self.prod_code = prod_code
        # Specifies whether to record the call.
        self.record_flag = record_flag
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The maximum call duration. Unit: seconds. The call is automatically hung up after the timeout.
        self.session_timeout = session_timeout
        # This parameter is not supported.
        self.speed = speed
        # Specifies whether to set TTS voice parameters.
        # - If you set this parameter to **true**, you must set the voice style by using the TtsStyle, TtsVolume, and TtsSpeed parameters.
        # - If you set this parameter to **false**, you do not need to set the related parameters. Even if you set them, they do not take effect.
        self.tts_conf = tts_conf
        # The speech rate used when TTS variables are played. Valid values: **-200** to **200**. Default value: **0**.
        self.tts_speed = tts_speed
        # The voice style used when TTS variables are played. Default value: **xiaoyun**. For more information about specific styles, see the voice style list.
        self.tts_style = tts_style
        # The volume used when TTS variables are played. Valid values: **0** to **100**. Default value: **0**.
        self.tts_volume = tts_volume
        # The audio file played during intelligent outbound calls. Network files and text-to-speech (TTS) are supported. You can mix multiple files and TTS parameters, separated by commas (,). The replacement values for TTS parameters are specified in **VoiceCodeParam**.
        # 
        # - If the audio file is a network file: Set VoiceCode to the URL of an audio file that allows public network access. We recommend that you use audio files in WAV format with a sampling frequency of 8,000 Hz or 16,000 Hz.
        # - If the audio file is TTS: Set VoiceCode to a variable name such as $name$, and specify the Settings for the content corresponding to the variable in VoiceCodeParam.
        # 
        # This parameter is required.
        self.voice_code = voice_code
        # The string passed for TTS parameters in JSON format. It must correspond to the TTS parameters in VoiceCode.
        self.voice_code_param = voice_code_param
        # The volume of the user audio played. Valid values: **-4** to **4**. We recommend that you set this parameter to **1**.
        self.volume = volume

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_code_break is not None:
            result['ActionCodeBreak'] = self.action_code_break

        if self.action_code_time_break is not None:
            result['ActionCodeTimeBreak'] = self.action_code_time_break

        if self.asr_als_am_id is not None:
            result['AsrAlsAmId'] = self.asr_als_am_id

        if self.asr_base_id is not None:
            result['AsrBaseId'] = self.asr_base_id

        if self.asr_model_id is not None:
            result['AsrModelId'] = self.asr_model_id

        if self.asr_vocabulary_id is not None:
            result['AsrVocabularyId'] = self.asr_vocabulary_id

        if self.background_file_code is not None:
            result['BackgroundFileCode'] = self.background_file_code

        if self.background_speed is not None:
            result['BackgroundSpeed'] = self.background_speed

        if self.background_volume is not None:
            result['BackgroundVolume'] = self.background_volume

        if self.called_number is not None:
            result['CalledNumber'] = self.called_number

        if self.called_show_number is not None:
            result['CalledShowNumber'] = self.called_show_number

        if self.dynamic_id is not None:
            result['DynamicId'] = self.dynamic_id

        if self.early_media_asr is not None:
            result['EarlyMediaAsr'] = self.early_media_asr

        if self.enable_itn is not None:
            result['EnableITN'] = self.enable_itn

        if self.mute_time is not None:
            result['MuteTime'] = self.mute_time

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pause_time is not None:
            result['PauseTime'] = self.pause_time

        if self.play_times is not None:
            result['PlayTimes'] = self.play_times

        if self.prod_code is not None:
            result['ProdCode'] = self.prod_code

        if self.record_flag is not None:
            result['RecordFlag'] = self.record_flag

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.session_timeout is not None:
            result['SessionTimeout'] = self.session_timeout

        if self.speed is not None:
            result['Speed'] = self.speed

        if self.tts_conf is not None:
            result['TtsConf'] = self.tts_conf

        if self.tts_speed is not None:
            result['TtsSpeed'] = self.tts_speed

        if self.tts_style is not None:
            result['TtsStyle'] = self.tts_style

        if self.tts_volume is not None:
            result['TtsVolume'] = self.tts_volume

        if self.voice_code is not None:
            result['VoiceCode'] = self.voice_code

        if self.voice_code_param is not None:
            result['VoiceCodeParam'] = self.voice_code_param

        if self.volume is not None:
            result['Volume'] = self.volume

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionCodeBreak') is not None:
            self.action_code_break = m.get('ActionCodeBreak')

        if m.get('ActionCodeTimeBreak') is not None:
            self.action_code_time_break = m.get('ActionCodeTimeBreak')

        if m.get('AsrAlsAmId') is not None:
            self.asr_als_am_id = m.get('AsrAlsAmId')

        if m.get('AsrBaseId') is not None:
            self.asr_base_id = m.get('AsrBaseId')

        if m.get('AsrModelId') is not None:
            self.asr_model_id = m.get('AsrModelId')

        if m.get('AsrVocabularyId') is not None:
            self.asr_vocabulary_id = m.get('AsrVocabularyId')

        if m.get('BackgroundFileCode') is not None:
            self.background_file_code = m.get('BackgroundFileCode')

        if m.get('BackgroundSpeed') is not None:
            self.background_speed = m.get('BackgroundSpeed')

        if m.get('BackgroundVolume') is not None:
            self.background_volume = m.get('BackgroundVolume')

        if m.get('CalledNumber') is not None:
            self.called_number = m.get('CalledNumber')

        if m.get('CalledShowNumber') is not None:
            self.called_show_number = m.get('CalledShowNumber')

        if m.get('DynamicId') is not None:
            self.dynamic_id = m.get('DynamicId')

        if m.get('EarlyMediaAsr') is not None:
            self.early_media_asr = m.get('EarlyMediaAsr')

        if m.get('EnableITN') is not None:
            self.enable_itn = m.get('EnableITN')

        if m.get('MuteTime') is not None:
            self.mute_time = m.get('MuteTime')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PauseTime') is not None:
            self.pause_time = m.get('PauseTime')

        if m.get('PlayTimes') is not None:
            self.play_times = m.get('PlayTimes')

        if m.get('ProdCode') is not None:
            self.prod_code = m.get('ProdCode')

        if m.get('RecordFlag') is not None:
            self.record_flag = m.get('RecordFlag')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SessionTimeout') is not None:
            self.session_timeout = m.get('SessionTimeout')

        if m.get('Speed') is not None:
            self.speed = m.get('Speed')

        if m.get('TtsConf') is not None:
            self.tts_conf = m.get('TtsConf')

        if m.get('TtsSpeed') is not None:
            self.tts_speed = m.get('TtsSpeed')

        if m.get('TtsStyle') is not None:
            self.tts_style = m.get('TtsStyle')

        if m.get('TtsVolume') is not None:
            self.tts_volume = m.get('TtsVolume')

        if m.get('VoiceCode') is not None:
            self.voice_code = m.get('VoiceCode')

        if m.get('VoiceCodeParam') is not None:
            self.voice_code_param = m.get('VoiceCodeParam')

        if m.get('Volume') is not None:
            self.volume = m.get('Volume')

        return self

