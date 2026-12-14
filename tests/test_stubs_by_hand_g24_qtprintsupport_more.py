"""
TestStubsByHandG24 tests a stub of group g24 written by hand on
2026-12-06: 'QProtobufMessage.constructByName', whose std::unique_ptr is
held by the cute object it gives. It runs against the real target files.
Where a check stands on a ritual the target files here do not have yet
(one written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them. 'QQmlSA.PassManager.bindingsByLocation', the other
of the group, is a stub again since 2026-12-08 and has no test here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import os
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _wellKnownTypes() -> Optional[str]:
  """Gives the path of Qt's library of the well-known protobuf types
  beside the QtProtobuf the program runs on, or None where there is
  none."""
  if not sys.platform.startswith('linux'):
    return None
  with open('/proc/self/maps') as maps:
    for line in maps:
      path = line.split()[-1]
      if os.path.basename(path).startswith('libQt6Protobuf.so'):
        found = os.path.join(
            os.path.dirname(path), 'libQt6ProtobufWellKnownTypes.so.6')
        if os.path.exists(found):
          return found
  return None


class TestStubsByHandG24(BaseTest):
  """The stubs of group g24 written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which Qt's warnings want."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_construct_by_name_refuses(self) -> None:
    """A name that is no text is refused in Python."""
    from cutienator.QtProtobuf import QProtobufMessage
    with self.assertRaises(TypeError):
      QProtobufMessage.constructByName(5)
    with self.assertRaises(TypeError):
      QProtobufMessage.constructByName(None)

  def test_construct_by_name_unknown(self) -> None:
    """A name Qt knows no message of gives None."""
    from cutienator.QtProtobuf import QProtobufMessage
    found = self._orSkip(
        lambda: QProtobufMessage.constructByName('no.such.Message'))
    self.assertIsNone(found)
