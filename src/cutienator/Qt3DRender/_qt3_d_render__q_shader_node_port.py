"""
Qt3DRender::QShaderNodePort binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshadernodeport_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QShaderNodePort to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QShaderNodePort(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QShaderNodePort: a plain Python object
  standing in front of one C++ Qt3DRender::QShaderNodePort.

  C++ hands a Qt3DRender::QShaderNodePort around as a copy, so every C++
  Qt3DRender::QShaderNodePort behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QShaderNodePort yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QShaderNodePort that Python can read are attributes, 2 in all:
  'direction', 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QShaderNodePort::~QShaderNodePort()': the destructor:
    Python removes its C++ Qt3DRender::QShaderNodePort by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderNodePort is created at the first use, not by
    'Qt3DRender::QShaderNodePort(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QShaderNodePort back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QShaderNodePort.
  """

  #  The enums Qt writes inside Qt3DRender::QShaderNodePort, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Direction(CuteNum):
    """
    The enum 'Qt3DRender::QShaderNodePort::Direction' of Qt, with the 2 names
    Qt gives in it.
    """

    Input = Kee[int](0)
    Output = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderNodePort'

  #  Qt's '~Qt3DRender::QShaderNodePort()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QShaderNodePort behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender15QShaderNodePortD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderNodePort, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  direction = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @direction.GET
  def _getDirection(self) -> Direction:
    """
    Reads Qt's data member 'Qt3DRender::QShaderNodePort::Direction
    Qt3DRender::QShaderNodePort::direction'.
    """
    #  reads the data member QShaderNodePort::Direction
    #      Qt3DRender::QShaderNodePort::direction
    return QShaderNodePort.Direction(self.uglySide.call(
        'ritual_get_10Qt3DRender15QShaderNodePort9direction',
    ))

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DRender::QShaderNodePort::name'.
    """
    #  reads the data member QString Qt3DRender::QShaderNodePort::name
    return self.uglySide.call(
        'ritual_get_10Qt3DRender15QShaderNodePort4name',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @direction.SET
  def _setDirection(self, value: Direction) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderNodePort::Direction
    Qt3DRender::QShaderNodePort::direction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QShaderNodePort.Direction):
      raise TypeException('direction', value, QShaderNodePort.Direction)
    #  writes the data member QShaderNodePort::Direction
    #      Qt3DRender::QShaderNodePort::direction
    self.uglySide.call(
        'ritual_set_10Qt3DRender15QShaderNodePort9direction', value.value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DRender::QShaderNodePort::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString Qt3DRender::QShaderNodePort::name
    self.uglySide.call(
        'ritual_set_10Qt3DRender15QShaderNodePort4name', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderNodePort:
    """
    Gives a new Qt3DRender::QShaderNodePort made by Qt's copy constructor: a
    C++ Qt3DRender::QShaderNodePort of its own, which Python owns, holding
    what this one holds.
    """
    return QShaderNodePort(self)

  def __deepcopy__(self, memo: dict) -> QShaderNodePort:
    """As '__copy__': C++ copies a Qt3DRender::QShaderNodePort whole."""
    return QShaderNodePort(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderNodePort::QShaderNodePort()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodeport.html#QShaderNodePort
    """
    #  Qt3DRender::QShaderNodePort::QShaderNodePort()
    self._noteCreation(QShaderNodePort, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender15QShaderNodePortC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderNodePort) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderNodePort::QShaderNodePort(const
    Qt3DRender::QShaderNodePort &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadernodeport.html#QShaderNodePort

    Parameters
    ----------

    other : QShaderNodePort
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderNodePort,
      which stays Python's own.
    """
    #  Qt3DRender::QShaderNodePort::QShaderNodePort(const
    #      Qt3DRender::QShaderNodePort &other)
    self._noteCreation(QShaderNodePort, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender15QShaderNodePortC1ERKS0_',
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


#  Qt's 'QList<Qt3DRender::QShaderNodePort>': the list of
#  Qt3DRender::QShaderNodePort, which 'QList[QShaderNodePort]' gives. It is
#  made here, so that there is one as soon as there can be a
#  Qt3DRender::QShaderNodePort.
QList.createSpecialization(
    QShaderNodePort, 'value',
    make='ritual_list_make_Qt3DRender__QShaderNodePort',
    add='ritual_list_add_Qt3DRender__QShaderNodePort',
    size='ritual_list_size_Qt3DRender__QShaderNodePort',
    at='ritual_list_at_Qt3DRender__QShaderNodePort',
    drop='ritual_list_drop_Qt3DRender__QShaderNodePort',
)
