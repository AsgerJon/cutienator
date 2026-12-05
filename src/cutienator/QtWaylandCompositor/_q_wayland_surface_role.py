"""
QWaylandSurfaceRole binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/qwaylandsurface.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QWaylandSurfaceRole(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandSurfaceRole: a plain Python object standing
  in front of one C++ QWaylandSurfaceRole.

  C++ hands a QWaylandSurfaceRole around as a copy, so every C++
  QWaylandSurfaceRole behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWaylandSurfaceRole that has a ritual and that
  Python can call so far, 1 name in all: 'name'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QWaylandSurfaceRole
  that Python can read are attributes, 1 in all: 'm_name'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWaylandSurfaceRole::~QWaylandSurfaceRole()': the destructor:
    Python removes its C++ QWaylandSurfaceRole by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QWaylandSurfaceRole is created at the first use, not by
    'QWaylandSurfaceRole(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWaylandSurfaceRole back gives a copy the ritual made
    for Python, in a new cute QWaylandSurfaceRole.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandSurfaceRole'

  #  What C++ makes a QWaylandSurfaceRole of, unasked, where a
  #  QWaylandSurfaceRole is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QWaylandSurfaceRole is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QByteArray',)

  #  Qt's '~QWaylandSurfaceRole()'. Naming it makes this a value class:
  #  Python owns every C++ QWaylandSurfaceRole behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QWaylandSurfaceRoleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandSurfaceRole, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QWaylandSurfaceRole::m_name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWaylandSurfaceRole. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QWaylandSurfaceRole::m_name
    address = self.uglySide.call('ritual_get_19QWaylandSurfaceRole6m_name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QWaylandSurfaceRole::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_name', value, QByteArray)
    #  writes the data member QByteArray QWaylandSurfaceRole::m_name
    self.uglySide.call(
        'ritual_set_19QWaylandSurfaceRole6m_name', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWaylandSurfaceRole:
    """
    Gives a new QWaylandSurfaceRole made by Qt's copy constructor: a C++
    QWaylandSurfaceRole of its own, which Python owns, holding what this one
    holds.
    """
    return QWaylandSurfaceRole(self)

  def __deepcopy__(self, memo: dict) -> QWaylandSurfaceRole:
    """As '__copy__': C++ copies a QWaylandSurfaceRole whole."""
    return QWaylandSurfaceRole(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def __init__(self, n: QByteArray) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandSurfaceRole::QWaylandSurfaceRole(const QByteArray &n)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandsurfacerole.html#QWaylandSurfaceRole

    Parameters
    ----------

    n : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QWaylandSurfaceRole::QWaylandSurfaceRole(const QByteArray &n)
    self._noteCreation(QWaylandSurfaceRole, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN19QWaylandSurfaceRoleC1ERK10QByteArray',
        self._valueOf(n),
    ))

  @overload(THIS)
  def __init__(self, other: QWaylandSurfaceRole) -> None:
    """
    Notes what was given, for Qt's
    'QWaylandSurfaceRole::QWaylandSurfaceRole(const QWaylandSurfaceRole
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandsurfacerole.html#QWaylandSurfaceRole

    Parameters
    ----------

    other : QWaylandSurfaceRole
      Passed on as a value: Qt reads the C++ QWaylandSurfaceRole, which stays
      Python's own.
    """
    #  QWaylandSurfaceRole::QWaylandSurfaceRole(const QWaylandSurfaceRole
    #      &other)
    self._noteCreation(QWaylandSurfaceRole, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN19QWaylandSurfaceRoleC1ERKS_',
        self._valueOf(other),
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

  def name(self) -> QByteArray:
    """
    Calls Qt's 'const QByteArray QWaylandSurfaceRole::name()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandsurfacerole.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  const QByteArray QWaylandSurfaceRole::name()
    address = self.uglySide.call('ritual_ZN19QWaylandSurfaceRole4nameEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)
