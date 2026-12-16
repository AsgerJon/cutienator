"""
TestLedgerP124Connect tests what makes 'connect' quick (the ledger's P124,
2026-12-16): C++ is asked once for the signals of a name, where Python asked
about every method of the class, and what Qt says of a type built into it is
asked once.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.cute import Signal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class TestLedgerP124Connect(BaseTest):
  """Tests of how a signal finds its methods and its types."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _loop(meta: Any, name: bytes) -> List[int]:
    """Gives the numbers of the signals of a name, asking about each
    method, as 'Signal' did before."""
    from cutienator.QtCore import QMetaMethod
    cloned = QMetaMethod.Attributes.Cloned.value
    found = []
    for index in range(meta.methodCount()):
      method = meta.method(index)
      if method.methodType() == QMetaMethod.MethodType.Signal and (
          bytes(method.name()) == name
          and not method.attributes() & cloned):
        found.append(index)
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_same_methods(self) -> None:
    """C++ gives the numbers the loop of Python finds, also where there is
    room for fewer than there are."""
    from cutienator.QtCore import QObject, QTimer
    from cutienator.QtWidgets import QComboBox, QLineEdit, QSpinBox
    for sender, names in (
        (QObject(), ('destroyed', 'objectNameChanged')),
        (QTimer(), ('timeout', 'destroyed')),
        (QLineEdit(), ('textChanged', 'returnPressed')),
        (QSpinBox(), ('valueChanged', 'textChanged')),
        (QComboBox(), ('activated', 'currentIndexChanged'))):
      meta = sender.metaObject()
      for name in names:
        with self.subTest(sender=type(sender).__name__, name=name):
          wanted = self._loop(meta, name.encode())
          self.assertTrue(wanted)
          for room in (8, 1, 0):
            self.assertEqual(
                [*Signal._askIndexes(meta, name.encode(), room)], wanted)
      self.assertEqual([*Signal._askIndexes(meta, b'setObjectName')], [])
      self.assertEqual([*Signal._askIndexes(meta, b'')], [])

  def test_no_method_is_counted_for_a_connect(self) -> None:
    """'connect' goes over no list of methods, however many there are."""
    from cutienator.QtCore import QMetaObject
    from cutienator.QtWidgets import QLineEdit
    edit, heard = QLineEdit(), []
    with mock.patch.object(
        QMetaObject, 'methodCount', side_effect=AssertionError):
      edit.textChanged.connect(heard.append)
    edit.setText('one')
    self.assertEqual(heard, ['one'])

  def test_a_signal_that_is_not_there(self) -> None:
    """A signal of another class is refused by its name."""
    from cutienator.QtCore import QObject, QTimer
    with self.assertRaises(LookupError) as caught:
      vars(QTimer)['timeout']._findMethods(QObject())
    self.assertIn('timeout', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE TYPES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_is_remembered_of_a_type(self) -> None:
    """The flags and the name of a type built into Qt are asked of Qt once;
    a type registered by a program, and a number no type has, each time."""
    from cutienator.QtCore import QMetaType, QTimer
    from cutienator.QtWidgets import QLineEdit
    known = Signal.__known_types__
    for number in (1, 2, 10, 39):
      with self.subTest(number=number):
        meta = QMetaType(number)
        wanted = (meta.flags().value, meta.name())
        self.assertEqual(Signal._askMetaType(number), wanted)
        self.assertIs(
            Signal._askMetaType(number), Signal._askMetaType(number))
        self.assertIn(number, known)
    timer, edit = QTimer(), QLineEdit()
    timer.timeout.connect(lambda: None)
    edit.textChanged.connect(lambda text: None)
    for number in (0, 0x10000 + 5000):
      Signal._askMetaType(number)
      self.assertNotIn(number, known)
    self.assertTrue(all(0 < number < 0x10000 for number in known))
