# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class UpdateAIAgentInstanceRequest(DaraModel):
    def __init__(
        self,
        agent_config: main_models.AIAgentConfig = None,
        instance_id: str = None,
        template_config: main_models.AIAgentTemplateConfig = None,
        user_data: str = None,
    ):
        # The agent configuration to be updated. This configuration is merged with the configuration used to start the instance. For more information, see the AIAgentConfig definition. The following parameters in AIAgentTemplateConfig can be updated:
        # 
        # - VoiceId
        # 
        # - EnableVoiceInterrupt
        # - Greeting
        # 
        # - Volume
        # 
        # - EnablePushToTalk
        # - UseVoiceprint
        # 
        # - BailianAppParams
        self.agent_config = agent_config
        # The agent instance ID.
        # 
        # > The InstanceId is the unique ID returned after the agent instance is successfully started. For more information about the API operations used to start an agent, see [StartAIAgentInstance](https://help.aliyun.com/document_detail/2846201.html) and [GenerateAIAgentCall](https://help.aliyun.com/document_detail/2846209.html).
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # > **[Deprecated]** Agent template configuration. Use the AgentConfig field instead.
        # 
        # The agent configuration to be updated. This configuration is merged with the configuration used to start the instance. For more information, see the [AIAgentTemplateConfig](https://help.aliyun.com/document_detail/2846193.html) definition.
        # The following parameters in AIAgentTemplateConfig can be updated:
        # 
        # - VoiceId (Voice ID)
        # 
        # - EnableVoiceInterrupt (Voice interruption)
        # 
        # - Greeting (Greeting)
        # 
        # - Volume (Volume)
        # 
        # - EnablePushToTalk (Push-to-talk)
        # 
        # - UseVoiceprint (Voiceprint)
        # 
        # - AsrMaxSilence (Maximum ASR silence duration)
        self.template_config = template_config
        # The custom user data.
        self.user_data = user_data

    def validate(self):
        if self.agent_config:
            self.agent_config.validate()
        if self.template_config:
            self.template_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_config is not None:
            result['AgentConfig'] = self.agent_config.to_map()

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.template_config is not None:
            result['TemplateConfig'] = self.template_config.to_map()

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentConfig') is not None:
            temp_model = main_models.AIAgentConfig()
            self.agent_config = temp_model.from_map(m.get('AgentConfig'))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('TemplateConfig') is not None:
            temp_model = main_models.AIAgentTemplateConfig()
            self.template_config = temp_model.from_map(m.get('TemplateConfig'))

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

