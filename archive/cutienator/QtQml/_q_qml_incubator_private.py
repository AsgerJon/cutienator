"""
QQmlIncubatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlincubator_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlIncubatorPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QSharedData
from . import QQmlIncubator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlComponent, QQmlContext, QQmlInstantiationInterrupt
  from . import RequiredProperties
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlComponent = WAIT['QQmlComponent']
  QQmlContext = WAIT['QQmlContext']
  QQmlInstantiationInterrupt = WAIT['QQmlInstantiationInterrupt']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlIncubatorPrivate(QSharedData):
  """
  The cute side of Qt's QQmlIncubatorPrivate: a plain Python object standing
  in front of one C++ QQmlIncubatorPrivate.

  What exists
  -----------

  Every function of Qt's QQmlIncubatorPrivate that has a ritual and that
  Python can call so far, 9 names in all: 'get', 'calculateStatus',
  'changeStatus', 'clear', 'forceCompletion', 'incubate',
  'incubateCppBasedComponent', 'requiredProperties',
  'hadTopLevelRequiredProperties'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlIncubatorPrivate that Python can
  read are attributes, 13 in all: 'subComponentToCreate', 'q', 'status',
  'mode', 'isAsynchronous', 'progress', 'errors', 'result', 'enginePriv',
  'vmeGuard', 'nextWaitingFor', 'recursion', 'initialProperties'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlIncubatorPrivate::~QQmlIncubatorPrivate()': the destructor:
    Python never removes a C++ QQmlIncubatorPrivate.
  - Qt's 'writes the data member QPointer<QObject>
    QQmlIncubatorPrivate::result': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QQmlIncubatorPrivate is created at the first use, not by
    'QQmlIncubatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlIncubatorPrivate.
  """

  #  The enums Qt writes inside QQmlIncubatorPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class HadTopLevelRequired(CuteNum):
    """
    The enum 'QQmlIncubatorPrivate::HadTopLevelRequired' of Qt, with the 2
    names Qt gives in it.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)

  class Progress(CuteNum):
    """
    The enum 'QQmlIncubatorPrivate::Progress' of Qt, with the 3 names Qt
    gives in it.
    """

    Execute = Kee[int](0)
    Completing = Kee[int](1)
    Completed = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlIncubator)
  @overload(NoneType)
  def get(
      incubator: Optional[QQmlIncubator],
  ) -> Optional[QQmlIncubatorPrivate]:
    """
    Calls Qt's 'QQmlIncubatorPrivate *QQmlIncubatorPrivate::get(QQmlIncubator
    *incubator)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlincubatorprivate.html#get

    Parameters
    ----------

    incubator : Optional[QQmlIncubator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlIncubatorPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlIncubatorPrivate *QQmlIncubatorPrivate::get(QQmlIncubator
    #      *incubator)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlIncubatorPrivate3getEP13QQmlIncubator',
        CuteMixin._addressOf(incubator),
    )
    return QQmlIncubatorPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlIncubatorPrivate'

  #  Qt's QQmlIncubatorPrivate is built on more than one class. The part of a
  #  C++ QQmlIncubatorPrivate that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSharedData': 'ritual_cast_QQmlIncubatorPrivate_QSharedData',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlIncubatorPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  subComponentToCreate = Field()
  q = Field()
  status = Field()
  mode = Field()
  isAsynchronous = Field()
  progress = Field()
  errors = Field()
  result = Field()
  enginePriv = Field()
  vmeGuard = Field()
  nextWaitingFor = Field()
  recursion = Field()
  initialProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subComponentToCreate.GET
  def _getSubComponentToCreate(self) -> int:
    """
    Reads Qt's data member 'int QQmlIncubatorPrivate::subComponentToCreate'.
    """
    #  reads the data member int QQmlIncubatorPrivate::subComponentToCreate
    return self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate20subComponentToCreate',
    )

  @q.GET
  def _getQ(self) -> Optional[QQmlIncubator]:
    """
    Reads Qt's data member 'QQmlIncubator * QQmlIncubatorPrivate::q'.
    """
    #  reads the data member QQmlIncubator * QQmlIncubatorPrivate::q
    address = self.uglySide.call('ritual_get_20QQmlIncubatorPrivate1q')
    return QQmlIncubator._cuteAt(address)

  @status.GET
  def _getStatus(self) -> QQmlIncubator.Status:
    """
    Reads Qt's data member 'QQmlIncubator::Status
    QQmlIncubatorPrivate::status'.
    """
    #  reads the data member QQmlIncubator::Status
    #      QQmlIncubatorPrivate::status
    return QQmlIncubator.Status(self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate6status',
    ))

  @mode.GET
  def _getMode(self) -> QQmlIncubator.IncubationMode:
    """
    Reads Qt's data member 'QQmlIncubator::IncubationMode
    QQmlIncubatorPrivate::mode'.
    """
    #  reads the data member QQmlIncubator::IncubationMode
    #      QQmlIncubatorPrivate::mode
    return QQmlIncubator.IncubationMode(self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate4mode',
    ))

  @isAsynchronous.GET
  def _getIsAsynchronous(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlIncubatorPrivate::isAsynchronous'.
    """
    #  reads the data member bool QQmlIncubatorPrivate::isAsynchronous
    return self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate14isAsynchronous',
    )

  @progress.GET
  def _getProgress(self) -> Progress:
    """
    Reads Qt's data member 'QQmlIncubatorPrivate::Progress
    QQmlIncubatorPrivate::progress'.
    """
    #  reads the data member Progress QQmlIncubatorPrivate::progress
    return QQmlIncubatorPrivate.Progress(self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate8progress',
    ))

  @errors.GET
  def _getErrors(self) -> QList[QQmlError]:
    """
    Reads Qt's data member 'QList<QQmlError> QQmlIncubatorPrivate::errors' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlIncubatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQmlError> QQmlIncubatorPrivate::errors
    address = self.uglySide.call('ritual_get_20QQmlIncubatorPrivate6errors')
    from . import QQmlError
    return QList[QQmlError]._cuteInside(address, self)

  @result.GET
  def _getResult(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject> QQmlIncubatorPrivate::result'.
    """
    #  reads the data member QPointer<QObject> QQmlIncubatorPrivate::result
    address = self.uglySide.call('ritual_get_20QQmlIncubatorPrivate6result')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @enginePriv.GET
  def _getEnginePriv(self) -> Optional[QQmlEnginePrivate]:
    """
    Reads Qt's data member 'QQmlEnginePrivate *
    QQmlIncubatorPrivate::enginePriv'.
    """
    #  reads the data member QQmlEnginePrivate *
    #      QQmlIncubatorPrivate::enginePriv
    address = self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate10enginePriv',
    )
    from . import QQmlEnginePrivate
    return QQmlEnginePrivate._cuteAt(address)

  @vmeGuard.GET
  def _getVmeGuard(self) -> QQmlVMEGuard:
    """
    Reads Qt's data member 'QQmlVMEGuard QQmlIncubatorPrivate::vmeGuard' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlIncubatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlVMEGuard QQmlIncubatorPrivate::vmeGuard
    address = self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate8vmeGuard',
    )
    from . import QQmlVMEGuard
    return QQmlVMEGuard._cuteInside(address, self)

  @nextWaitingFor.GET
  def _getNextWaitingFor(self) -> QIntrusiveListNode:
    """
    Reads Qt's data member 'QIntrusiveListNode
    QQmlIncubatorPrivate::nextWaitingFor' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlIncubatorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QIntrusiveListNode
    #      QQmlIncubatorPrivate::nextWaitingFor
    address = self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate14nextWaitingFor',
    )
    from . import QIntrusiveListNode
    return QIntrusiveListNode._cuteInside(address, self)

  @recursion.GET
  def _getRecursion(self) -> QRecursionNode:
    """
    Reads Qt's data member 'QRecursionNode QQmlIncubatorPrivate::recursion'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlIncubatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRecursionNode QQmlIncubatorPrivate::recursion
    address = self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate9recursion',
    )
    from . import QRecursionNode
    return QRecursionNode._cuteInside(address, self)

  @initialProperties.GET
  def _getInitialProperties(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QQmlIncubatorPrivate::initialProperties' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlIncubatorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QQmlIncubatorPrivate::initialProperties
    address = self.uglySide.call(
        'ritual_get_20QQmlIncubatorPrivate17initialProperties',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  def calculateStatus(self) -> QQmlIncubator.Status:
    """
    Calls Qt's 'QQmlIncubator::Status QQmlIncubatorPrivate::calculateStatus()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubatorprivate.html#calculateStatus

    Returns
    -------

    QQmlIncubator.Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlIncubator.Status(number)' gives.
    """
    #  QQmlIncubator::Status QQmlIncubatorPrivate::calculateStatus() const
    return QQmlIncubator.Status(self.uglySide.call(
        'ritual_ZNK20QQmlIncubatorPrivate15calculateStatusEv',
    ))

  def hadTopLevelRequiredProperties(self) -> bool:
    """
    Calls Qt's 'bool QQmlIncubatorPrivate::hadTopLevelRequiredProperties()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubatorprivate.html
    """
    #  bool QQmlIncubatorPrivate::hadTopLevelRequiredProperties() const
    return self.uglySide.call(
        'ritual_ZNK20QQmlIncubatorPrivate29hadTopLevelRequiredPropertiesEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subComponentToCreate.SET
  def _setSubComponentToCreate(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlIncubatorPrivate::subComponentToCreate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subComponentToCreate', value, int)
    #  writes the data member int QQmlIncubatorPrivate::subComponentToCreate
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate20subComponentToCreate', value,
    )

  @q.SET
  def _setQ(self, value: QQmlIncubator) -> None:
    """
    Writes Qt's data member 'QQmlIncubator * QQmlIncubatorPrivate::q'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlIncubator, NoneType)):
      raise TypeException('q', value, QQmlIncubator, NoneType)
    #  writes the data member QQmlIncubator * QQmlIncubatorPrivate::q
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate1q', self._addressOf(value),
    )

  @status.SET
  def _setStatus(self, value: QQmlIncubator.Status) -> None:
    """
    Writes Qt's data member 'QQmlIncubator::Status
    QQmlIncubatorPrivate::status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlIncubator.Status):
      raise TypeException('status', value, QQmlIncubator.Status)
    #  writes the data member QQmlIncubator::Status
    #      QQmlIncubatorPrivate::status
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate6status', value.value,
    )

  @mode.SET
  def _setMode(self, value: QQmlIncubator.IncubationMode) -> None:
    """
    Writes Qt's data member 'QQmlIncubator::IncubationMode
    QQmlIncubatorPrivate::mode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlIncubator.IncubationMode):
      raise TypeException('mode', value, QQmlIncubator.IncubationMode)
    #  writes the data member QQmlIncubator::IncubationMode
    #      QQmlIncubatorPrivate::mode
    self.uglySide.call('ritual_set_20QQmlIncubatorPrivate4mode', value.value)

  @isAsynchronous.SET
  def _setIsAsynchronous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlIncubatorPrivate::isAsynchronous'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isAsynchronous', value, bool)
    #  writes the data member bool QQmlIncubatorPrivate::isAsynchronous
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate14isAsynchronous', value,
    )

  @progress.SET
  def _setProgress(self, value: Progress) -> None:
    """
    Writes Qt's data member 'QQmlIncubatorPrivate::Progress
    QQmlIncubatorPrivate::progress'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlIncubatorPrivate.Progress):
      raise TypeException('progress', value, QQmlIncubatorPrivate.Progress)
    #  writes the data member Progress QQmlIncubatorPrivate::progress
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate8progress', value.value,
    )

  @errors.SET
  def _setErrors(self, value: QList[QQmlError]) -> None:
    """
    Writes Qt's data member 'QList<QQmlError> QQmlIncubatorPrivate::errors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlError
    if isinstance(value, (list, tuple)):
      value = QList[QQmlError](value)
    if not isinstance(value, QList[QQmlError]):
      raise TypeException('errors', value, QList[QQmlError])
    #  writes the data member QList<QQmlError> QQmlIncubatorPrivate::errors
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate6errors', self._valueOf(value),
    )

  @enginePriv.SET
  def _setEnginePriv(self, value: QQmlEnginePrivate) -> None:
    """
    Writes Qt's data member 'QQmlEnginePrivate *
    QQmlIncubatorPrivate::enginePriv'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlEnginePrivate
    if not isinstance(value, (QQmlEnginePrivate, NoneType)):
      raise TypeException('enginePriv', value, QQmlEnginePrivate, NoneType)
    #  writes the data member QQmlEnginePrivate *
    #      QQmlIncubatorPrivate::enginePriv
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate10enginePriv',
        self._addressOf(value),
    )

  @vmeGuard.SET
  def _setVmeGuard(self, value: QQmlVMEGuard) -> None:
    """
    Writes Qt's data member 'QQmlVMEGuard QQmlIncubatorPrivate::vmeGuard'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlVMEGuard
    if not isinstance(value, QQmlVMEGuard):
      raise TypeException('vmeGuard', value, QQmlVMEGuard)
    #  writes the data member QQmlVMEGuard QQmlIncubatorPrivate::vmeGuard
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate8vmeGuard', self._valueOf(value),
    )

  @nextWaitingFor.SET
  def _setNextWaitingFor(self, value: QIntrusiveListNode) -> None:
    """
    Writes Qt's data member 'QIntrusiveListNode
    QQmlIncubatorPrivate::nextWaitingFor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QIntrusiveListNode
    if not isinstance(value, QIntrusiveListNode):
      raise TypeException('nextWaitingFor', value, QIntrusiveListNode)
    #  writes the data member QIntrusiveListNode
    #      QQmlIncubatorPrivate::nextWaitingFor
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate14nextWaitingFor',
        self._valueOf(value),
    )

  @recursion.SET
  def _setRecursion(self, value: QRecursionNode) -> None:
    """
    Writes Qt's data member 'QRecursionNode QQmlIncubatorPrivate::recursion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRecursionNode
    if not isinstance(value, QRecursionNode):
      raise TypeException('recursion', value, QRecursionNode)
    #  writes the data member QRecursionNode QQmlIncubatorPrivate::recursion
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate9recursion', self._valueOf(value),
    )

  @initialProperties.SET
  def _setInitialProperties(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QQmlIncubatorPrivate::initialProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('initialProperties', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QQmlIncubatorPrivate::initialProperties
    self.uglySide.call(
        'ritual_set_20QQmlIncubatorPrivate17initialProperties',
        self._valueOf(value),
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

  @overload(QQmlIncubator, QQmlIncubator.IncubationMode)
  @overload(NoneType, QQmlIncubator.IncubationMode)
  def __init__(
      self,
      q: Optional[QQmlIncubator],
      m: QQmlIncubator.IncubationMode,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlIncubatorPrivate::QQmlIncubatorPrivate(QQmlIncubator *q,
    QQmlIncubator::IncubationMode m)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubatorprivate.html#QQmlIncubatorPrivate

    Parameters
    ----------

    q : Optional[QQmlIncubator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    m : QQmlIncubator.IncubationMode
      Passed on as its number.
    """
    #  QQmlIncubatorPrivate::QQmlIncubatorPrivate(QQmlIncubator *q,
    #      QQmlIncubator::IncubationMode m)
    self._noteCreation(QQmlIncubatorPrivate, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlIncubatorPrivateC1EP13QQmlIncubatorNS0_14Incubation'
        'ModeE',
        self._addressOf(q), m.value,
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

  @overload(QQmlIncubator.Status)
  def changeStatus(self, s: QQmlIncubator.Status) -> None:
    """
    Calls Qt's 'void QQmlIncubatorPrivate::changeStatus(QQmlIncubator::Status
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubatorprivate.html#changeStatus

    Parameters
    ----------

    s : QQmlIncubator.Status
      Passed on as its number.
    """
    #  void QQmlIncubatorPrivate::changeStatus(QQmlIncubator::Status a0)
    self.uglySide.call(
        'ritual_ZN20QQmlIncubatorPrivate12changeStatusEN13QQmlIncubator6Sta'
        'tusE',
        s.value,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlIncubatorPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlincubatorprivate.html#clear
    """
    #  void QQmlIncubatorPrivate::clear()
    self.uglySide.call('ritual_ZN20QQmlIncubatorPrivate5clearEv')

  @overload(QQmlInstantiationInterrupt)
  def forceCompletion(self, i: QQmlInstantiationInterrupt) -> None:
    """
    Calls Qt's 'void
    QQmlIncubatorPrivate::forceCompletion(QQmlInstantiationInterrupt &i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubatorprivate.html#forceCompletion

    Parameters
    ----------

    i : QQmlInstantiationInterrupt
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlIncubatorPrivate::forceCompletion(QQmlInstantiationInterrupt
    #      &i)
    self.uglySide.call(
        'ritual_ZN20QQmlIncubatorPrivate15forceCompletionER26QQmlInstantiat'
        'ionInterrupt',
        self._addressOf(i),
    )

  @overload(QQmlInstantiationInterrupt)
  def incubate(self, i: QQmlInstantiationInterrupt) -> None:
    """
    Calls Qt's 'void
    QQmlIncubatorPrivate::incubate(QQmlInstantiationInterrupt &i)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlincubatorprivate.html#incubate

    Parameters
    ----------

    i : QQmlInstantiationInterrupt
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlIncubatorPrivate::incubate(QQmlInstantiationInterrupt &i)
    self.uglySide.call(
        'ritual_ZN20QQmlIncubatorPrivate8incubateER26QQmlInstantiationInter'
        'rupt',
        self._addressOf(i),
    )

  @overload(QQmlComponent, QQmlContext)
  @overload(QQmlComponent, NoneType)
  @overload(NoneType, QQmlContext)
  @overload(NoneType, NoneType)
  def incubateCppBasedComponent(
      self,
      component: Optional[QQmlComponent],
      context: Optional[QQmlContext],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlIncubatorPrivate::incubateCppBasedComponent(QQmlComponent *component,
    QQmlContext *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubatorprivate.html

    Parameters
    ----------

    component : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlIncubatorPrivate::incubateCppBasedComponent(QQmlComponent
    #      *component, QQmlContext *context)
    self.uglySide.call(
        'ritual_ZN20QQmlIncubatorPrivate25incubateCppBasedComponentEP13QQml'
        'ComponentP11QQmlContext',
        self._addressOf(component), self._addressOf(context),
    )

  def requiredProperties(self) -> Optional[RequiredProperties]:
    """
    Calls Qt's 'RequiredProperties
    *QQmlIncubatorPrivate::requiredProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlincubatorprivate.html#requiredProperties

    Returns
    -------

    Optional[RequiredProperties]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RequiredProperties *QQmlIncubatorPrivate::requiredProperties()
    address = self.uglySide.call(
        'ritual_ZN20QQmlIncubatorPrivate18requiredPropertiesEv',
    )
    from . import RequiredProperties
    return RequiredProperties._cuteAt(address)
