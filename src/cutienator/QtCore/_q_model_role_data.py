"""
QModelRoleData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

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
  call so far, 3 names in all: 'role', 'data', 'clearData'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QModelRoleData that Python can read are attributes, 2 in all: 'm_role',
  'm_data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QVariant &QModelRoleData::data() const': takes in Python what
    'QVariant &QModelRoleData::data()' takes.
  - Qt's 'QModelRoleData::~QModelRoleData()': the destructor: Python removes
    its C++ QModelRoleData by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 a template.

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
  - Each name of Qt's QModelRoleData that has no cute function yet,
    'setData', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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

  @overload(int)
  def __init__(self, role: int) -> None:
    """
    Notes what was given, for Qt's 'QModelRoleData::QModelRoleData(int
    role)', which is called at the first use.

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

  @staticmethod
  def setData(*__, **_) -> Never:
    """
    Qt's 'QModelRoleData::setData': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QModelRoleData.setData' has no cute function yet. Qt's "
        "'QModelRoleData::setData': a template: a pattern and no single "
        "function.")
