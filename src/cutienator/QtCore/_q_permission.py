"""
QPermission binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost, save
#  'value', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QDebug, QMetaType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QMetaType = WAIT['QMetaType']


class QPermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPermission: a plain Python object standing in front
  of one C++ QPermission.

  C++ hands a QPermission around as a copy, so every C++ QPermission behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPermission that has a ritual and that Python can
  call so far, 4 names in all: 'status', 'type', '__rlshift__', 'data'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QPermission that Python can read are attributes, 2 in all: 'm_status',
  'm_data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPermission::~QPermission()': the destructor: Python removes its
    C++ QPermission by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QPermission is created at the first use, not by
    'QPermission(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPermission back gives a copy the ritual made for
    Python, in a new cute QPermission.
  - Qt's templates choosing a type at the call, 'value', are written by hand:
    the type is an argument, as 'value<QCameraPermission>()' is
    'value(QCameraPermission)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPermission'

  #  Qt's '~QPermission()'. Naming it makes this a value class: Python owns
  #  every C++ QPermission behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QPermissionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPermission, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_status = Field()
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_status.GET
  def _getM_status(self) -> Qt.PermissionStatus:
    """
    Reads Qt's data member 'Qt::PermissionStatus QPermission::m_status'.
    """
    #  reads the data member Qt::PermissionStatus QPermission::m_status
    return Qt.PermissionStatus(self.uglySide.call(
        'ritual_get_11QPermission8m_status',
    ))

  @m_data.GET
  def _getM_data(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QPermission::m_data' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPermission. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QPermission::m_data
    address = self.uglySide.call('ritual_get_11QPermission6m_data')
    from . import QVariant
    return QVariant._cuteInside(address, self)

  def status(self) -> Qt.PermissionStatus:
    """
    Calls Qt's 'Qt::PermissionStatus QPermission::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#status

    Returns
    -------

    Qt.PermissionStatus
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.PermissionStatus(number)' gives.
    """
    #  Qt::PermissionStatus QPermission::status() const
    return Qt.PermissionStatus(self.uglySide.call(
        'ritual_ZNK11QPermission6statusEv',
    ))

  def type(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QPermission::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#type

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QPermission::type() const
    address = self.uglySide.call('ritual_ZNK11QPermission4typeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  @overload(QMetaType)
  def data(self, id: QMetaType) -> Optional[int]:
    """
    Calls Qt's 'const void *QPermission::data(QMetaType id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#data

    Parameters
    ----------

    id : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QPermission::data(QMetaType id) const
    return self.uglySide.call(
        'ritual_ZNK11QPermission4dataE9QMetaType', self._valueOf(id),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_status.SET
  def _setM_status(self, value: Qt.PermissionStatus) -> None:
    """
    Writes Qt's data member 'Qt::PermissionStatus QPermission::m_status'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PermissionStatus):
      raise TypeException('m_status', value, Qt.PermissionStatus)
    #  writes the data member Qt::PermissionStatus QPermission::m_status
    self.uglySide.call('ritual_set_11QPermission8m_status', value.value)

  @m_data.SET
  def _setM_data(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QPermission::m_data'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_data', value, QVariant)
    #  writes the data member QVariant QPermission::m_data
    self.uglySide.call(
        'ritual_set_11QPermission6m_data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPermission:
    """
    Gives a new QPermission made by Qt's copy constructor: a C++ QPermission
    of its own, which Python owns, holding what this one holds.
    """
    return QPermission(self)

  def __deepcopy__(self, memo: dict) -> QPermission:
    """As '__copy__': C++ copies a QPermission whole."""
    return QPermission(self)

  @overload(QDebug)
  def __rlshift__(self, debug: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug debug, const QPermission &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#operator<<

    Parameters
    ----------

    debug : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug debug, const QPermission &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebugRK11QPermission',
        CuteMixin._valueOf(debug), CuteMixin._valueOf(self),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPermission::QPermission()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#QPermission
    """
    #  QPermission::QPermission()
    self._noteCreation(QPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QPermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPermission) -> None:
    """
    Notes what was given, for Qt's 'QPermission::QPermission(const
    QPermission &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#QPermission

    Parameters
    ----------

    other : QPermission
      Passed on as a value: Qt reads the C++ QPermission, which stays
      Python's own.
    """
    #  QPermission::QPermission(const QPermission &other)
    self._noteCreation(QPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QPermissionC1ERKS_', self._valueOf(other),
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

  def value(self, cls: type) -> Any:
    """
    Gives the permission held as one of its own class, or None where it
    is of another, as Qt's template 'std::optional<T> QPermission::value()
    const': 'value<QCameraPermission>()' is 'value(QCameraPermission)'.
    Written by hand, as Qt's: 'data' of the class's QMetaType
    ('QMetaType.fromType'), and a copy of what is there.

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#value

    Returns
    -------

    Any
      A new cute object of 'cls', a copy Python owns; None where the
      permission is of another class.
    """
    from . import QMetaType, QVariant
    metaType = QMetaType.fromType(cls)
    found = self.data(metaType)
    if not found:
      return None
    box = QVariant._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', metaType.id(), found))
    return box.value(cls)
