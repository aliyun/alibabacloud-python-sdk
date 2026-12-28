# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class GetRLFlowAnalysisResponseBody(DaraModel):
    def __init__(
        self,
        eval_only: bool = None,
        found: bool = None,
        funnel: List[main_models.RLFlowFunnelStage] = None,
        inflight_by_milestone: List[main_models.RLFlowMilestoneCount] = None,
        job_id: str = None,
        mega_step_offset: int = None,
        now_ms: int = None,
        request_id: str = None,
        sankey: main_models.RLFlowSankey = None,
        step_source: str = None,
        steps: List[main_models.RLFlowStep] = None,
        stuck: List[main_models.RLFlowStuckItem] = None,
        totals: main_models.RLFlowTotals = None,
        transitions: List[main_models.RLFlowTransition] = None,
        turns: main_models.RLFlowTurns = None,
        waste: main_models.RLFlowWaste = None,
    ):
        # Indicates whether the result uses the evaluation process. If TrajectoryKind is set to eval, this parameter is true even if no matching trajectories are found. If TrajectoryKind is omitted or left empty, this parameter is true only when the query window contains only evaluation trajectories.
        self.eval_only = eval_only
        # Indicates whether trajectory data exists within the window.
        self.found = found
        # The trajectory flow funnel with six levels: traj, dispatch, run, push, selected, and trained.
        self.funnel = funnel
        # The count of in-flight trajectories by milestone, sorted by Count in descending order.
        self.inflight_by_milestone = inflight_by_milestone
        # The job ID.
        self.job_id = job_id
        # The offset of the Megatron global_step relative to the FORM_BATCH batch_id. Valid values: 0 and 1.
        self.mega_step_offset = mega_step_offset
        # The server observation time in milliseconds, calculated as min(EndTime, now). This is the baseline for calculating in-flight idle time.
        self.now_ms = now_ms
        # The request ID.
        self.request_id = request_id
        # The Sankey diagram.
        self.sankey = sankey
        # The time source for steps. A value of progress indicates that the time is obtained from the step markers in the node logs. A value of trace indicates that the time is aligned with the global_step in the trace. An empty value indicates that no step data is available.
        self.step_source = step_source
        # The step production-consumption view.
        self.steps = steps
        # The top 100 in-flight bottlenecks sorted by IdleSec in descending order.
        self.stuck = stuck
        # The total statistics.
        self.totals = totals
        # The percentile statistics for the duration in seconds of eight stages.
        self.transitions = transitions
        # The generation turn distribution.
        self.turns = turns
        # The oversampling waste.
        self.waste = waste

    def validate(self):
        if self.funnel:
            for v1 in self.funnel:
                 if v1:
                    v1.validate()
        if self.inflight_by_milestone:
            for v1 in self.inflight_by_milestone:
                 if v1:
                    v1.validate()
        if self.sankey:
            self.sankey.validate()
        if self.steps:
            for v1 in self.steps:
                 if v1:
                    v1.validate()
        if self.stuck:
            for v1 in self.stuck:
                 if v1:
                    v1.validate()
        if self.totals:
            self.totals.validate()
        if self.transitions:
            for v1 in self.transitions:
                 if v1:
                    v1.validate()
        if self.turns:
            self.turns.validate()
        if self.waste:
            self.waste.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.eval_only is not None:
            result['EvalOnly'] = self.eval_only

        if self.found is not None:
            result['Found'] = self.found

        result['Funnel'] = []
        if self.funnel is not None:
            for k1 in self.funnel:
                result['Funnel'].append(k1.to_map() if k1 else None)

        result['InflightByMilestone'] = []
        if self.inflight_by_milestone is not None:
            for k1 in self.inflight_by_milestone:
                result['InflightByMilestone'].append(k1.to_map() if k1 else None)

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.mega_step_offset is not None:
            result['MegaStepOffset'] = self.mega_step_offset

        if self.now_ms is not None:
            result['NowMs'] = self.now_ms

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.sankey is not None:
            result['Sankey'] = self.sankey.to_map()

        if self.step_source is not None:
            result['StepSource'] = self.step_source

        result['Steps'] = []
        if self.steps is not None:
            for k1 in self.steps:
                result['Steps'].append(k1.to_map() if k1 else None)

        result['Stuck'] = []
        if self.stuck is not None:
            for k1 in self.stuck:
                result['Stuck'].append(k1.to_map() if k1 else None)

        if self.totals is not None:
            result['Totals'] = self.totals.to_map()

        result['Transitions'] = []
        if self.transitions is not None:
            for k1 in self.transitions:
                result['Transitions'].append(k1.to_map() if k1 else None)

        if self.turns is not None:
            result['Turns'] = self.turns.to_map()

        if self.waste is not None:
            result['Waste'] = self.waste.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EvalOnly') is not None:
            self.eval_only = m.get('EvalOnly')

        if m.get('Found') is not None:
            self.found = m.get('Found')

        self.funnel = []
        if m.get('Funnel') is not None:
            for k1 in m.get('Funnel'):
                temp_model = main_models.RLFlowFunnelStage()
                self.funnel.append(temp_model.from_map(k1))

        self.inflight_by_milestone = []
        if m.get('InflightByMilestone') is not None:
            for k1 in m.get('InflightByMilestone'):
                temp_model = main_models.RLFlowMilestoneCount()
                self.inflight_by_milestone.append(temp_model.from_map(k1))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('MegaStepOffset') is not None:
            self.mega_step_offset = m.get('MegaStepOffset')

        if m.get('NowMs') is not None:
            self.now_ms = m.get('NowMs')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Sankey') is not None:
            temp_model = main_models.RLFlowSankey()
            self.sankey = temp_model.from_map(m.get('Sankey'))

        if m.get('StepSource') is not None:
            self.step_source = m.get('StepSource')

        self.steps = []
        if m.get('Steps') is not None:
            for k1 in m.get('Steps'):
                temp_model = main_models.RLFlowStep()
                self.steps.append(temp_model.from_map(k1))

        self.stuck = []
        if m.get('Stuck') is not None:
            for k1 in m.get('Stuck'):
                temp_model = main_models.RLFlowStuckItem()
                self.stuck.append(temp_model.from_map(k1))

        if m.get('Totals') is not None:
            temp_model = main_models.RLFlowTotals()
            self.totals = temp_model.from_map(m.get('Totals'))

        self.transitions = []
        if m.get('Transitions') is not None:
            for k1 in m.get('Transitions'):
                temp_model = main_models.RLFlowTransition()
                self.transitions.append(temp_model.from_map(k1))

        if m.get('Turns') is not None:
            temp_model = main_models.RLFlowTurns()
            self.turns = temp_model.from_map(m.get('Turns'))

        if m.get('Waste') is not None:
            temp_model = main_models.RLFlowWaste()
            self.waste = temp_model.from_map(m.get('Waste'))

        return self

