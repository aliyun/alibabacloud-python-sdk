# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RunPipelineResponseBody(DaraModel):
    def __init__(
        self,
        agent_space_name: str = None,
        pipeline_name: str = None,
        request_id: str = None,
        run_id: str = None,
        status: str = None,
        trigger_type: str = None,
    ):
        # The name of the AgentSpace where the pipeline is located.
        self.agent_space_name = agent_space_name
        # The name of the pipeline.
        self.pipeline_name = pipeline_name
        # The request ID used to locate the request during troubleshooting.
        self.request_id = request_id
        # The ID of the run created by this trigger.
        self.run_id = run_id
        # The current status of the run. The status is typically Pending after the run is enqueued.
        self.status = status
        # The trigger type. A standard run returns RunOnce, and a historical backfill returns Backfill. If a retry uses the same client token, the trigger type of the original run is returned.
        self.trigger_type = trigger_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space_name is not None:
            result['agentSpaceName'] = self.agent_space_name

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.status is not None:
            result['status'] = self.status

        if self.trigger_type is not None:
            result['triggerType'] = self.trigger_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpaceName') is not None:
            self.agent_space_name = m.get('agentSpaceName')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('triggerType') is not None:
            self.trigger_type = m.get('triggerType')

        return self

