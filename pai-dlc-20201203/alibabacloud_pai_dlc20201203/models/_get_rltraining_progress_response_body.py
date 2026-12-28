# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class GetRLTrainingProgressResponseBody(DaraModel):
    def __init__(
        self,
        buffer: main_models.RLProgressBuffer = None,
        config: main_models.RLProgressConfig = None,
        eval: main_models.RLProgressEval = None,
        fatal: List[main_models.RLProgressFatal] = None,
        found: bool = None,
        health_ok: bool = None,
        job_id: str = None,
        last_log_time: int = None,
        phase: str = None,
        phase_time: int = None,
        request_id: str = None,
        rollout: main_models.RLProgressRollout = None,
        server_now: int = None,
        slow: main_models.RLProgressSlow = None,
        stages: main_models.RLProgressStages = None,
        step: main_models.RLProgressStep = None,
        throughput: float = None,
        train_mode: str = None,
        trainer: main_models.RLProgressTrainer = None,
    ):
        # The readiness of the data buffer. The ETA is estimated by using the rollout completion rate as a proxy.
        self.buffer = buffer
        # The parsing result of the training configuration dump. Unparsed fields are empty.
        self.config = config
        # The readiness of the eval buffer (tag=-1).
        self.eval = eval
        # The fatal errors. A maximum of 5 errors are returned, and sandbox business noise is excluded.
        self.fatal = fatal
        # Indicates whether master-0 has logs within the query window. If the value is false, other fields use default values.
        self.found = found
        # Indicates whether no fatal errors are found. The value is true if the Fatal field is empty.
        self.health_ok = health_ok
        # The job ID.
        self.job_id = job_id
        # The time of the last log in UNIX seconds.
        self.last_log_time = last_log_time
        # The original text of the latest trainer phase marker.
        self.phase = phase
        # The time of the phase marker in UNIX seconds, used by the frontend to calculate the dwell time.
        self.phase_time = phase_time
        # The request ID.
        self.request_id = request_id
        # The rollout throughput.
        self.rollout = rollout
        # The current server time in UNIX seconds, used by the frontend to calculate the time elapsed since the last log.
        self.server_now = server_now
        # The soft alerts for slow inference. A maximum of 20 details are returned.
        self.slow = slow
        # The phase pipeline.
        self.stages = stages
        # The step progress. Pace is calculated by the difference between two adjacent step markers. ETA = (Total - Current) × Pace.
        self.step = step
        # The latest generation throughput in tokens per second.
        self.throughput = throughput
        # The training mode. Valid values: disagg (decoupled training and inference), colocate (co-located training and inference), or an empty string (unrecognized).
        self.train_mode = train_mode
        # The internal status of the trainer, including mini-batch, micro-batch, and parameter synchronization.
        self.trainer = trainer

    def validate(self):
        if self.buffer:
            self.buffer.validate()
        if self.config:
            self.config.validate()
        if self.eval:
            self.eval.validate()
        if self.fatal:
            for v1 in self.fatal:
                 if v1:
                    v1.validate()
        if self.rollout:
            self.rollout.validate()
        if self.slow:
            self.slow.validate()
        if self.stages:
            self.stages.validate()
        if self.step:
            self.step.validate()
        if self.trainer:
            self.trainer.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.buffer is not None:
            result['Buffer'] = self.buffer.to_map()

        if self.config is not None:
            result['Config'] = self.config.to_map()

        if self.eval is not None:
            result['Eval'] = self.eval.to_map()

        result['Fatal'] = []
        if self.fatal is not None:
            for k1 in self.fatal:
                result['Fatal'].append(k1.to_map() if k1 else None)

        if self.found is not None:
            result['Found'] = self.found

        if self.health_ok is not None:
            result['HealthOk'] = self.health_ok

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.last_log_time is not None:
            result['LastLogTime'] = self.last_log_time

        if self.phase is not None:
            result['Phase'] = self.phase

        if self.phase_time is not None:
            result['PhaseTime'] = self.phase_time

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.rollout is not None:
            result['Rollout'] = self.rollout.to_map()

        if self.server_now is not None:
            result['ServerNow'] = self.server_now

        if self.slow is not None:
            result['Slow'] = self.slow.to_map()

        if self.stages is not None:
            result['Stages'] = self.stages.to_map()

        if self.step is not None:
            result['Step'] = self.step.to_map()

        if self.throughput is not None:
            result['Throughput'] = self.throughput

        if self.train_mode is not None:
            result['TrainMode'] = self.train_mode

        if self.trainer is not None:
            result['Trainer'] = self.trainer.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Buffer') is not None:
            temp_model = main_models.RLProgressBuffer()
            self.buffer = temp_model.from_map(m.get('Buffer'))

        if m.get('Config') is not None:
            temp_model = main_models.RLProgressConfig()
            self.config = temp_model.from_map(m.get('Config'))

        if m.get('Eval') is not None:
            temp_model = main_models.RLProgressEval()
            self.eval = temp_model.from_map(m.get('Eval'))

        self.fatal = []
        if m.get('Fatal') is not None:
            for k1 in m.get('Fatal'):
                temp_model = main_models.RLProgressFatal()
                self.fatal.append(temp_model.from_map(k1))

        if m.get('Found') is not None:
            self.found = m.get('Found')

        if m.get('HealthOk') is not None:
            self.health_ok = m.get('HealthOk')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('LastLogTime') is not None:
            self.last_log_time = m.get('LastLogTime')

        if m.get('Phase') is not None:
            self.phase = m.get('Phase')

        if m.get('PhaseTime') is not None:
            self.phase_time = m.get('PhaseTime')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Rollout') is not None:
            temp_model = main_models.RLProgressRollout()
            self.rollout = temp_model.from_map(m.get('Rollout'))

        if m.get('ServerNow') is not None:
            self.server_now = m.get('ServerNow')

        if m.get('Slow') is not None:
            temp_model = main_models.RLProgressSlow()
            self.slow = temp_model.from_map(m.get('Slow'))

        if m.get('Stages') is not None:
            temp_model = main_models.RLProgressStages()
            self.stages = temp_model.from_map(m.get('Stages'))

        if m.get('Step') is not None:
            temp_model = main_models.RLProgressStep()
            self.step = temp_model.from_map(m.get('Step'))

        if m.get('Throughput') is not None:
            self.throughput = m.get('Throughput')

        if m.get('TrainMode') is not None:
            self.train_mode = m.get('TrainMode')

        if m.get('Trainer') is not None:
            temp_model = main_models.RLProgressTrainer()
            self.trainer = temp_model.from_map(m.get('Trainer'))

        return self

