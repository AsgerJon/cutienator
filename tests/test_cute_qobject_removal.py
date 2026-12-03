"""
TestCuteQObjectRemoval tests that a QObject Python lets go of is removed
by Qt alone, also one built on a class that is no QObject and names a
destructor ritual, as every QIODevice is built on QIODeviceBase.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestCuteQObjectRemoval(BaseTest):
  """QIODevices let go of, then Qt's removals run: no second removal."""

  def test_devices_let_go_of(self) -> None:
    """A QBuffer, a QFile and a QLocalSocket Python let go of are
    removed by 'deleteLater' alone: Python owns no destructor of
    theirs, and Qt's removals then run without a crash."""
    from cutienator.QtCore import QBuffer, QCoreApplication, QEvent, QFile
    from cutienator.QtNetwork import QLocalSocket
    _makeApp()
    for kind in (QBuffer, QFile, QLocalSocket):
      with self.subTest(kind=kind.__name__):
        device = kind()
        self.assertFalse(device.uglySide.isOwned())
        del device
        gc.collect()
        QCoreApplication.sendPostedEvents(
            None, QEvent.Type.DeferredDelete.value)

  def test_no_value_of_a_qobject(self) -> None:
    """A QObject class is no value class: '_cuteOwning' refuses it."""
    from cutienator.QtCore import QBuffer
    with self.assertRaises(TypeError):
      QBuffer._cuteOwning(0)
