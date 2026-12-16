# This file was automatically generated. DO NOT EDIT.
# If you have any remark or suggestion do not hesitate to open an issue.

from .types import (
    NamespaceStatus,
    RegistryStatus,
)

NAMESPACE_TRANSIENT_STATUSES: list[NamespaceStatus] = [
    NamespaceStatus.DELETING,
    NamespaceStatus.KEY_ROTATING,
]
"""
Lists transient statutes of the enum :class:`NamespaceStatus <NamespaceStatus>`.
"""
REGISTRY_TRANSIENT_STATUSES: list[RegistryStatus] = [
    RegistryStatus.DELETING,
]
"""
Lists transient statutes of the enum :class:`RegistryStatus <RegistryStatus>`.
"""
