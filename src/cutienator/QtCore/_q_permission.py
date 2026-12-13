"""
QPermission binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost, save
#  'value', written by hand on 2026-12-06 and again on 2026-12-08, and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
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
  call so far, 3 names in all: 'status', 'type', '__rlshift__'. It can be
  made from Python, in 2 ways; see '__init__'.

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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QPermission::QPermission(const QPermission &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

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
    Written by hand, on a ritual written by hand for each permission class
    Qt declares, which runs Qt's public template (since 2026-12-08; it
    stood on the private 'data' before).

    Qt's own words: https://doc.qt.io/qt-6/qpermission.html#value

    Parameters
    ----------

    cls : type
      One of Qt's permission classes: QBluetoothPermission,
      QCalendarPermission, QCameraPermission, QContactsPermission,
      QLocationPermission or QMicrophonePermission.

    Returns
    -------

    Any
      A new cute object of 'cls', a copy Python owns; None where the
      permission is of another class.

    Raises
    ------

    TypeError
      'cls' is no permission class of Qt, which Qt's template refuses as
      the program is compiled. Nothing reaches C++ then.
    """
    names = (
        'QBluetoothPermission', 'QCalendarPermission', 'QCameraPermission',
        'QContactsPermission', 'QLocationPermission',
        'QMicrophonePermission')
    name = None
    if isinstance(cls, type):
      name = cls.__dict__.get('__qt_class__', None)
    if name not in names:
      infoSpec = """Qt's 'QPermission::value' takes one of Qt's permission
      classes, %s, not %r."""
      info = infoSpec % (', '.join(names), cls)
      raise TypeError(' '.join(info.split()))
    #  std::optional<T> QPermission::value<T>() const, by a ritual written
    #      by hand
    address = self.uglySide.call('ritual_cute_permission_value_%s' % name)
    if not address:
      return None
    return cls._cuteOwning(address)
