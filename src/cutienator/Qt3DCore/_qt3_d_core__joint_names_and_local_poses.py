"""
Qt3DCore::JointNamesAndLocalPoses binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/sqt_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means Qt3DCore::JointNamesAndLocalPoses to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList


class JointNamesAndLocalPoses(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::JointNamesAndLocalPoses: a plain Python
  object standing in front of one C++ Qt3DCore::JointNamesAndLocalPoses.

  C++ hands a Qt3DCore::JointNamesAndLocalPoses around as a copy, so every
  C++ Qt3DCore::JointNamesAndLocalPoses behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::JointNamesAndLocalPoses yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::JointNamesAndLocalPoses that Python can read are attributes, 2 in
  all: 'names', 'localPoses'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::JointNamesAndLocalPoses::~JointNamesAndLocalPoses()': the
    destructor: Python removes its C++ Qt3DCore::JointNamesAndLocalPoses by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::JointNamesAndLocalPoses is created at the first use,
    not by 'Qt3DCore::JointNamesAndLocalPoses(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::JointNamesAndLocalPoses back gives a copy
    the ritual made for Python, in a new cute
    Qt3DCore::JointNamesAndLocalPoses.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::JointNamesAndLocalPoses'

  #  Qt's '~Qt3DCore::JointNamesAndLocalPoses()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DCore::JointNamesAndLocalPoses
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore23JointNamesAndLocalPosesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::JointNamesAndLocalPoses, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  names = Field()
  localPoses = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @names.GET
  def _getNames(self) -> QStringList:
    """
    Reads Qt's data member 'QList<QString>
    Qt3DCore::JointNamesAndLocalPoses::names' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::JointNamesAndLocalPoses. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QString>
    #      Qt3DCore::JointNamesAndLocalPoses::names
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore23JointNamesAndLocalPoses5names',
    )
    return QStringList._cuteInside(address, self)

  @localPoses.GET
  def _getLocalPoses(self) -> QList[Qt3DCore.Sqt]:
    """
    Reads Qt's data member 'QList<Qt3DCore::Sqt>
    Qt3DCore::JointNamesAndLocalPoses::localPoses' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::JointNamesAndLocalPoses. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Sqt>
    #      Qt3DCore::JointNamesAndLocalPoses::localPoses
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore23JointNamesAndLocalPoses10localPoses',
    )
    return QList[Qt3DCore.Sqt]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @names.SET
  def _setNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QList<QString>
    Qt3DCore::JointNamesAndLocalPoses::names'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('names', value, QStringList)
    #  writes the data member QList<QString>
    #      Qt3DCore::JointNamesAndLocalPoses::names
    self.uglySide.call(
        'ritual_set_8Qt3DCore23JointNamesAndLocalPoses5names',
        self._valueOf(value),
    )

  @localPoses.SET
  def _setLocalPoses(self, value: QList[Qt3DCore.Sqt]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::Sqt>
    Qt3DCore::JointNamesAndLocalPoses::localPoses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.Sqt](value)
    if not isinstance(value, QList[Qt3DCore.Sqt]):
      raise TypeException('localPoses', value, QList[Qt3DCore.Sqt])
    #  writes the data member QList<Sqt>
    #      Qt3DCore::JointNamesAndLocalPoses::localPoses
    self.uglySide.call(
        'ritual_set_8Qt3DCore23JointNamesAndLocalPoses10localPoses',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> JointNamesAndLocalPoses:
    """
    Gives a new Qt3DCore::JointNamesAndLocalPoses made by Qt's copy
    constructor: a C++ Qt3DCore::JointNamesAndLocalPoses of its own, which
    Python owns, holding what this one holds.
    """
    return JointNamesAndLocalPoses(self)

  def __deepcopy__(self, memo: dict) -> JointNamesAndLocalPoses:
    """As '__copy__': C++ copies a Qt3DCore::JointNamesAndLocalPoses whole."""
    return JointNamesAndLocalPoses(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::JointNamesAndLocalPoses::JointNamesAndLocalPoses()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-jointnamesandlocalposes.html
    """
    #  Qt3DCore::JointNamesAndLocalPoses::JointNamesAndLocalPoses()
    self._noteCreation(JointNamesAndLocalPoses, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore23JointNamesAndLocalPosesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: JointNamesAndLocalPoses) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::JointNamesAndLocalPoses::JointNamesAndLocalPoses(const
    Qt3DCore::JointNamesAndLocalPoses &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-jointnamesandlocalposes.html

    Parameters
    ----------

    other : JointNamesAndLocalPoses
      Passed on as a value: Qt reads the C++
      Qt3DCore::JointNamesAndLocalPoses, which stays Python's own.
    """
    #  Qt3DCore::JointNamesAndLocalPoses::JointNamesAndLocalPoses(const
    #      Qt3DCore::JointNamesAndLocalPoses &other)
    self._noteCreation(JointNamesAndLocalPoses, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore23JointNamesAndLocalPosesC1ERKS0_',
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
