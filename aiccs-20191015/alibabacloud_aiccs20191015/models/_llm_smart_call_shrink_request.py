# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class LlmSmartCallShrinkRequest(DaraModel):
    def __init__(
        self,
        application_code: str = None,
        biz_param_shrink: str = None,
        called_number: str = None,
        caller_number: str = None,
        customer_line_code: str = None,
        extension: str = None,
        out_id: str = None,
        prompt_param_shrink: str = None,
        session_timeout: int = None,
        start_word_param_shrink: str = None,
        tts_speed: int = None,
        tts_voice_code: str = None,
        tts_volume: int = None,
    ):
        # The application code of the large language model. You can view the code on the [Large Model Application Management](https://aiccs.console.aliyun.com/engine/llmApp) page.
        # 
        # This parameter is required.
        self.application_code = application_code
        # The custom business parameters. When you call this API, you can pass custom parameters to the large language model gateway. When the large language model gateway requests the customer model, this parameter is passed to the customer model.
        # 
        # - [Model Studio workflow application: Parameter passing](https://www.alibabacloud.com/help/en/model-studio/invoke-workflow-application/#6e644d5a7b3ia). Example: `biz_params = {"city": "Hangzhou"}`
        # 
        # - [Model Studio agent application: Pass custom parameters](https://www.alibabacloud.com/help/en/model-studio/call-single-agent-application/#b774db7cdc0aa). Example:
        # `
        # biz_params = {
        #   "user_prompt_params": "{\"city\":\"Beijing\"}"
        # }
        # `
        self.biz_param_shrink = biz_param_shrink
        # The called number that receives the intelligent outbound call.
        # 
        # This parameter is required.
        self.called_number = called_number
        # The caller number. This parameter is required and supports only numbers in the Chinese mainland. Go to the [Real Number Management](https://dyvmsnext.console.aliyun.com/number/list/normal) page of Voice Messaging to view the number.
        # 
        # > 
        # > - If you use a self-owned line, you must pass the number of the self-owned line.
        self.caller_number = caller_number
        # The code of the customer-owned line.
        # > 
        # > - If you need to use a customer-owned line, contact operations to enable this feature. After the customer-owned line is approved, a line code is returned. If no code is returned, do not specify a value.
        self.customer_line_code = customer_line_code
        # The extension number of the X number, which cannot exceed 5 digits.
        # 
        # >Notice: This parameter is required only in AXN extension number mode. If no extension number exists, do not specify this parameter.
        self.extension = extension
        # The ID reserved for the caller. This ID is returned to the caller in the receipt message and passed to the customer model when the large language model gateway requests the customer model. The length ranges from 1 to 15 bytes.
        self.out_id = out_id
        # The prompt variables. Go to the [Large Model Application Management](https://aiccs.console.aliyun.com/engine/llmApp) page and click Details to view the prompt variables that you created.
        self.prompt_param_shrink = prompt_param_shrink
        # The maximum call duration. The call is automatically disconnected after the timeout period. Unit: seconds.
        # >
        # >- Maximum value: 3600.
        # >- Minimum value: 600.
        self.session_timeout = session_timeout
        # The greeting variables. Go to the [Large Model Application Management](https://aiccs.console.aliyun.com/engine/llmApp) page and click Details to view the greeting variables of the large language model that you created.
        self.start_word_param_shrink = start_word_param_shrink
        # The speech rate for TTS playback.
        # 
        # > 
        # > - Valid values: -200 to 200. Default value: 0.
        # > - If you do not specify a value, the speech rate configured for the large language model application is used by default.
        self.tts_speed = tts_speed
        # The voice code for TTS playback.
        # 
        # > 
        # > - If you do not specify a value, the voice code configured for the large language model application is used by default.
        # > - You can call the [ListAvailableTts](https://help.aliyun.com/document_detail/2926668.html) operation to query all voice codes.
        self.tts_voice_code = tts_voice_code
        # The volume for TTS playback.
        # > 
        # > - Valid values: 0 to 100. Default value: 0.
        # > - If you do not specify a value, the volume configured for the large language model application is used by default.
        self.tts_volume = tts_volume

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.application_code is not None:
            result['ApplicationCode'] = self.application_code

        if self.biz_param_shrink is not None:
            result['BizParam'] = self.biz_param_shrink

        if self.called_number is not None:
            result['CalledNumber'] = self.called_number

        if self.caller_number is not None:
            result['CallerNumber'] = self.caller_number

        if self.customer_line_code is not None:
            result['CustomerLineCode'] = self.customer_line_code

        if self.extension is not None:
            result['Extension'] = self.extension

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.prompt_param_shrink is not None:
            result['PromptParam'] = self.prompt_param_shrink

        if self.session_timeout is not None:
            result['SessionTimeout'] = self.session_timeout

        if self.start_word_param_shrink is not None:
            result['StartWordParam'] = self.start_word_param_shrink

        if self.tts_speed is not None:
            result['TtsSpeed'] = self.tts_speed

        if self.tts_voice_code is not None:
            result['TtsVoiceCode'] = self.tts_voice_code

        if self.tts_volume is not None:
            result['TtsVolume'] = self.tts_volume

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplicationCode') is not None:
            self.application_code = m.get('ApplicationCode')

        if m.get('BizParam') is not None:
            self.biz_param_shrink = m.get('BizParam')

        if m.get('CalledNumber') is not None:
            self.called_number = m.get('CalledNumber')

        if m.get('CallerNumber') is not None:
            self.caller_number = m.get('CallerNumber')

        if m.get('CustomerLineCode') is not None:
            self.customer_line_code = m.get('CustomerLineCode')

        if m.get('Extension') is not None:
            self.extension = m.get('Extension')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('PromptParam') is not None:
            self.prompt_param_shrink = m.get('PromptParam')

        if m.get('SessionTimeout') is not None:
            self.session_timeout = m.get('SessionTimeout')

        if m.get('StartWordParam') is not None:
            self.start_word_param_shrink = m.get('StartWordParam')

        if m.get('TtsSpeed') is not None:
            self.tts_speed = m.get('TtsSpeed')

        if m.get('TtsVoiceCode') is not None:
            self.tts_voice_code = m.get('TtsVoiceCode')

        if m.get('TtsVolume') is not None:
            self.tts_volume = m.get('TtsVolume')

        return self

