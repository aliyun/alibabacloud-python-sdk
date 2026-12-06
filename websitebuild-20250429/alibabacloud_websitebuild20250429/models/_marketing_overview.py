# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class MarketingOverview(DaraModel):
    def __init__(
        self,
        channel_distribution: List[main_models.MarketingChannelDistribution] = None,
        content_generation_failed_count: int = None,
        content_todo_count: int = None,
        distributed_articles: int = None,
        ended_plan_count: int = None,
        ended_plans: List[main_models.MarketingEndedPlan] = None,
        generated_article_tasks: int = None,
        generated_image_tasks: int = None,
        generated_video_tasks: int = None,
        generation_trend: List[main_models.MarketingGenerationDay] = None,
        latest_single_diagnoses: List[main_models.MarketingDiagnosisSummary] = None,
        pending_distribution_count: int = None,
        pending_plan_drafts: int = None,
        single_diagnosis_count: int = None,
        timezone: str = None,
        unknown_generated_time_count: int = None,
        unknown_published_time_count: int = None,
        unread_diagnoses: List[main_models.MarketingDiagnosisSummary] = None,
        unread_diagnosis_count: int = None,
        website_publish_failed_count: int = None,
        window_end: int = None,
        window_start: int = None,
    ):
        # The number of articles distributed, aggregated by channel.
        self.channel_distribution = channel_distribution
        # The number of items for which content generation failed.
        self.content_generation_failed_count = content_generation_failed_count
        # The number of content to-do items.
        self.content_todo_count = content_todo_count
        # The number of distributed articles.
        self.distributed_articles = distributed_articles
        # The number of ended creation plans.
        self.ended_plan_count = ended_plan_count
        # The list of ended creation plans.
        self.ended_plans = ended_plans
        # The number of tasks for which articles have been generated.
        self.generated_article_tasks = generated_article_tasks
        # The number of tasks for which images have been generated.
        self.generated_image_tasks = generated_image_tasks
        # The number of tasks for which videos have been generated.
        self.generated_video_tasks = generated_video_tasks
        # The daily content generation trend.
        self.generation_trend = generation_trend
        # The list of recently completed single diagnoses.
        self.latest_single_diagnoses = latest_single_diagnoses
        # The number of items pending distribution.
        self.pending_distribution_count = pending_distribution_count
        # The number of pending plan drafts.
        self.pending_plan_drafts = pending_plan_drafts
        # The cumulative number of completed single GEO diagnostic nodes, which is not limited by the 30-day window and excludes project monitoring.
        self.single_diagnosis_count = single_diagnosis_count
        # The IANA time zone used for the statistical window.
        self.timezone = timezone
        # The number of records that are missing an available generation time.
        self.unknown_generated_time_count = unknown_generated_time_count
        # The number of records that are missing an available publish time.
        self.unknown_published_time_count = unknown_published_time_count
        # The list of unread diagnoses.
        self.unread_diagnoses = unread_diagnoses
        # The number of unread diagnosis records.
        self.unread_diagnosis_count = unread_diagnosis_count
        # The number of items for which publishing to the official website failed.
        self.website_publish_failed_count = website_publish_failed_count
        # The end time of the statistical window, as a Unix timestamp in milliseconds.
        self.window_end = window_end
        # The start time of the statistical window, as a Unix timestamp in milliseconds.
        self.window_start = window_start

    def validate(self):
        if self.channel_distribution:
            for v1 in self.channel_distribution:
                 if v1:
                    v1.validate()
        if self.ended_plans:
            for v1 in self.ended_plans:
                 if v1:
                    v1.validate()
        if self.generation_trend:
            for v1 in self.generation_trend:
                 if v1:
                    v1.validate()
        if self.latest_single_diagnoses:
            for v1 in self.latest_single_diagnoses:
                 if v1:
                    v1.validate()
        if self.unread_diagnoses:
            for v1 in self.unread_diagnoses:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ChannelDistribution'] = []
        if self.channel_distribution is not None:
            for k1 in self.channel_distribution:
                result['ChannelDistribution'].append(k1.to_map() if k1 else None)

        if self.content_generation_failed_count is not None:
            result['ContentGenerationFailedCount'] = self.content_generation_failed_count

        if self.content_todo_count is not None:
            result['ContentTodoCount'] = self.content_todo_count

        if self.distributed_articles is not None:
            result['DistributedArticles'] = self.distributed_articles

        if self.ended_plan_count is not None:
            result['EndedPlanCount'] = self.ended_plan_count

        result['EndedPlans'] = []
        if self.ended_plans is not None:
            for k1 in self.ended_plans:
                result['EndedPlans'].append(k1.to_map() if k1 else None)

        if self.generated_article_tasks is not None:
            result['GeneratedArticleTasks'] = self.generated_article_tasks

        if self.generated_image_tasks is not None:
            result['GeneratedImageTasks'] = self.generated_image_tasks

        if self.generated_video_tasks is not None:
            result['GeneratedVideoTasks'] = self.generated_video_tasks

        result['GenerationTrend'] = []
        if self.generation_trend is not None:
            for k1 in self.generation_trend:
                result['GenerationTrend'].append(k1.to_map() if k1 else None)

        result['LatestSingleDiagnoses'] = []
        if self.latest_single_diagnoses is not None:
            for k1 in self.latest_single_diagnoses:
                result['LatestSingleDiagnoses'].append(k1.to_map() if k1 else None)

        if self.pending_distribution_count is not None:
            result['PendingDistributionCount'] = self.pending_distribution_count

        if self.pending_plan_drafts is not None:
            result['PendingPlanDrafts'] = self.pending_plan_drafts

        if self.single_diagnosis_count is not None:
            result['SingleDiagnosisCount'] = self.single_diagnosis_count

        if self.timezone is not None:
            result['Timezone'] = self.timezone

        if self.unknown_generated_time_count is not None:
            result['UnknownGeneratedTimeCount'] = self.unknown_generated_time_count

        if self.unknown_published_time_count is not None:
            result['UnknownPublishedTimeCount'] = self.unknown_published_time_count

        result['UnreadDiagnoses'] = []
        if self.unread_diagnoses is not None:
            for k1 in self.unread_diagnoses:
                result['UnreadDiagnoses'].append(k1.to_map() if k1 else None)

        if self.unread_diagnosis_count is not None:
            result['UnreadDiagnosisCount'] = self.unread_diagnosis_count

        if self.website_publish_failed_count is not None:
            result['WebsitePublishFailedCount'] = self.website_publish_failed_count

        if self.window_end is not None:
            result['WindowEnd'] = self.window_end

        if self.window_start is not None:
            result['WindowStart'] = self.window_start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.channel_distribution = []
        if m.get('ChannelDistribution') is not None:
            for k1 in m.get('ChannelDistribution'):
                temp_model = main_models.MarketingChannelDistribution()
                self.channel_distribution.append(temp_model.from_map(k1))

        if m.get('ContentGenerationFailedCount') is not None:
            self.content_generation_failed_count = m.get('ContentGenerationFailedCount')

        if m.get('ContentTodoCount') is not None:
            self.content_todo_count = m.get('ContentTodoCount')

        if m.get('DistributedArticles') is not None:
            self.distributed_articles = m.get('DistributedArticles')

        if m.get('EndedPlanCount') is not None:
            self.ended_plan_count = m.get('EndedPlanCount')

        self.ended_plans = []
        if m.get('EndedPlans') is not None:
            for k1 in m.get('EndedPlans'):
                temp_model = main_models.MarketingEndedPlan()
                self.ended_plans.append(temp_model.from_map(k1))

        if m.get('GeneratedArticleTasks') is not None:
            self.generated_article_tasks = m.get('GeneratedArticleTasks')

        if m.get('GeneratedImageTasks') is not None:
            self.generated_image_tasks = m.get('GeneratedImageTasks')

        if m.get('GeneratedVideoTasks') is not None:
            self.generated_video_tasks = m.get('GeneratedVideoTasks')

        self.generation_trend = []
        if m.get('GenerationTrend') is not None:
            for k1 in m.get('GenerationTrend'):
                temp_model = main_models.MarketingGenerationDay()
                self.generation_trend.append(temp_model.from_map(k1))

        self.latest_single_diagnoses = []
        if m.get('LatestSingleDiagnoses') is not None:
            for k1 in m.get('LatestSingleDiagnoses'):
                temp_model = main_models.MarketingDiagnosisSummary()
                self.latest_single_diagnoses.append(temp_model.from_map(k1))

        if m.get('PendingDistributionCount') is not None:
            self.pending_distribution_count = m.get('PendingDistributionCount')

        if m.get('PendingPlanDrafts') is not None:
            self.pending_plan_drafts = m.get('PendingPlanDrafts')

        if m.get('SingleDiagnosisCount') is not None:
            self.single_diagnosis_count = m.get('SingleDiagnosisCount')

        if m.get('Timezone') is not None:
            self.timezone = m.get('Timezone')

        if m.get('UnknownGeneratedTimeCount') is not None:
            self.unknown_generated_time_count = m.get('UnknownGeneratedTimeCount')

        if m.get('UnknownPublishedTimeCount') is not None:
            self.unknown_published_time_count = m.get('UnknownPublishedTimeCount')

        self.unread_diagnoses = []
        if m.get('UnreadDiagnoses') is not None:
            for k1 in m.get('UnreadDiagnoses'):
                temp_model = main_models.MarketingDiagnosisSummary()
                self.unread_diagnoses.append(temp_model.from_map(k1))

        if m.get('UnreadDiagnosisCount') is not None:
            self.unread_diagnosis_count = m.get('UnreadDiagnosisCount')

        if m.get('WebsitePublishFailedCount') is not None:
            self.website_publish_failed_count = m.get('WebsitePublishFailedCount')

        if m.get('WindowEnd') is not None:
            self.window_end = m.get('WindowEnd')

        if m.get('WindowStart') is not None:
            self.window_start = m.get('WindowStart')

        return self

