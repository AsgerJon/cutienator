"""
QCanFrameProcessor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/qcanframeprocessor.h, Qt 6.12.0. Changes made here are lost,
#  save 'prepareFrame', written by hand on 2026-12-07, and
#  'ParseResult.uniqueId', written by hand on 2026-12-22, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QCanBusFrame, QCanMessageDescription, QCanUniqueIdDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanBusFrame = WAIT['QCanBusFrame']
  QCanMessageDescription = WAIT['QCanMessageDescription']
  QCanUniqueIdDescription = WAIT['QCanUniqueIdDescription']


class QCanFrameProcessor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanFrameProcessor: a plain Python object standing in
  front of one C++ QCanFrameProcessor.

  What exists
  -----------

  Every function of Qt's QCanFrameProcessor that has a ritual and that Python
  can call so far, 11 names in all: 'prepareFrame', 'parseFrame', 'error',
  'errorString', 'warnings', 'messageDescriptions', 'addMessageDescriptions',
  'setMessageDescriptions', 'clearMessageDescriptions',
  'uniqueIdDescription', 'setUniqueIdDescription'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanFrameProcessor::~QCanFrameProcessor()': the destructor: Python
    never removes a C++ QCanFrameProcessor.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QCanFrameProcessor is created at the first use, not by
    'QCanFrameProcessor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCanFrameProcessor.
  - A unique identifier of a message, Qt's 'QtCanBus::UniqueId', an enum
    with no names that only holds a number of 32 bits without a sign, is
    that number, an int: 'prepareFrame' takes one, as
    'processor.prepareFrame(0x123, {...})'. A number out of the range 0 to
    2 ** 32 - 1 is refused with 'OverflowError', and a bool or a member of
    an enum with 'TypeError', as C++ refuses them. Written by hand.
  """

  #  The enums Qt writes inside QCanFrameProcessor, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Error(CuteNum, scoped=True):
    """
    The enum 'QCanFrameProcessor::Error' of Qt, with the 5 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](0)
    InvalidFrame = Kee[int](1)
    UnsupportedFrameFormat = Kee[int](2)
    Decoding = Kee[int](3)
    Encoding = Kee[int](4)

  #  The classes Qt writes inside QCanFrameProcessor, each a class in here as
  #  in C++.

  class ParseResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCanFrameProcessor::ParseResult: a plain Python
    object standing in front of one C++ QCanFrameProcessor::ParseResult.

    C++ hands a QCanFrameProcessor::ParseResult around as a copy, so every
    C++ QCanFrameProcessor::ParseResult behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QCanFrameProcessor::ParseResult yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCanFrameProcessor::ParseResult that Python can read are attributes, 2 in
    all: 'uniqueId', 'signalValues'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCanFrameProcessor::ParseResult::~ParseResult()': the destructor:
      Python removes its C++ QCanFrameProcessor::ParseResult by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QCanFrameProcessor::ParseResult is created by
      'QCanFrameProcessor::ParseResult(...)' at once where it is handed a
      cute object, a list, a map or memory, which Qt reads as it is then, as
      C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCanFrameProcessor::ParseResult back gives a copy
      the ritual made for Python, in a new cute
      QCanFrameProcessor::ParseResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCanFrameProcessor::ParseResult'

    #  Qt's '~QCanFrameProcessor::ParseResult()'. Naming it makes this a
    #  value class: Python owns every C++ QCanFrameProcessor::ParseResult
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QCanFrameProcessor11ParseResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCanFrameProcessor::ParseResult, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    uniqueId = Field()
    signalValues = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @uniqueId.GET
    def _getUniqueId(self) -> int:
      """
      Reads Qt's data member 'QtCanBus::UniqueId
      QCanFrameProcessor::ParseResult::uniqueId', which is an int here, as in
      'prepareFrame'.
      """
      #  reads the data member QtCanBus::UniqueId
      #      QCanFrameProcessor::ParseResult::uniqueId
      return self.uglySide.call(
          'ritual_get_18QCanFrameProcessor11ParseResult8uniqueId',
      )

    @signalValues.GET
    def _getSignalValues(self) -> QMap[str, QVariant]:
      """
      Reads Qt's data member 'QVariantMap
      QCanFrameProcessor::ParseResult::signalValues' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QCanFrameProcessor::ParseResult. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVariantMap
      #      QCanFrameProcessor::ParseResult::signalValues
      address = self.uglySide.call(
          'ritual_get_18QCanFrameProcessor11ParseResult12signalValues',
      )
      from ..QtCore import QVariant
      return QMap[str, QVariant]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @uniqueId.SET
    def _setUniqueId(self, value: int) -> None:
      """
      Writes Qt's data member 'QtCanBus::UniqueId
      QCanFrameProcessor::ParseResult::uniqueId'. Anything but an int is
      refused with 'TypeError', a bool and a member of an enumerating class
      among it, and a number out of the range 0 to 2 ** 32 - 1 with
      'OverflowError', as 'prepareFrame' does.
      """
      if not isinstance(value, int):
        raise TypeException('uniqueId', value, int)
      from . import QCanMessageDescription
      number = QCanMessageDescription._cuteUniqueIdNumber(
          'QCanFrameProcessor::ParseResult::uniqueId', value)
      #  writes the data member QtCanBus::UniqueId
      #      QCanFrameProcessor::ParseResult::uniqueId
      self.uglySide.call(
          'ritual_set_18QCanFrameProcessor11ParseResult8uniqueId', number,
      )

    @signalValues.SET
    def _setSignalValues(self, value: QMap[str, QVariant]) -> None:
      """
      Writes Qt's data member 'QVariantMap
      QCanFrameProcessor::ParseResult::signalValues'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if isinstance(value, (list, tuple)):
        value = QMap[str, QVariant](value)
      if not isinstance(value, QMap[str, QVariant]):
        raise TypeException('signalValues', value, QMap[str, QVariant])
      #  writes the data member QVariantMap
      #      QCanFrameProcessor::ParseResult::signalValues
      self.uglySide.call(
          'ritual_set_18QCanFrameProcessor11ParseResult12signalValues',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ParseResult:
      """
      Gives a new QCanFrameProcessor::ParseResult made by Qt's copy
      constructor: a C++ QCanFrameProcessor::ParseResult of its own, which
      Python owns, holding what this one holds.
      """
      return QCanFrameProcessor.ParseResult(self)

    def __deepcopy__(self, memo: dict) -> ParseResult:
      """As '__copy__': C++ copies a QCanFrameProcessor::ParseResult whole."""
      return QCanFrameProcessor.ParseResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCanFrameProcessor::ParseResult::ParseResult()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanframeprocessor-parseresult.html#ParseResult
      """
      #  QCanFrameProcessor::ParseResult::ParseResult()
      self._noteCreation(
          QCanFrameProcessor.ParseResult, lambda: Rituals.callFrom(
              'QtSerialBus',
              'ritual_ZN18QCanFrameProcessor11ParseResultC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QCanFrameProcessor.ParseResult) -> None:
      """
      Calls Qt's 'QCanFrameProcessor::ParseResult::ParseResult(const
      QCanFrameProcessor::ParseResult &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanframeprocessor-parseresult.html#ParseResult

      Parameters
      ----------

      other : QCanFrameProcessor.ParseResult
        Passed on as a value: Qt reads the C++
        QCanFrameProcessor::ParseResult, which stays Python's own.
      """
      #  QCanFrameProcessor::ParseResult::ParseResult(const
      #      QCanFrameProcessor::ParseResult &other)
      self._noteCreation(
          QCanFrameProcessor.ParseResult, lambda: Rituals.callFrom(
              'QtSerialBus',
              'ritual_ZN18QCanFrameProcessor11ParseResultC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanFrameProcessor'

  #  Qt's '~QCanFrameProcessor()'. C++ cannot copy the class, and nothing of
  #  Qt takes one over, so Python owns the C++ QCanFrameProcessor behind a
  #  cute one a program made, and removes it by this ritual when the cute
  #  object goes.
  __delete_ritual__ = 'ritual_ZN18QCanFrameProcessorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def error(self) -> Error:
    """
    Calls Qt's 'Error QCanFrameProcessor::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanframeprocessor.html#error

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.
    """
    #  Error QCanFrameProcessor::error() const
    return QCanFrameProcessor.Error(self.uglySide.call(
        'ritual_ZNK18QCanFrameProcessor5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QCanFrameProcessor::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCanFrameProcessor::errorString() const
    return self.uglySide.call(
        'ritual_ZNK18QCanFrameProcessor11errorStringEv',
    )

  def warnings(self) -> QStringList:
    """
    Calls Qt's 'QStringList QCanFrameProcessor::warnings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanframeprocessor.html#warnings

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QCanFrameProcessor::warnings() const
    address = self.uglySide.call('ritual_ZNK18QCanFrameProcessor8warningsEv')
    return QStringList._cuteOwning(address)

  def messageDescriptions(self) -> QList[QCanMessageDescription]:
    """
    Calls Qt's 'QList<QCanMessageDescription>
    QCanFrameProcessor::messageDescriptions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#messageDescriptions

    Returns
    -------

    QList[QCanMessageDescription]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCanMessageDescription>
    #      QCanFrameProcessor::messageDescriptions() const
    address = self.uglySide.call(
        'ritual_ZNK18QCanFrameProcessor19messageDescriptionsEv',
    )
    from . import QCanMessageDescription
    return QList[QCanMessageDescription]._cuteOwning(address)

  def uniqueIdDescription(self) -> QCanUniqueIdDescription:
    """
    Calls Qt's 'QCanUniqueIdDescription
    QCanFrameProcessor::uniqueIdDescription() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#uniqueIdDescription

    Returns
    -------

    QCanUniqueIdDescription
      A new cute QCanUniqueIdDescription around the copy Qt gave back. Python
      owns it.
    """
    #  QCanUniqueIdDescription QCanFrameProcessor::uniqueIdDescription()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QCanFrameProcessor19uniqueIdDescriptionEv',
    )
    from . import QCanUniqueIdDescription
    return QCanUniqueIdDescription._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QCanMessageDescription])
  def setMessageDescriptions(
      self,
      descriptions: QList[QCanMessageDescription],
  ) -> None:
    """
    Calls Qt's 'void QCanFrameProcessor::setMessageDescriptions(const
    QList<QCanMessageDescription> &descriptions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#setMessageDescriptions

    Parameters
    ----------

    descriptions : QList[QCanMessageDescription]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCanFrameProcessor::setMessageDescriptions(const
    #      QList<QCanMessageDescription> &descriptions)
    self.uglySide.call(
        'ritual_ZN18QCanFrameProcessor22setMessageDescriptionsERK5QListI22Q'
        'CanMessageDescriptionE',
        self._valueOf(descriptions),
    )

  @overload(QCanUniqueIdDescription)
  def setUniqueIdDescription(
      self,
      description: QCanUniqueIdDescription,
  ) -> None:
    """
    Calls Qt's 'void QCanFrameProcessor::setUniqueIdDescription(const
    QCanUniqueIdDescription &description)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#setUniqueIdDescription

    Parameters
    ----------

    description : QCanUniqueIdDescription
      Passed on as a value: Qt reads the C++ QCanUniqueIdDescription, which
      stays Python's own.
    """
    #  void QCanFrameProcessor::setUniqueIdDescription(const
    #      QCanUniqueIdDescription &description)
    self.uglySide.call(
        'ritual_ZN18QCanFrameProcessor22setUniqueIdDescriptionERK23QCanUniq'
        'ueIdDescription',
        self._valueOf(description),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanFrameProcessor::QCanFrameProcessor()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#QCanFrameProcessor
    """
    #  QCanFrameProcessor::QCanFrameProcessor()
    self._noteCreation(QCanFrameProcessor, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN18QCanFrameProcessorC1Ev',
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

  @overload(QCanBusFrame)
  def parseFrame(self, frame: QCanBusFrame) -> ParseResult:
    """
    Calls Qt's 'ParseResult QCanFrameProcessor::parseFrame(const QCanBusFrame
    &frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanframeprocessor.html#parseFrame

    Parameters
    ----------

    frame : QCanBusFrame
      Passed on as a value: Qt reads the C++ QCanBusFrame, which stays
      Python's own.

    Returns
    -------

    ParseResult
      A new cute QCanFrameProcessor::ParseResult around the copy Qt gave
      back. Python owns it.
    """
    #  ParseResult QCanFrameProcessor::parseFrame(const QCanBusFrame &frame)
    address = self.uglySide.call(
        'ritual_ZN18QCanFrameProcessor10parseFrameERK12QCanBusFrame',
        self._valueOf(frame),
    )
    return QCanFrameProcessor.ParseResult._cuteOwning(address)

  @overload(QList[QCanMessageDescription])
  def addMessageDescriptions(
      self,
      descriptions: QList[QCanMessageDescription],
  ) -> None:
    """
    Calls Qt's 'void QCanFrameProcessor::addMessageDescriptions(const
    QList<QCanMessageDescription> &descriptions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#addMessageDescriptions

    Parameters
    ----------

    descriptions : QList[QCanMessageDescription]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCanFrameProcessor::addMessageDescriptions(const
    #      QList<QCanMessageDescription> &descriptions)
    self.uglySide.call(
        'ritual_ZN18QCanFrameProcessor22addMessageDescriptionsERK5QListI22Q'
        'CanMessageDescriptionE',
        self._valueOf(descriptions),
    )

  def clearMessageDescriptions(self) -> None:
    """
    Calls Qt's 'void QCanFrameProcessor::clearMessageDescriptions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#clearMessageDescriptions
    """
    #  void QCanFrameProcessor::clearMessageDescriptions()
    self.uglySide.call(
        'ritual_ZN18QCanFrameProcessor24clearMessageDescriptionsEv',
    )

  @overload(int, QMap[str, WAIT['QVariant']])
  def prepareFrame(
      self,
      uniqueId: int,
      signalValues: QMap[str, QVariant],
  ) -> QCanBusFrame:
    """
    Calls Qt's 'QCanBusFrame QCanFrameProcessor::prepareFrame(
    QtCanBus::UniqueId uniqueId, const QVariantMap &signalValues)'. Written
    by hand on 2026-12-07: Qt's 'QtCanBus::UniqueId' is an enum with no
    names, a number of 32 bits without a sign, and is an int here; see
    QCanMessageDescription's '_cuteUniqueIdNumber'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanframeprocessor.html#prepareFrame

    Parameters
    ----------

    uniqueId : int
      The unique identifier of the message to encode, from 0 to
      2 ** 32 - 1, as 'QCanMessageDescription.uniqueId' gives it.

    signalValues : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key
      or a value does not fit: each value a QVariant.

    Returns
    -------

    QCanBusFrame
      A new cute QCanBusFrame around the copy Qt gave back. Python owns it.
      Where Qt could not encode the frame it is an invalid frame, and
      'error' and 'errorString' say why, as in Qt.

    Raises
    ------

    TypeError
      'uniqueId' is a bool or a member of an enum.

    OverflowError
      'uniqueId' is out of the range 0 to 2 ** 32 - 1.
    """
    from . import QCanBusFrame, QCanMessageDescription
    number = QCanMessageDescription._cuteUniqueIdNumber(
        'QCanFrameProcessor::prepareFrame', uniqueId)
    #  QCanBusFrame QCanFrameProcessor::prepareFrame(QtCanBus::UniqueId
    #      uniqueId, const QVariantMap &signalValues)
    address = self.uglySide.call(
        'ritual_ZN18QCanFrameProcessor12prepareFrameEN8QtCanBus8UniqueIdERK4'
        'QMapI7QString8QVariantE',
        number, self._valueOf(signalValues),
    )
    return QCanBusFrame._cuteOwning(address)
