"""
QQuick3DBounds3 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmodel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuick3DBounds3 to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QVector3D


class QQuick3DBounds3(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DBounds3: a plain Python object standing in
  front of one C++ QQuick3DBounds3.

  C++ hands a QQuick3DBounds3 around as a copy, so every C++ QQuick3DBounds3
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuick3DBounds3 that has a ritual and that Python
  can call so far, 2 names in all: 'minimum', 'maximum'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QQuick3DBounds3
  that Python can read are attributes, 1 in all: 'bounds'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DBounds3::~QQuick3DBounds3()': the destructor: Python
    removes its C++ QQuick3DBounds3 by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DBounds3 is created at the first use, not by
    'QQuick3DBounds3(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DBounds3 back gives a copy the ritual made for
    Python, in a new cute QQuick3DBounds3.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DBounds3'

  #  Qt's '~QQuick3DBounds3()'. Naming it makes this a value class: Python
  #  owns every C++ QQuick3DBounds3 behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QQuick3DBounds3D1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DBounds3, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  bounds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bounds.GET
  def _getBounds(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3 QQuick3DBounds3::bounds' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DBounds3. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGBounds3 QQuick3DBounds3::bounds
    address = self.uglySide.call('ritual_get_15QQuick3DBounds36bounds')
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  def minimum(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DBounds3::minimum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dbounds3.html#minimum

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DBounds3::minimum() const
    address = self.uglySide.call('ritual_ZNK15QQuick3DBounds37minimumEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def maximum(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QQuick3DBounds3::maximum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dbounds3.html#maximum

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QQuick3DBounds3::maximum() const
    address = self.uglySide.call('ritual_ZNK15QQuick3DBounds37maximumEv')
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bounds.SET
  def _setBounds(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3 QQuick3DBounds3::bounds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('bounds', value, QSSGBounds3)
    #  writes the data member QSSGBounds3 QQuick3DBounds3::bounds
    self.uglySide.call(
        'ritual_set_15QQuick3DBounds36bounds', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DBounds3:
    """
    Gives a new QQuick3DBounds3 made by Qt's copy constructor: a C++
    QQuick3DBounds3 of its own, which Python owns, holding what this one
    holds.
    """
    return QQuick3DBounds3(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DBounds3:
    """As '__copy__': C++ copies a QQuick3DBounds3 whole."""
    return QQuick3DBounds3(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuick3DBounds3::QQuick3DBounds3()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dbounds3.html#QQuick3DBounds3
    """
    #  QQuick3DBounds3::QQuick3DBounds3()
    self._noteCreation(QQuick3DBounds3, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN15QQuick3DBounds3C1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DBounds3) -> None:
    """
    Notes what was given, for Qt's 'QQuick3DBounds3::QQuick3DBounds3(const
    QQuick3DBounds3 &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dbounds3.html#QQuick3DBounds3

    Parameters
    ----------

    other : QQuick3DBounds3
      Passed on as a value: Qt reads the C++ QQuick3DBounds3, which stays
      Python's own.
    """
    #  QQuick3DBounds3::QQuick3DBounds3(const QQuick3DBounds3 &other)
    self._noteCreation(QQuick3DBounds3, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN15QQuick3DBounds3C1ERKS_',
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
