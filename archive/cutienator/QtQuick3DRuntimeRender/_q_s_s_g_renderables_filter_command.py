"""
QSSGRenderablesFilterCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderablesFilterCommand to be private: it declares the class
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

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QSSGRenderablesFilterCommand(QSSGCommand):
  """
  The cute side of Qt's QSSGRenderablesFilterCommand: a plain Python object
  standing in front of one C++ QSSGRenderablesFilterCommand.

  It is built on the cute 'QSSGCommand', as Qt's QSSGRenderablesFilterCommand
  is built on Qt's QSSGCommand, and has everything that class has.

  C++ hands a QSSGRenderablesFilterCommand around as a copy, so every C++
  QSSGRenderablesFilterCommand behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderablesFilterCommand that has a ritual and
  that Python can call so far, 1 name in all: 'addDebug'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRenderablesFilterCommand that Python can read are attributes, 2 in all:
  'layerMask', 'renderableTypes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderablesFilterCommand::~QSSGRenderablesFilterCommand()': the
    destructor: Python removes its C++ QSSGRenderablesFilterCommand by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderablesFilterCommand is created at the first use, not by
    'QSSGRenderablesFilterCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderablesFilterCommand back gives a copy the
    ritual made for Python, in a new cute QSSGRenderablesFilterCommand.
  """

  #  The enums Qt writes inside QSSGRenderablesFilterCommand, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class RenderableType(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderablesFilterCommand::RenderableType' of Qt, with the 3
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    NULL = Kee[int](0)
    Opaque = Kee[int](1)
    Transparent = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderablesFilterCommand'

  #  Qt's '~QSSGRenderablesFilterCommand()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRenderablesFilterCommand behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QSSGRenderablesFilterCommandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderablesFilterCommand, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  layerMask = Field()
  renderableTypes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layerMask.GET
  def _getLayerMask(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderablesFilterCommand::layerMask'.
    """
    #  reads the data member quint32 QSSGRenderablesFilterCommand::layerMask
    return self.uglySide.call(
        'ritual_get_28QSSGRenderablesFilterCommand9layerMask',
    )

  @renderableTypes.GET
  def _getRenderableTypes(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderablesFilterCommand::RenderableTypeT
    QSSGRenderablesFilterCommand::renderableTypes'.
    """
    #  reads the data member RenderableTypeT
    #      QSSGRenderablesFilterCommand::renderableTypes
    return self.uglySide.call(
        'ritual_get_28QSSGRenderablesFilterCommand15renderableTypes',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layerMask.SET
  def _setLayerMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRenderablesFilterCommand::layerMask'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('layerMask', value, int)
    #  writes the data member quint32 QSSGRenderablesFilterCommand::layerMask
    self.uglySide.call(
        'ritual_set_28QSSGRenderablesFilterCommand9layerMask', value,
    )

  @renderableTypes.SET
  def _setRenderableTypes(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderablesFilterCommand::RenderableTypeT
    QSSGRenderablesFilterCommand::renderableTypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('renderableTypes', value, int)
    #  writes the data member RenderableTypeT
    #      QSSGRenderablesFilterCommand::renderableTypes
    self.uglySide.call(
        'ritual_set_28QSSGRenderablesFilterCommand15renderableTypes', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderablesFilterCommand:
    """
    Gives a new QSSGRenderablesFilterCommand made by Qt's copy constructor: a
    C++ QSSGRenderablesFilterCommand of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGRenderablesFilterCommand(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderablesFilterCommand:
    """As '__copy__': C++ copies a QSSGRenderablesFilterCommand whole."""
    return QSSGRenderablesFilterCommand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderablesFilterCommand::QSSGRenderablesFilterCommand()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablesfiltercommand.html
    """
    #  QSSGRenderablesFilterCommand::QSSGRenderablesFilterCommand()
    self._noteCreation(
        QSSGRenderablesFilterCommand, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGRenderablesFilterCommandC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderablesFilterCommand) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderablesFilterCommand::QSSGRenderablesFilterCommand(const
    QSSGRenderablesFilterCommand &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablesfiltercommand.html

    Parameters
    ----------

    other : QSSGRenderablesFilterCommand
      Passed on as a value: Qt reads the C++ QSSGRenderablesFilterCommand,
      which stays Python's own.
    """
    #  QSSGRenderablesFilterCommand::QSSGRenderablesFilterCommand(const
    #      QSSGRenderablesFilterCommand &other)
    self._noteCreation(
        QSSGRenderablesFilterCommand, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGRenderablesFilterCommandC1ERKS_',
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

  @overload(QDebug)
  def addDebug(self, stream: QDebug) -> None:
    """
    Calls Qt's 'void QSSGRenderablesFilterCommand::addDebug(QDebug &stream)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderablesfiltercommand.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderablesFilterCommand::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK28QSSGRenderablesFilterCommand8addDebugER6QDebug',
        self._addressOf(stream),
    )
