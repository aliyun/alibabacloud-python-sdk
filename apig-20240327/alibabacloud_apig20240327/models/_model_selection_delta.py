# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModelSelectionDelta(DaraModel):
    def __init__(
        self,
        add_model_card_ids: List[str] = None,
        add_model_group_ids: List[str] = None,
        close_model_card_ids: List[str] = None,
        remove_model_card_ids: List[str] = None,
        remove_model_group_ids: List[str] = None,
    ):
        # The actual source model IDs to add to the unique ModelAPI. Already selected IDs are not added again.
        self.add_model_card_ids = add_model_card_ids
        # The model group IDs to add to the enabled scope. The models are enabled based on the current members of the group.
        self.add_model_group_ids = add_model_group_ids
        # The model IDs for which to disable direct invocation entry points. Other models can still use them as fallbacks or logical model targets.
        self.close_model_card_ids = close_model_card_ids
        # The actual source model IDs to remove from the unique ModelAPI. This does not delete the models from the source, and you cannot clear the API or remove fallback models that are still referenced by other entry points.
        self.remove_model_card_ids = remove_model_card_ids
        # The model group IDs to remove from the enabled scope. Models that are still included in other selections remain enabled.
        self.remove_model_group_ids = remove_model_group_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add_model_card_ids is not None:
            result['addModelCardIds'] = self.add_model_card_ids

        if self.add_model_group_ids is not None:
            result['addModelGroupIds'] = self.add_model_group_ids

        if self.close_model_card_ids is not None:
            result['closeModelCardIds'] = self.close_model_card_ids

        if self.remove_model_card_ids is not None:
            result['removeModelCardIds'] = self.remove_model_card_ids

        if self.remove_model_group_ids is not None:
            result['removeModelGroupIds'] = self.remove_model_group_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addModelCardIds') is not None:
            self.add_model_card_ids = m.get('addModelCardIds')

        if m.get('addModelGroupIds') is not None:
            self.add_model_group_ids = m.get('addModelGroupIds')

        if m.get('closeModelCardIds') is not None:
            self.close_model_card_ids = m.get('closeModelCardIds')

        if m.get('removeModelCardIds') is not None:
            self.remove_model_card_ids = m.get('removeModelCardIds')

        if m.get('removeModelGroupIds') is not None:
            self.remove_model_group_ids = m.get('removeModelGroupIds')

        return self

