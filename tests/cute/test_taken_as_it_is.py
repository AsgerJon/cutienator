"""
TestTakenAsItIs asks for what a program seldom does: the form of a signal
that hands over None, and an object by a class it is not of.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys

from worktoy.work_test import BaseTest

from cutienator.cute import Signal
from cutienator.QtCore import QByteArray, QMetaType, QObject, QThread
from cutienator.QtCore import QTimer
from cutienator.QtGui import QGuiApplication, QWindow


class TestTakenAsItIs(BaseTest):
  """Signal and CuteMixin."""

  @classmethod
  def setUpClass(cls) -> None:
    """Windows need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_form_of_none(self) -> None:
    """A form that names None hands over the object where there is one."""
    one, above, heard = QWindow(), QWindow(), []
    one.transientParentChanged[type(None)].connect(heard.append)
    one.setTransientParent(above)
    one.setTransientParent(None)
    self.assertEqual(heard, [above, None])

  def test_nothing_but_none(self) -> None:
    """Where no form but that of None fits what Qt hands over, the type Qt
    says is taken."""
    one, name = QWindow(), QByteArray(b'QWindow*')
    kind = QMetaType.fromName(name).id()
    held = ctypes.c_void_p(int(one.uglySide.getAddress()))
    args = (ctypes.c_void_p * 1)(ctypes.addressof(held))
    read = Signal._makeReader(type(None), kind)
    self.assertIs(read(ctypes.addressof(args), 0), one)

  def test_object_of_another_class(self) -> None:
    """An object stays of its class where another one is said."""
    one = QTimer()
    address = int(one.uglySide.getAddress())
    self.assertIs(QThread._cuteAt(address), one)
    self.assertIs(QObject._cuteAt(address), one)
    self.assertIs(type(one), QTimer)
