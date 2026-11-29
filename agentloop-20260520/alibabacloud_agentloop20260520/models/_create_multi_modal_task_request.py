# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class CreateMultiModalTaskRequest(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        args: Dict[str, Any] = None,
        arn: str = None,
        evaluator_ref: str = None,
        oss_region: str = None,
        prompt: str = None,
        task_name: str = None,
    ):
        # The AgentSpace name. It must be 3 to 63 characters in length and can contain only lowercase letters, digits, and hyphens. It must start and end with a letter or a digit.
        # 
        # This parameter is required.
        self.agent_space = agent_space
        # The input parameters for the evaluator. The keys are defined by the evaluator specified by evaluatorRef. Example for national subsidy image inspection: {"imageUrl":"https://example.com/label.jpg"}.
        # 
        # This parameter is required.
        self.args = args
        # The ARN of the role used to access OSS or SLS, such as acs:ram::<accountId>:role/<roleName>. It is used to derive the signature region.
        self.arn = arn
        # The name of the evaluator registered as a public API. If the evaluator is not registered, not exposed as a public API, or the current version is invalid, a 400 error is returned.
        # 
        # This parameter is required.
        self.evaluator_ref = evaluator_ref
        # The signature region when the media is stored in OSS or SLS, such as cn-hangzhou. This parameter is used only when the region cannot be determined from the URL itself.
        self.oss_region = oss_region
        # The evaluation prompt. If omitted, it is processed as an empty string. The maximum length is 2,000 characters, counted by Unicode code points.
        self.prompt = prompt
        # The task name, used to group multiple calls of the same business line in the console. If omitted or empty, agentloop-media-process is used. The maximum length is 128 characters. Control characters are not allowed.
        self.task_name = task_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.args is not None:
            result['args'] = self.args

        if self.arn is not None:
            result['arn'] = self.arn

        if self.evaluator_ref is not None:
            result['evaluatorRef'] = self.evaluator_ref

        if self.oss_region is not None:
            result['ossRegion'] = self.oss_region

        if self.prompt is not None:
            result['prompt'] = self.prompt

        if self.task_name is not None:
            result['taskName'] = self.task_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('args') is not None:
            self.args = m.get('args')

        if m.get('arn') is not None:
            self.arn = m.get('arn')

        if m.get('evaluatorRef') is not None:
            self.evaluator_ref = m.get('evaluatorRef')

        if m.get('ossRegion') is not None:
            self.oss_region = m.get('ossRegion')

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        return self

