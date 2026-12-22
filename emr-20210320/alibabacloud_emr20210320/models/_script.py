# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_emr20210320 import models as main_models
from darabonba.model import DaraModel

class Script(DaraModel):
    def __init__(
        self,
        execution_fail_strategy: str = None,
        execution_moment: str = None,
        node_selector: main_models.NodeSelector = None,
        priority: int = None,
        script_args: str = None,
        script_name: str = None,
        script_path: str = None,
    ):
        # The execution failure policy. Valid values:
        # - FAILED_CONTINUE: Does not block cluster creation or cluster scaling upon failure.
        # - FAILED_BLOCK: Blocks cluster creation or cluster scaling upon failure.
        self.execution_fail_strategy = execution_fail_strategy
        # The execution timing of the script. Valid values:
        # - BEFORE_INSTALL: Before the application is installed.
        # - BEFORE_START: Before the application is started.
        # - AFTER_STARTED: After the application is started.
        self.execution_moment = execution_moment
        # The node selector.
        # 
        # This parameter is required.
        self.node_selector = node_selector
        # > **[Deprecated]** Scripts are executed in the order in which they are defined.
        self.priority = priority
        # The execution parameters of the script. Optional.
        self.script_args = script_args
        # The name of the script. Required. The name must be 1 to 64 characters in length and must start with a letter or a Chinese character. It cannot start with http:// or https://. It can contain Chinese characters, English letters, digits, underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.script_name = script_name
        # The OSS path of the script. Required. Must start with oss://.
        # 
        # This parameter is required.
        self.script_path = script_path

    def validate(self):
        if self.node_selector:
            self.node_selector.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.execution_fail_strategy is not None:
            result['ExecutionFailStrategy'] = self.execution_fail_strategy

        if self.execution_moment is not None:
            result['ExecutionMoment'] = self.execution_moment

        if self.node_selector is not None:
            result['NodeSelector'] = self.node_selector.to_map()

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.script_args is not None:
            result['ScriptArgs'] = self.script_args

        if self.script_name is not None:
            result['ScriptName'] = self.script_name

        if self.script_path is not None:
            result['ScriptPath'] = self.script_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExecutionFailStrategy') is not None:
            self.execution_fail_strategy = m.get('ExecutionFailStrategy')

        if m.get('ExecutionMoment') is not None:
            self.execution_moment = m.get('ExecutionMoment')

        if m.get('NodeSelector') is not None:
            temp_model = main_models.NodeSelector()
            self.node_selector = temp_model.from_map(m.get('NodeSelector'))

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('ScriptArgs') is not None:
            self.script_args = m.get('ScriptArgs')

        if m.get('ScriptName') is not None:
            self.script_name = m.get('ScriptName')

        if m.get('ScriptPath') is not None:
            self.script_path = m.get('ScriptPath')

        return self

