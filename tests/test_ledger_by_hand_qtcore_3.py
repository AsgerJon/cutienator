"""
TestLedgerByHandQtCore3 tests what was written by hand on 2026-12-07 for
the items of group "qtcore-3" of the ledger: a member of 'Qt.ItemDataRole'
where Qt declares 'int role' (QModelRoleData, QModelRoleDataSpan,
QRangeModel, QSortFilterProxyModel, QStringListModel), and the two
constructors of 'QtSharedPointer.ExternalRefCountData'. They run against
the real target files. 'QtPrivate.UnwrapHandler.unwrapImpl' stays out, and
its test checks that it says why.

No QRangeModel can be made from Python: its one constructor Python
reaches takes Qt's QRangeModelImplBase, which only Qt's class templates
make, and Qt reads it at once, so a QRangeModel made with None ends the
process. Its tests check the Python side alone: which ritual each call
reaches, with which number, through a stand-in for the C++ object that
notes the call and stops it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class _Stopped(Exception):
  """Raised by '_NotedUgly' in the place of a call to C++."""


class _NotedUgly:
  """Stands for the C++ object of a QRangeModel: notes each ritual called
  and what it was given, and stops the call there."""

  def __init__(self) -> None:
    """Nothing called yet."""
    self.calls = []  # type: List[Tuple[str, tuple]]

  def isOurs(self) -> bool:
    """A QRangeModel of Qt's own class, not of a class of a program."""
    return False

  def call(self, ritual: str, *args: Any) -> Any:
    """Notes the call and stops it."""
    self.calls.append((ritual, args))
    raise _Stopped


class TestLedgerByHandQtCore3(BaseTest):
  """The items of group qtcore-3, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _noted(self, calls: List[Callable]) -> List[Tuple[str, tuple]]:
    """Gives the rituals the calls reach on a QRangeModel, each with what
    it was given, through a '_NotedUgly'."""
    from cutienator.QtCore import QRangeModel
    model = object.__new__(QRangeModel)
    ugly = _NotedUgly()
    with mock.patch.object(QRangeModel, 'uglySide',
                           new_callable=mock.PropertyMock,
                           return_value=ugly):
      for call in calls:
        with self.assertRaises(_Stopped):
          call(model)
    return ugly.calls

  #  QModelRoleData

  def test_model_role_data_role_member(self) -> None:
    """A member of Qt.ItemDataRole makes a QModelRoleData of its number;
    a plain number still does."""
    from cutienator.QtCore import Qt, QModelRoleData
    self.assertEqual(QModelRoleData(Qt.ToolTipRole).role(), 3)
    self.assertEqual(QModelRoleData(Qt.UserRole).role(), 256)
    self.assertEqual(QModelRoleData(Qt.UserRole + 7).role(), 263)
    self.assertEqual(QModelRoleData(-5).role(), -5)

  def test_model_role_data_refuses_text(self) -> None:
    """Text is no role."""
    from cutienator.QtCore import QModelRoleData
    with self.assertRaises(Exception):
      QModelRoleData('tip').role()

  #  QModelRoleDataSpan

  def test_span_data_for_role(self) -> None:
    """The data of the role, by a member or by its number; a role the
    span lacks raises KeyError."""
    from cutienator.QtCore import Qt, QModelRoleData, QModelRoleDataSpan
    held = QModelRoleData(Qt.ToolTipRole)
    held.setData('tip')
    span = QModelRoleDataSpan(held)
    self.assertEqual(span.dataForRole(Qt.ToolTipRole).toString(), 'tip')
    self.assertEqual(span.dataForRole(3).toString(), 'tip')
    #  Read in place: a change made through it reaches the span.
    span.dataForRole(Qt.ToolTipRole).setValue('other')
    self.assertEqual(held.data().toString(), 'other')
    with self.assertRaises(KeyError):
      span.dataForRole(Qt.DisplayRole)
    with self.assertRaises(KeyError):
      span.dataForRole(Qt.UserRole + 1)
    with self.assertRaises(KeyError):
      QModelRoleDataSpan().dataForRole(Qt.ToolTipRole)
    #  A number no 'int' of C++ holds is no role at all.
    with self.assertRaises(OverflowError):
      span.dataForRole(2 ** 31)
    with self.assertRaises(OverflowError):
      span.dataForRole(-2 ** 31 - 1)
    self.assertRaises(KeyError, span.dataForRole, 2 ** 31 - 1)

  #  QRangeModel

  def test_range_model_data(self) -> None:
    """'data' passes a member as its number, Qt.DisplayRole when left
    out, and a plain number as it is."""
    from cutienator.QtCore import Qt, QModelIndex
    calls = self._noted([
        lambda model: model.data(QModelIndex(), Qt.ToolTipRole),
        lambda model: model.data(QModelIndex()),
        lambda model: model.data(QModelIndex(), Qt.UserRole + 2),
    ])
    ritual = 'ritual_ZNK11QRangeModel4dataERK11QModelIndexi'
    self.assertEqual([name for name, _ in calls], [ritual] * 3)
    self.assertEqual([args[1] for _, args in calls], [3, 0, 258])

  def test_range_model_match(self) -> None:
    """'match' passes a member as its number, and a plain number as it
    is."""
    from cutienator.QtCore import Qt, QModelIndex, QVariant
    flags = Qt.MatchFlags(Qt.MatchExactly)
    calls = self._noted([
        lambda model: model.match(
            QModelIndex(), Qt.EditRole, QVariant(5), 1, flags),
        lambda model: model.match(
            QModelIndex(), 300, QVariant(5), 2, flags),
    ])
    for name, _ in calls:
      self.assertTrue(name.startswith('ritual_ZNK11QRangeModel5match'))
    self.assertEqual([args[1] for _, args in calls], [2, 300])
    self.assertEqual([args[3] for _, args in calls], [1, 2])

  def test_range_model_sort_role(self) -> None:
    """'setSortRole' and the signal 'sortRoleChanged' pass a member as its
    number, and a plain number as it is."""
    from cutienator.QtCore import Qt
    calls = self._noted([
        lambda model: model.setSortRole(Qt.EditRole),
        lambda model: model.setSortRole(Qt.UserRole + 3),
        lambda model: model.sortRoleChanged.emit(Qt.WhatsThisRole),
        lambda model: model.sortRoleChanged.emit(Qt.UserRole + 4),
    ])
    self.assertEqual([name for name, _ in calls], [
        'ritual_ZN11QRangeModel11setSortRoleEi',
        'ritual_ZN11QRangeModel11setSortRoleEi',
        'ritual_ZN11QRangeModel15sortRoleChangedEi',
        'ritual_ZN11QRangeModel15sortRoleChangedEi',
    ])
    self.assertEqual([args for _, args in calls],
                     [(2,), (259,), (5,), (260,)])

  def test_range_model_sort_role_changed_hands_int(self) -> None:
    """A function connected to 'sortRoleChanged' is given an int: the
    form taking an int stands first, as a role of a program's own has no
    member."""
    from cutienator.QtCore import Qt, QRangeModel
    emitting = vars(QRangeModel)['sortRoleChanged'].getEmitFunction()
    forms = [sig.getRawTypes() for sig in emitting._getDeclaredSigs()]
    self.assertEqual(forms[0], (int,))
    self.assertIn((Qt.ItemDataRole,), forms)

  #  QSortFilterProxyModel

  def test_proxy_sort_and_filter_role(self) -> None:
    """A member sets the role by its number, a plain number as it is."""
    from cutienator.QtCore import Qt, QSortFilterProxyModel
    proxy = QSortFilterProxyModel(None)
    proxy.setSortRole(Qt.EditRole)
    proxy.setFilterRole(Qt.ToolTipRole)
    self.assertEqual((proxy.sortRole(), proxy.filterRole()), (2, 3))
    proxy.setSortRole(Qt.UserRole + 5)
    proxy.setFilterRole(Qt.UserRole)
    self.assertEqual((proxy.sortRole(), proxy.filterRole()), (261, 256))
    seen = []
    proxy.sortRoleChanged.connect(seen.append)
    proxy.setSortRole(Qt.WhatsThisRole)
    self.assertEqual(seen, [5])

  #  QStringListModel

  def test_string_list_model_data(self) -> None:
    """'data' by a member, by its number, and with the role left out."""
    from cutienator.QtCore import Qt, QStringList, QStringListModel
    model = QStringListModel(QStringList(['a', 'b']), None)
    index = model.index(1, 0)
    self.assertEqual(model.data(index).toString(), 'b')
    self.assertEqual(model.data(index, Qt.EditRole).toString(), 'b')
    self.assertEqual(model.data(index, Qt.DisplayRole).toString(), 'b')
    self.assertEqual(model.data(index, 2).toString(), 'b')
    self.assertFalse(model.data(index, Qt.ToolTipRole).isValid())
    self.assertFalse(model.data(index, Qt.UserRole + 1).isValid())

  #  QtSharedPointer.ExternalRefCountData

  def test_external_ref_count_data_destroyer(self) -> None:
    """Made with a function of C, 'destroy' calls it with the address of
    the C++ object, and 'destroyer' reads it back."""
    from cutienator.QtCore import QtSharedPointer
    given = []
    destroyerType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
    destroyer = destroyerType(given.append)
    address = ctypes.cast(destroyer, ctypes.c_void_p).value
    data = QtSharedPointer.ExternalRefCountData(address)
    self.assertEqual(data.destroyer, address)
    data.destroy()
    self.assertEqual(given, [data.uglySide.getAddress()])

  def test_external_ref_count_data_none(self) -> None:
    """None, or 0, is no function, as nullptr in C++."""
    from cutienator.QtCore import QtSharedPointer
    self.assertIsNone(QtSharedPointer.ExternalRefCountData(None).destroyer)
    self.assertIsNone(QtSharedPointer.ExternalRefCountData(0).destroyer)

  def test_external_ref_count_data_uninitialized(self) -> None:
    """Qt.Initialization.Uninitialized makes one Qt sets nothing of."""
    from cutienator.QtCore import Qt, QtSharedPointer
    data = QtSharedPointer.ExternalRefCountData(
        Qt.Initialization.Uninitialized)
    self.assertNotEqual(data.uglySide.getAddress(), 0)

  def test_external_ref_count_data_refusals(self) -> None:
    """What C++ refuses, or no address is, is refused before C++."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import Qt, QtSharedPointer
    made = QtSharedPointer.ExternalRefCountData
    with self.assertRaises(TypeException):
      made(True)
    with self.assertRaises(TypeException):
      made(Qt.CheckState.Checked)
    with self.assertRaises(OverflowError):
      made(-1)
    with self.assertRaises(OverflowError):
      made(2 ** (8 * ctypes.sizeof(ctypes.c_void_p)))
    with self.assertRaises(Exception):
      made('destroyer')

  #  QtPrivate.UnwrapHandler

  def test_unwrap_impl_says_why(self) -> None:
    """'unwrapImpl' stays out, and says why."""
    from cutienator.QtCore import QtPrivate
    with self.assertRaises(NotImplementedError) as raised:
      QtPrivate.UnwrapHandler.unwrapImpl()
    self.assertIn('QFuture of a QFuture', str(raised.exception))
