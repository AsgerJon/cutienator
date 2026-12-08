"""
QScxmlExecutableContent::Send binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutableContent::Send to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QScxmlExecutableContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class Send(QScxmlExecutableContent.Instruction):
  """
  The cute side of Qt's QScxmlExecutableContent::Send: a plain Python object
  standing in front of one C++ QScxmlExecutableContent::Send.

  It is built on the cute 'QScxmlExecutableContent::Instruction', as Qt's
  QScxmlExecutableContent::Send is built on Qt's
  QScxmlExecutableContent::Instruction, and has everything that class has.

  C++ hands a QScxmlExecutableContent::Send around as a copy, so every C++
  QScxmlExecutableContent::Send behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QScxmlExecutableContent::Send that has a ritual and
  that Python can call so far, 4 names in all: 'kind', 'paramsOffset',
  'size', 'calculateExtraSize'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QScxmlExecutableContent::Send that
  Python can read are attributes, 13 in all: 'instructionLocation', 'event',
  'eventexpr', 'type', 'typeexpr', 'target', 'targetexpr', 'id',
  'idLocation', 'delay', 'delayexpr', 'content', 'contentexpr'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::Send::~Send()': the destructor: Python
    removes its C++ QScxmlExecutableContent::Send by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::Send is created at the first use, not by
    'QScxmlExecutableContent::Send(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::Send back gives a copy the
    ritual made for Python, in a new cute QScxmlExecutableContent::Send.
  - Each name of Qt's QScxmlExecutableContent::Send that has no cute function
    yet, 'params', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def kind() -> QScxmlExecutableContent.Instruction.InstructionType:
    """
    Calls Qt's 'InstructionType QScxmlExecutableContent::Send::kind()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-send.html#kind

    Returns
    -------

    QScxmlExecutableContent.Instruction.InstructionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QScxmlExecutableContent.Instruction.InstructionType(number)' gives.
    """
    #  InstructionType QScxmlExecutableContent::Send::kind()
    return QScxmlExecutableContent.Instruction.InstructionType(
        Rituals.callFrom(
            'QtScxml', 'ritual_ZN23QScxmlExecutableContent4Send4kindEv',
        ))

  @staticmethod
  @overload(int, int)
  def calculateExtraSize(paramCount: int, nameCount: int) -> int:
    """
    Calls Qt's 'int QScxmlExecutableContent::Send::calculateExtraSize(int
    paramCount, int nameCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-send.html

    Parameters
    ----------

    paramCount : int
      Passed on as it is.

    nameCount : int
      Passed on as it is.
    """
    #  int QScxmlExecutableContent::Send::calculateExtraSize(int paramCount,
    #      int nameCount)
    return Rituals.callFrom(
        'QtScxml',
        'ritual_ZN23QScxmlExecutableContent4Send18calculateExtraSizeEii',
        paramCount, nameCount,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::Send'

  #  Qt's '~QScxmlExecutableContent::Send()'. Naming it makes this a value
  #  class: Python owns every C++ QScxmlExecutableContent::Send behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent4SendD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlExecutableContent::Send, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  instructionLocation = Field()
  event = Field()
  eventexpr = Field()
  type = Field()
  typeexpr = Field()
  target = Field()
  targetexpr = Field()
  id = Field()
  idLocation = Field()
  delay = Field()
  delayexpr = Field()
  content = Field()
  contentexpr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @instructionLocation.GET
  def _getInstructionLocation(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::instructionLocation'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::Send::instructionLocation
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send19instructionLocation',
    )

  @event.GET
  def _getEvent(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::event'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Send::event
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send5event',
    )

  @eventexpr.GET
  def _getEventexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::eventexpr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::Send::eventexpr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send9eventexpr',
    )

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::type'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Send::type
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send4type',
    )

  @typeexpr.GET
  def _getTypeexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::typeexpr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::Send::typeexpr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send8typeexpr',
    )

  @target.GET
  def _getTarget(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::target'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Send::target
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send6target',
    )

  @targetexpr.GET
  def _getTargetexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::targetexpr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::Send::targetexpr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send10targetexpr',
    )

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::id'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Send::id
    return self.uglySide.call('ritual_get_23QScxmlExecutableContent4Send2id')

  @idLocation.GET
  def _getIdLocation(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::idLocation'.
    """
    #  reads the data member StringId
    #      QScxmlExecutableContent::Send::idLocation
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send10idLocation',
    )

  @delay.GET
  def _getDelay(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::delay'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Send::delay
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send5delay',
    )

  @delayexpr.GET
  def _getDelayexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::delayexpr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::Send::delayexpr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send9delayexpr',
    )

  @content.GET
  def _getContent(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::content'.
    """
    #  reads the data member StringId QScxmlExecutableContent::Send::content
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send7content',
    )

  @contentexpr.GET
  def _getContentexpr(self) -> int:
    """
    Reads Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::contentexpr'.
    """
    #  reads the data member EvaluatorId
    #      QScxmlExecutableContent::Send::contentexpr
    return self.uglySide.call(
        'ritual_get_23QScxmlExecutableContent4Send11contentexpr',
    )

  def paramsOffset(self) -> int:
    """
    Calls Qt's 'int QScxmlExecutableContent::Send::paramsOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-send.html#paramsOffset
    """
    #  int QScxmlExecutableContent::Send::paramsOffset() const
    return self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent4Send12paramsOffsetEv',
    )

  def size(self) -> int:
    """
    Calls Qt's 'int QScxmlExecutableContent::Send::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-send.html#size
    """
    #  int QScxmlExecutableContent::Send::size() const
    return self.uglySide.call(
        'ritual_ZNK23QScxmlExecutableContent4Send4sizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @instructionLocation.SET
  def _setInstructionLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::instructionLocation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('instructionLocation', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::Send::instructionLocation
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send19instructionLocation',
        value,
    )

  @event.SET
  def _setEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::event'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('event', value, int)
    #  writes the data member StringId QScxmlExecutableContent::Send::event
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send5event', value,
    )

  @eventexpr.SET
  def _setEventexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::eventexpr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('eventexpr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::Send::eventexpr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send9eventexpr', value,
    )

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member StringId QScxmlExecutableContent::Send::type
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send4type', value,
    )

  @typeexpr.SET
  def _setTypeexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::typeexpr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('typeexpr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::Send::typeexpr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send8typeexpr', value,
    )

  @target.SET
  def _setTarget(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::target'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('target', value, int)
    #  writes the data member StringId QScxmlExecutableContent::Send::target
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send6target', value,
    )

  @targetexpr.SET
  def _setTargetexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::targetexpr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('targetexpr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::Send::targetexpr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send10targetexpr', value,
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::id'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member StringId QScxmlExecutableContent::Send::id
    self.uglySide.call('ritual_set_23QScxmlExecutableContent4Send2id', value)

  @idLocation.SET
  def _setIdLocation(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::idLocation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('idLocation', value, int)
    #  writes the data member StringId
    #      QScxmlExecutableContent::Send::idLocation
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send10idLocation', value,
    )

  @delay.SET
  def _setDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::delay'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('delay', value, int)
    #  writes the data member StringId QScxmlExecutableContent::Send::delay
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send5delay', value,
    )

  @delayexpr.SET
  def _setDelayexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::delayexpr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('delayexpr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::Send::delayexpr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send9delayexpr', value,
    )

  @content.SET
  def _setContent(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::StringId
    QScxmlExecutableContent::Send::content'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('content', value, int)
    #  writes the data member StringId QScxmlExecutableContent::Send::content
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send7content', value,
    )

  @contentexpr.SET
  def _setContentexpr(self, value: int) -> None:
    """
    Writes Qt's data member 'QScxmlExecutableContent::EvaluatorId
    QScxmlExecutableContent::Send::contentexpr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contentexpr', value, int)
    #  writes the data member EvaluatorId
    #      QScxmlExecutableContent::Send::contentexpr
    self.uglySide.call(
        'ritual_set_23QScxmlExecutableContent4Send11contentexpr', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Send:
    """
    Gives a new QScxmlExecutableContent::Send made by Qt's copy constructor:
    a C++ QScxmlExecutableContent::Send of its own, which Python owns,
    holding what this one holds.
    """
    return Send(self)

  def __deepcopy__(self, memo: dict) -> Send:
    """As '__copy__': C++ copies a QScxmlExecutableContent::Send whole."""
    return Send(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QScxmlExecutableContent::Send::Send()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-send.html#Send
    """
    #  QScxmlExecutableContent::Send::Send()
    self._noteCreation(Send, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent4SendC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Send) -> None:
    """
    Notes what was given, for Qt's 'QScxmlExecutableContent::Send::Send(const
    QScxmlExecutableContent::Send &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-send.html#Send

    Parameters
    ----------

    other : Send
      Passed on as a value: Qt reads the C++ QScxmlExecutableContent::Send,
      which stays Python's own.
    """
    #  QScxmlExecutableContent::Send::Send(const
    #      QScxmlExecutableContent::Send &other)
    self._noteCreation(Send, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent4SendC1ERKS0_',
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

  @staticmethod
  def params(*__, **_) -> Never:
    """
    - Qt's 'const Array<ParameterInfo>
      *QScxmlExecutableContent::Send::params() const': the compiler refuses
      its ritual as it would be written here: no template named 'Array'; did
      you mean 'QScxmlExecutableContent::Array'?.
    - Qt's 'Array<ParameterInfo> *QScxmlExecutableContent::Send::params()':
      the compiler refuses its ritual as it would be written here: no
      template named 'Array'; did you mean 'QScxmlExecutableContent::Array'?.
    """
    raise NotImplementedError(
        "'QScxmlExecutableContent.Send.params' has no cute function yet. "
        "Qt's 'const Array<ParameterInfo> "
        "*QScxmlExecutableContent::Send::params() const': the compiler "
        "refuses its ritual as it would be written here: no template named "
        "'Array'; did you mean 'QScxmlExecutableContent::Array'?. Qt's "
        "'Array<ParameterInfo> *QScxmlExecutableContent::Send::params()': "
        "the compiler refuses its ritual as it would be written here: no "
        "template named 'Array'; did you mean "
        "'QScxmlExecutableContent::Array'?.")
