# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class TaskDifficultyRouting(DaraModel):
    def __init__(
        self,
        tier_shares: main_models.TaskDifficultyRoutingTierShares = None,
    ):
        # The target percentages for the economy, standard, and premium tiers. When specified, all three values must be provided and sum to 100. If omitted, the percentage is equally distributed among the three tiers.
        self.tier_shares = tier_shares

    def validate(self):
        if self.tier_shares:
            self.tier_shares.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tier_shares is not None:
            result['tierShares'] = self.tier_shares.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('tierShares') is not None:
            temp_model = main_models.TaskDifficultyRoutingTierShares()
            self.tier_shares = temp_model.from_map(m.get('tierShares'))

        return self

class TaskDifficultyRoutingTierShares(DaraModel):
    def __init__(
        self,
        economy: int = None,
        premium: int = None,
        standard: int = None,
    ):
        # The target percentage for the economy tier. Valid values: integers from 0 to 100.
        self.economy = economy
        # The target percentage for the premium tier. Valid values: integers from 0 to 100.
        self.premium = premium
        # The target percentage for the standard tier. Valid values: integers from 0 to 100.
        self.standard = standard

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.economy is not None:
            result['economy'] = self.economy

        if self.premium is not None:
            result['premium'] = self.premium

        if self.standard is not None:
            result['standard'] = self.standard

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('economy') is not None:
            self.economy = m.get('economy')

        if m.get('premium') is not None:
            self.premium = m.get('premium')

        if m.get('standard') is not None:
            self.standard = m.get('standard')

        return self

