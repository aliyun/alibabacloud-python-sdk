# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateManagedCollectorRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        collector_version: str = None,
        config_yaml: str = None,
        dry_run: bool = None,
        expected_version: int = None,
        protocols: List[str] = None,
        restore_previous: bool = None,
        telemetry: main_models.UpdateManagedCollectorRequestTelemetry = None,
        tls_secret_ref: str = None,
    ):
        # 幂等令牌，非预检的创建和修改请求须提供。长度为 1 至 64 个可见 ASCII 字符；同一请求重试时沿用原值，不同配置变更使用新值。
        self.client_token = client_token
        # Collector 开源版本号。可选值由当前地域的 ListManagedCollectorRuntimeVersions 返回；切换版本时同时提交与目标版本匹配的完整 configYaml。
        self.collector_version = collector_version
        # 该版本 Collector 使用的完整原生 YAML 字符串，UTF-8 编码不超过 256 KiB。OTLP receiver 协议须与选定的 protocols 一致；Trace pipeline 可引用平台注入的 otlp_grpc/arms exporter。
        self.config_yaml = config_yaml
        # 是否仅执行管控预检。true 只返回预检结果，不创建或更新实例；false 受理实际变更，默认 false。
        self.dry_run = dry_run
        # 并发校验的实例修订号。先调用 GetManagedCollector 取得 collector.revision，再将该值原样传入；修订不匹配时本次修改不会受理。
        self.expected_version = expected_version
        # 已开启的 OTLP 接收协议集合，可包含 grpc 和 http，分别对应 4317、4318 端口。
        self.protocols = protocols
        # 是否恢复上一版运行配置。true 时不与 collectorVersion、configYaml、protocols 或 tlsSecretRef 的新值同时提交；默认 false。
        self.restore_previous = restore_previous
        # Collector 自监控日志和指标向客户 SLS Project 投递的配置或结果。
        self.telemetry = telemetry
        # 已授权的 OTLP 接收端双向 TLS 凭证引用名称。使用平台可解析的引用，不在本参数中提交证书或私钥正文。
        self.tls_secret_ref = tls_secret_ref

    def validate(self):
        if self.telemetry:
            self.telemetry.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.collector_version is not None:
            result['collectorVersion'] = self.collector_version

        if self.config_yaml is not None:
            result['configYaml'] = self.config_yaml

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        if self.expected_version is not None:
            result['expectedVersion'] = self.expected_version

        if self.protocols is not None:
            result['protocols'] = self.protocols

        if self.restore_previous is not None:
            result['restorePrevious'] = self.restore_previous

        if self.telemetry is not None:
            result['telemetry'] = self.telemetry.to_map()

        if self.tls_secret_ref is not None:
            result['tlsSecretRef'] = self.tls_secret_ref

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('collectorVersion') is not None:
            self.collector_version = m.get('collectorVersion')

        if m.get('configYaml') is not None:
            self.config_yaml = m.get('configYaml')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        if m.get('expectedVersion') is not None:
            self.expected_version = m.get('expectedVersion')

        if m.get('protocols') is not None:
            self.protocols = m.get('protocols')

        if m.get('restorePrevious') is not None:
            self.restore_previous = m.get('restorePrevious')

        if m.get('telemetry') is not None:
            temp_model = main_models.UpdateManagedCollectorRequestTelemetry()
            self.telemetry = temp_model.from_map(m.get('telemetry'))

        if m.get('tlsSecretRef') is not None:
            self.tls_secret_ref = m.get('tlsSecretRef')

        return self

class UpdateManagedCollectorRequestTelemetry(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        project: str = None,
        region_id: str = None,
    ):
        # 是否向指定客户 SLS Project 投递 Collector 自监控日志和指标。true 表示开启，false 表示关闭。
        self.enabled = enabled
        # 客户自监控日志和指标的目标 SLS Project 名称。开启投递时使用当前账号下已存在、已授权的 Project。
        self.project = project
        # 自监控目标 SLS Project 所在的地域 ID；应与指定 Project 的实际地域一致。
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.project is not None:
            result['project'] = self.project

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

