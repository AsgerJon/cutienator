"""
QScxmlExecutionEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutionEngine to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlStateMachine = WAIT['QScxmlStateMachine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlExecutionEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutionEngine: a plain Python object standing
  in front of one C++ QScxmlExecutionEngine.

  What exists
  -----------

  No function of Qt's QScxmlExecutionEngine yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QScxmlExecutionEngine
  that Python can read are attributes, 2 in all: 'stateMachine', 'extraData';
  see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 5 functions Qt declares: 2 forbidden; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QScxmlExecutionEngine is created at the first use, not by
    'QScxmlExecutionEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlExecutionEngine.
  - Each name of Qt's QScxmlExecutionEngine that has no cute function yet,
    'execute', 'step', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutionEngine'

  #  What C++ makes a QScxmlExecutionEngine of, unasked, where a
  #  QScxmlExecutionEngine is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QScxmlExecutionEngine is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QScxmlStateMachine',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutionEngine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  stateMachine = Field()
  extraData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stateMachine.GET
  def _getStateMachine(self) -> Optional[QScxmlStateMachine]:
    """
    Reads Qt's data member 'QScxmlStateMachine *
    QScxmlExecutionEngine::stateMachine'.
    """
    #  reads the data member QScxmlStateMachine *
    #      QScxmlExecutionEngine::stateMachine
    address = self.uglySide.call(
        'ritual_get_21QScxmlExecutionEngine12stateMachine',
    )
    from . import QScxmlStateMachine
    return QScxmlStateMachine._cuteAt(address)

  @extraData.GET
  def _getExtraData(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QScxmlExecutionEngine::extraData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScxmlExecutionEngine. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariant QScxmlExecutionEngine::extraData
    address = self.uglySide.call(
        'ritual_get_21QScxmlExecutionEngine9extraData',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stateMachine.SET
  def _setStateMachine(self, value: QScxmlStateMachine) -> None:
    """
    Writes Qt's data member 'QScxmlStateMachine *
    QScxmlExecutionEngine::stateMachine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QScxmlStateMachine
    if not isinstance(value, (QScxmlStateMachine, NoneType)):
      raise TypeException(
          'stateMachine', value, QScxmlStateMachine, NoneType)
    #  writes the data member QScxmlStateMachine *
    #      QScxmlExecutionEngine::stateMachine
    self.uglySide.call(
        'ritual_set_21QScxmlExecutionEngine12stateMachine',
        self._addressOf(value),
    )

  @extraData.SET
  def _setExtraData(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QScxmlExecutionEngine::extraData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('extraData', value, QVariant)
    #  writes the data member QVariant QScxmlExecutionEngine::extraData
    self.uglySide.call(
        'ritual_set_21QScxmlExecutionEngine9extraData', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QScxmlStateMachine)
  @overload(NoneType)
  def __init__(self, stateMachine: Optional[QScxmlStateMachine]) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutionEngine::QScxmlExecutionEngine(QScxmlStateMachine
    *stateMachine)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutionengine.html#QScxmlExecutionEngine

    Parameters
    ----------

    stateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScxmlExecutionEngine::QScxmlExecutionEngine(QScxmlStateMachine
    #      *stateMachine)
    self._noteCreation(QScxmlExecutionEngine, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN21QScxmlExecutionEngineC1EP18QScxmlStateMachine',
        self._addressOf(stateMachine),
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

  @staticmethod
  def execute(*__, **_) -> Never:
    """
    Qt's 'bool
    QScxmlExecutionEngine::execute(QScxmlExecutableContent::ContainerId ip,
    const QVariant &extraData)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: unknown type
    name 'ContainerId'; did you mean 'QScxmlExecutableContent::ContainerId'?.
    """
    raise NotImplementedError(
        "'QScxmlExecutionEngine.execute' has no cute function yet. Qt's "
        "'bool "
        "QScxmlExecutionEngine::execute(QScxmlExecutableContent::ContainerId"
        " ip, const QVariant &extraData)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "unknown type name 'ContainerId'; did you mean "
        "'QScxmlExecutableContent::ContainerId'?.")

  @staticmethod
  def step(*__, **_) -> Never:
    """
    Qt's 'const QScxmlExecutableContent::InstructionId
    *QScxmlExecutionEngine::step(const QScxmlExecutableContent::InstructionId
    *ip, bool *ok)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: unknown type name
    'InstructionId'; did you mean 'QScxmlExecutableContent::InstructionId'?.
    """
    raise NotImplementedError(
        "'QScxmlExecutionEngine.step' has no cute function yet. Qt's 'const "
        "QScxmlExecutableContent::InstructionId "
        "*QScxmlExecutionEngine::step(const "
        "QScxmlExecutableContent::InstructionId *ip, bool *ok)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'InstructionId'; "
        "did you mean 'QScxmlExecutableContent::InstructionId'?.")
