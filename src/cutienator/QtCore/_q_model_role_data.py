"""
QModelRoleData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost, save
#  '_refuseWide', 'setData', written by hand on 2026-12-06, and '__init__',
#  written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QVariant


class QModelRoleData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QModelRoleData: a plain Python object standing in
  front of one C++ QModelRoleData.

  C++ hands a QModelRoleData around as a copy, so every C++ QModelRoleData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QModelRoleData that has a ritual and that Python can
  call so far, 4 names in all: 'role', 'data', 'clearData', 'setData'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QModelRoleData that Python can read are attributes, 2 in all:
  'm_role', 'm_data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QVariant &QModelRoleData::data() const': takes in Python what
    'QVariant &QModelRoleData::data()' takes.
  - Qt's 'QModelRoleData::~QModelRoleData()': the destructor: Python removes
    its C++ QModelRoleData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QModelRoleData is created at the first use, not by
    'QModelRoleData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QModelRoleData back gives a copy the ritual made for
    Python, in a new cute QModelRoleData.
  - Qt's template taking the type from the argument, 'setData', is written
    by hand: the type is that of the value given, as C++ takes it, so
    'setData(5)' is 'setData<int>(5)'. It stands on the ritual of Qt's own
    'setData<QVariant>'.
  - 'QModelRoleData(role)' takes a member of 'Qt.ItemDataRole', as
    'Qt.ToolTipRole', where Qt declares an 'int', as C++ does, and a plain
    number for a role of a program's own, as 'Qt.UserRole + 1'. Written by
    hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModelRoleData'

  #  Qt's '~QModelRoleData()'. Naming it makes this a value class: Python
  #  owns every C++ QModelRoleData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QModelRoleDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QModelRoleData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_role = Field()
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_role.GET
  def _getM_role(self) -> int:
    """
    Reads Qt's data member 'int QModelRoleData::m_role'.
    """
    #  reads the data member int QModelRoleData::m_role
    return self.uglySide.call('ritual_get_14QModelRoleData6m_role')

  @m_data.GET
  def _getM_data(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QModelRoleData::m_data' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QModelRoleData. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QModelRoleData::m_data
    address = self.uglySide.call('ritual_get_14QModelRoleData6m_data')
    from . import QVariant
    return QVariant._cuteInside(address, self)

  def role(self) -> int:
    """
    Calls Qt's 'int QModelRoleData::role() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledata.html#role
    """
    #  int QModelRoleData::role() const
    return self.uglySide.call('ritual_ZNK14QModelRoleData4roleEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_role.SET
  def _setM_role(self, value: int) -> None:
    """
    Writes Qt's data member 'int QModelRoleData::m_role'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_role', value, int)
    #  writes the data member int QModelRoleData::m_role
    self.uglySide.call('ritual_set_14QModelRoleData6m_role', value)

  @m_data.SET
  def _setM_data(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QModelRoleData::m_data'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_data', value, QVariant)
    #  writes the data member QVariant QModelRoleData::m_data
    self.uglySide.call(
        'ritual_set_14QModelRoleData6m_data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QModelRoleData:
    """
    Gives a new QModelRoleData made by Qt's copy constructor: a C++
    QModelRoleData of its own, which Python owns, holding what this one
    holds.
    """
    return QModelRoleData(self)

  def __deepcopy__(self, memo: dict) -> QModelRoleData:
    """As '__copy__': C++ copies a QModelRoleData whole."""
    return QModelRoleData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(CuteNum)
  def __init__(self, role: CuteNum) -> None:
    """
    Notes what was given, for Qt's 'QModelRoleData::QModelRoleData(int
    role)' with a role Qt names, as 'QModelRoleData(Qt.ToolTipRole)',
    which is called at the first use. Written by hand on 2026-12-07: Qt
    declares an 'int' where its callers pass a member of
    'Qt::ItemDataRole', and C++ makes the number of the member unasked,
    as it makes one of a member of any enum Qt declares without
    'class'. This form takes a member of any enum, as the 'int' forms of
    cute functions do: the signature names every enum, as the file
    brings in no 'Qt' of its own.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledata.html#QModelRoleData

    Parameters
    ----------

    role : CuteNum
      A member of 'Qt.ItemDataRole', as 'Qt.ToolTipRole'. Passed on as its
      number.
    """
    #  QModelRoleData::QModelRoleData(int role)
    self._noteCreation(QModelRoleData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QModelRoleDataC1Ei', role.value,
    ))

  @overload(int)
  def __init__(self, role: int) -> None:
    """
    Notes what was given, for Qt's 'QModelRoleData::QModelRoleData(int
    role)', which is called at the first use, with a role given by its
    number, as a role of a program's own, 'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledata.html#QModelRoleData

    Parameters
    ----------

    role : int
      Passed on as it is.
    """
    #  QModelRoleData::QModelRoleData(int role)
    self._noteCreation(QModelRoleData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QModelRoleDataC1Ei', role,
    ))

  @overload(THIS)
  def __init__(self, other: QModelRoleData) -> None:
    """
    Notes what was given, for Qt's 'QModelRoleData::QModelRoleData(const
    QModelRoleData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledata.html#QModelRoleData

    Parameters
    ----------

    other : QModelRoleData
      Passed on as a value: Qt reads the C++ QModelRoleData, which stays
      Python's own.
    """
    #  QModelRoleData::QModelRoleData(const QModelRoleData &other)
    self._noteCreation(QModelRoleData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QModelRoleDataC1ERKS_', self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def data(self) -> Optional[QVariant]:
    """
    Calls Qt's 'QVariant &QModelRoleData::data()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledata.html#data

    Returns
    -------

    Optional[QVariant]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QVariant &QModelRoleData::data()
    address = self.uglySide.call('ritual_ZN14QModelRoleData4dataEv')
    from . import QVariant
    return QVariant._cuteAt(address)

  def clearData(self) -> None:
    """
    Calls Qt's 'void QModelRoleData::clearData()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledata.html#clearData
    """
    #  void QModelRoleData::clearData()
    self.uglySide.call('ritual_ZN14QModelRoleData9clearDataEv')

  def setData(self, value: Any) -> None:
    """
    Sets the data held, as Qt's template 'void
    QModelRoleData::setData<T>(T &&value)'. Written by hand, as Qt's: the
    QVariant the QModelRoleData holds is set to the value
    ('m_data.setValue'), by 'QVariant.fromValue' and the ritual of Qt's
    'setData<QVariant>'. C++ takes 'T' from the argument, and so does
    Python: the QVariant holds the value as the type 'QVariant.fromValue'
    takes it as, so 'setData(5)' is 'setData<int>(5)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledata.html#setData

    Parameters
    ----------

    value : Any
      What the QModelRoleData holds from here on, as a copy: bool, int,
      float, str, bytes, a list or a tuple, a dict with text keys, one of
      cutienator's sized numbers, a value of a class of Qt, or a QObject,
      by its address. A QVariant is taken as it is.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value: its type has no QMetaType, as
      that of None or of a member of an enum, or Qt cannot copy a value
      of its class, where C++ does not compile.

    OverflowError
      The value is an int that no 'qlonglong' holds, or holds one in a
      list or a dict; a 'quint64' is taken as 'qulonglong'.
    """
    from . import QVariant
    QModelRoleData._refuseWide(value)
    held = QVariant.fromValue(value)
    if not held.isValid() and not isinstance(value, QVariant):
      infoSpec = """Qt cannot copy a '%s', so no QVariant holds one; C++
      does not compile it either."""
      info = infoSpec % type(value).__name__
      raise TypeError(' '.join(info.split()))
    #  void QModelRoleData::setData<QVariant>(QVariant &&value)
    self.uglySide.call(
        'ritual_ZN14QModelRoleData7setDataI8QVariantEEvOT_',
        self._valueOf(held),
    )

  @staticmethod
  def _refuseWide(value: Any) -> None:
    """Refuses an int that no 'qlonglong' holds, the value itself or one
    in a list, a tuple or a dict in it: 'QVariant.fromValue' takes such
    an int as another number. Written by hand, for 'setData'.

    Raises
    ------

    OverflowError
      There is such an int."""
    from ..cute import CuteNumber, qint64
    if isinstance(value, dict):
      value = [*value.values()]
    if isinstance(value, (list, tuple)):
      for each in value:
        QModelRoleData._refuseWide(each)
    elif isinstance(value, int) and not isinstance(
        value, (bool, CuteNumber)):
      qint64(value)
