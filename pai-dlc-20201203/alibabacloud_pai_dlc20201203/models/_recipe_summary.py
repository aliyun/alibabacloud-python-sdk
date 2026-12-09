# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class RecipeSummary(DaraModel):
    def __init__(
        self,
        algorithm_label: List[str] = None,
        creator: str = None,
        description: str = None,
        gmt_create_time: str = None,
        gmt_modify_time: str = None,
        is_default_recipe: bool = None,
        model: str = None,
        name: str = None,
        owner_type: str = None,
        recipe_id: str = None,
        recipe_type: List[str] = None,
        source: str = None,
        workspace_id: str = None,
    ):
        # The list of algorithm labels.
        self.algorithm_label = algorithm_label
        # The ID of the creator. This ID is used for auditing and Owner=mine filtering, and is not used as a basis for permissions.
        self.creator = creator
        # The recipe description.
        self.description = description
        # The creation time in UTC RFC 3339 format.
        self.gmt_create_time = gmt_create_time
        # The update time in UTC RFC 3339 format.
        self.gmt_modify_time = gmt_modify_time
        # The default recipe indicator. The list can return both the default recipe for the current workspace and the public official default recipe. Job parsing prioritizes the default recipe of the current workspace and falls back to the public official default if no match is found. All read operations still require RAM authentication in the current workspace. Other empty workspace records are not made public due to the default flag.
        self.is_default_recipe = is_default_recipe
        # The name of the associated model.
        self.model = model
        # The recipe name.
        self.name = name
        # The owner type derived from the source. Valid values: platform and user. A recipe is considered a public official preset only when Source is preset, OwnerType is platform, and the persistent WorkspaceId is empty. The presence of OwnerType or an empty workspace alone is not sufficient to make the record public.
        self.owner_type = owner_type
        # The recipe ID. This field is always returned.
        self.recipe_id = recipe_id
        # The list of recipe types. Valid values: train and eval. ["train"] indicates training, ["eval"] indicates independent evaluation, and ["train","eval"] indicates both.
        self.recipe_type = recipe_type
        # The source. Valid values: preset (platform preset) and custom (user-created).
        self.source = source
        # The persistent workspace. For custom recipes, the actual workspace ID is returned. For public official preset recipes, an empty string is returned. Public official preset recipes must meet the following conditions simultaneously: Source is preset, OwnerType is platform, and WorkspaceId is empty. Other empty workspace records are not made public. When accessing official items, the RAM permissions of the current request workspace are used.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm_label is not None:
            result['AlgorithmLabel'] = self.algorithm_label

        if self.creator is not None:
            result['Creator'] = self.creator

        if self.description is not None:
            result['Description'] = self.description

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        if self.gmt_modify_time is not None:
            result['GmtModifyTime'] = self.gmt_modify_time

        if self.is_default_recipe is not None:
            result['IsDefaultRecipe'] = self.is_default_recipe

        if self.model is not None:
            result['Model'] = self.model

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_type is not None:
            result['OwnerType'] = self.owner_type

        if self.recipe_id is not None:
            result['RecipeId'] = self.recipe_id

        if self.recipe_type is not None:
            result['RecipeType'] = self.recipe_type

        if self.source is not None:
            result['Source'] = self.source

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlgorithmLabel') is not None:
            self.algorithm_label = m.get('AlgorithmLabel')

        if m.get('Creator') is not None:
            self.creator = m.get('Creator')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        if m.get('GmtModifyTime') is not None:
            self.gmt_modify_time = m.get('GmtModifyTime')

        if m.get('IsDefaultRecipe') is not None:
            self.is_default_recipe = m.get('IsDefaultRecipe')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerType') is not None:
            self.owner_type = m.get('OwnerType')

        if m.get('RecipeId') is not None:
            self.recipe_id = m.get('RecipeId')

        if m.get('RecipeType') is not None:
            self.recipe_type = m.get('RecipeType')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

