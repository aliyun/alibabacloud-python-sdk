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
        # 算法标签列表
        self.algorithm_label = algorithm_label
        # 创建者用户 ID，用于审计及 Owner=mine 过滤，不作为权限依据。
        self.creator = creator
        # Recipe 描述
        self.description = description
        # 创建时间（UTC RFC 3339）
        self.gmt_create_time = gmt_create_time
        # 修改时间（UTC RFC 3339）
        self.gmt_modify_time = gmt_modify_time
        # 模型默认标记；列表可同时返回当前工作空间默认和公共官方默认。作业解析先使用当前工作空间默认，无匹配项再回退公共官方默认；所有读取仍须通过当前操作空间的 RAM 鉴权，其他空空间记录不因默认标记而公开。
        self.is_default_recipe = is_default_recipe
        # 所属模型名
        self.model = model
        # Recipe 名称
        self.name = name
        # 由 Source 推导（preset→platform，custom→user）。只有 Source=preset、OwnerType=platform 且持久化 WorkspaceId 为空共同满足时才是公共官方预置；OwnerType 或空空间单独出现都不足以公开记录。
        self.owner_type = owner_type
        # Recipe ID（恒返回）
        self.recipe_id = recipe_id
        # Recipe 类型元素列表，取值 train / eval；["train"] 训练、["eval"] 独立评测、["train","eval"] 两者兼具
        self.recipe_type = recipe_type
        # 来源，取值：preset（平台预置）/ custom（用户创建）
        self.source = source
        # 持久化归属空间：custom 返回实际工作空间，公共官方预置返回空字符串。公共官方预置须同时满足 Source=preset、OwnerType=platform、WorkspaceId 为空；其他空空间记录不会公开。访问官方项时使用当前请求空间的 RAM 权限。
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

