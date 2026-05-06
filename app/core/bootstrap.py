from __future__ import annotations

from app.core.model_gateway import ModelGateway
from app.core.runtime import AppRuntime, build_model_gateway as core_build_model_gateway, build_runtime as core_build_runtime


def build_model_gateway(provider: str = "mock") -> ModelGateway:
    return core_build_model_gateway(provider)


def build_runtime(provider: str = "mock") -> AppRuntime:
    return core_build_runtime(provider)
