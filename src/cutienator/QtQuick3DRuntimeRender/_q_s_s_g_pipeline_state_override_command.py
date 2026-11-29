"""
QSSGPipelineStateOverrideCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGPipelineStateOverrideCommand to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']


class QSSGPipelineStateOverrideCommand(QSSGCommand):
  """
  The cute side of Qt's QSSGPipelineStateOverrideCommand: a plain Python
  object standing in front of one C++ QSSGPipelineStateOverrideCommand.

  It is built on the cute 'QSSGCommand', as Qt's
  QSSGPipelineStateOverrideCommand is built on Qt's QSSGCommand, and has
  everything that class has.

  C++ hands a QSSGPipelineStateOverrideCommand around as a copy, so every C++
  QSSGPipelineStateOverrideCommand behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGPipelineStateOverrideCommand that has a ritual
  and that Python can call so far, 1 name in all: 'addDebug'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSSGPipelineStateOverrideCommand::~QSSGPipelineStateOverrideCommand()':
    the destructor: Python removes its C++ QSSGPipelineStateOverrideCommand
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGPipelineStateOverrideCommand is created at the first use, not
    by 'QSSGPipelineStateOverrideCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGPipelineStateOverrideCommand back gives a copy
    the ritual made for Python, in a new cute
    QSSGPipelineStateOverrideCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGPipelineStateOverrideCommand'

  #  Qt's '~QSSGPipelineStateOverrideCommand()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGPipelineStateOverrideCommand behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QSSGPipelineStateOverrideCommandD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGPipelineStateOverrideCommand:
    """
    Gives a new QSSGPipelineStateOverrideCommand made by Qt's copy
    constructor: a C++ QSSGPipelineStateOverrideCommand of its own, which
    Python owns, holding what this one holds.
    """
    return QSSGPipelineStateOverrideCommand(self)

  def __deepcopy__(self, memo: dict) -> QSSGPipelineStateOverrideCommand:
    """As '__copy__': C++ copies a QSSGPipelineStateOverrideCommand whole."""
    return QSSGPipelineStateOverrideCommand(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgpipelinestateoverridecommand.html
    """
    #  QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand()
    self._noteCreation(
        QSSGPipelineStateOverrideCommand, lambda: Rituals.call(
            'ritual_ZN32QSSGPipelineStateOverrideCommandC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGPipelineStateOverrideCommand) -> None:
    """
    Notes what was given, for Qt's
    'QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand(const
    QSSGPipelineStateOverrideCommand &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgpipelinestateoverridecommand.html

    Parameters
    ----------

    other : QSSGPipelineStateOverrideCommand
      Passed on as a value: Qt reads the C++
      QSSGPipelineStateOverrideCommand, which stays Python's own.
    """
    #  QSSGPipelineStateOverrideCommand::
    #      QSSGPipelineStateOverrideCommand(const
    #      QSSGPipelineStateOverrideCommand &other)
    self._noteCreation(
        QSSGPipelineStateOverrideCommand, lambda: Rituals.call(
            'ritual_ZN32QSSGPipelineStateOverrideCommandC1ERKS_',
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
    Calls Qt's 'void QSSGPipelineStateOverrideCommand::addDebug(QDebug
    &stream) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgpipelinestateoverridecommand.html#addDebug

    Parameters
    ----------

    stream : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGPipelineStateOverrideCommand::addDebug(QDebug &stream) const
    self.uglySide.call(
        'ritual_ZNK32QSSGPipelineStateOverrideCommand8addDebugER6QDebug',
        self._addressOf(stream),
    )
