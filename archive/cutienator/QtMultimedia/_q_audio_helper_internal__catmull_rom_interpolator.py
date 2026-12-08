"""
QAudioHelperInternal::CatmullRomInterpolator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiohelpers_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAudioHelperInternal::CatmullRomInterpolator to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class CatmullRomInterpolator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAudioHelperInternal::CatmullRomInterpolator: a plain
  Python object standing in front of one C++
  QAudioHelperInternal::CatmullRomInterpolator.

  What exists
  -----------

  Every function of Qt's QAudioHelperInternal::CatmullRomInterpolator that
  has a ritual and that Python can call so far, 2 names in all: 'reset',
  'advancePosition'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QAudioHelperInternal::CatmullRomInterpolator that
  Python can read are attributes, 5 in all: 'm_nChannels', 'm_ratio',
  'm_iPos', 'm_fPos', 'm_inputFramesConsumed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QAudioHelperInternal::CatmullRomInterpolator::~CatmullRomInterpolator(
    )': the destructor: Python never removes a C++
    QAudioHelperInternal::CatmullRomInterpolator.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 forbidden; 1 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QAudioHelperInternal::CatmullRomInterpolator is created at the
    first use, not by 'QAudioHelperInternal::CatmullRomInterpolator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QAudioHelperInternal::CatmullRomInterpolator.
  - Each name of Qt's QAudioHelperInternal::CatmullRomInterpolator that has
    no cute function yet, 'process', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside
  #  QAudioHelperInternal::CatmullRomInterpolator, each a class in here as in
  #  C++.

  class ResampleResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QAudioHelperInternal::CatmullRomInterpolator::ResampleResult: a plain
    Python object standing in front of one C++
    QAudioHelperInternal::CatmullRomInterpolator::ResampleResult.

    C++ hands a QAudioHelperInternal::CatmullRomInterpolator::ResampleResult
    around as a copy, so every C++
    QAudioHelperInternal::CatmullRomInterpolator::ResampleResult behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QAudioHelperInternal::CatmullRomInterpolator::ResampleResult yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::
      ~ResampleResult()': the destructor: Python removes its C++
      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QAudioHelperInternal::CatmullRomInterpolator::ResampleResult is
      created at the first use, not by
      'QAudioHelperInternal::CatmullRomInterpolator::ResampleResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult back gives
      a copy the ritual made for Python, in a new cute
      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAudioHelperInternal::CatmullRomInterpolator::ResampleResult'

    #  Qt's
    #  '~QAudioHelperInternal::CatmullRomInterpolator::ResampleResult()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QAudioHelperInternal::CatmullRomInterpolator::ResampleResult behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator14ResampleResultD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ResampleResult:
      """
      Gives a new
      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult made by
      Qt's copy constructor: a C++
      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult of its
      own, which Python owns, holding what this one holds.
      """
      return CatmullRomInterpolator.ResampleResult(self)

    def __deepcopy__(self, memo: dict) -> ResampleResult:
      """As '__copy__': C++ copies a QAudioHelperInternal::CatmullRomInterpolator::ResampleResult whole."""
      return CatmullRomInterpolator.ResampleResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::
      ResampleResult()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qaudiohelperinternal-catmullrominterpolator-resampleresult.html
      """
      #  QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::
      #      ResampleResult()
      self._noteCreation(
          CatmullRomInterpolator.ResampleResult, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator14Res'
              'ampleResultC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: CatmullRomInterpolator.ResampleResult) -> None:
      """
      Notes what was given, for Qt's
      'QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::
      ResampleResult(const
      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qaudiohelperinternal-catmullrominterpolator-resampleresult.html

      Parameters
      ----------

      other : CatmullRomInterpolator.ResampleResult
        Passed on as a value: Qt reads the C++
        QAudioHelperInternal::CatmullRomInterpolator::ResampleResult, which
        stays Python's own.
      """
      #  QAudioHelperInternal::CatmullRomInterpolator::ResampleResult::
      #      ResampleResult(const
      #      QAudioHelperInternal::CatmullRomInterpolator::ResampleResult
      #      &other)
      self._noteCreation(
          CatmullRomInterpolator.ResampleResult, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator14Res'
              'ampleResultC1ERKS1_',
              self._valueOf(other),
          ))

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
  __qt_class__ = 'QAudioHelperInternal::CatmullRomInterpolator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAudioHelperInternal::CatmullRomInterpolator,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_nChannels = Field()
  m_ratio = Field()
  m_iPos = Field()
  m_fPos = Field()
  m_inputFramesConsumed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nChannels.GET
  def _getM_nChannels(self) -> int:
    """
    Reads Qt's data member 'int
    QAudioHelperInternal::CatmullRomInterpolator::m_nChannels'.
    """
    #  reads the data member int
    #      QAudioHelperInternal::CatmullRomInterpolator::m_nChannels
    return self.uglySide.call(
        'ritual_get_20QAudioHelperInternal22CatmullRomInterpolator11m_nChan'
        'nels',
    )

  @m_ratio.GET
  def _getM_ratio(self) -> float:
    """
    Reads Qt's data member 'float
    QAudioHelperInternal::CatmullRomInterpolator::m_ratio'.
    """
    #  reads the data member float
    #      QAudioHelperInternal::CatmullRomInterpolator::m_ratio
    return self.uglySide.call(
        'ritual_get_20QAudioHelperInternal22CatmullRomInterpolator7m_ratio',
    )

  @m_iPos.GET
  def _getM_iPos(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QAudioHelperInternal::CatmullRomInterpolator::m_iPos'.
    """
    #  reads the data member qsizetype
    #      QAudioHelperInternal::CatmullRomInterpolator::m_iPos
    return self.uglySide.call(
        'ritual_get_20QAudioHelperInternal22CatmullRomInterpolator6m_iPos',
    )

  @m_fPos.GET
  def _getM_fPos(self) -> float:
    """
    Reads Qt's data member 'float
    QAudioHelperInternal::CatmullRomInterpolator::m_fPos'.
    """
    #  reads the data member float
    #      QAudioHelperInternal::CatmullRomInterpolator::m_fPos
    return self.uglySide.call(
        'ritual_get_20QAudioHelperInternal22CatmullRomInterpolator6m_fPos',
    )

  @m_inputFramesConsumed.GET
  def _getM_inputFramesConsumed(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QAudioHelperInternal::CatmullRomInterpolator::m_inputFramesConsumed'.
    """
    #  reads the data member qsizetype
    #      QAudioHelperInternal::CatmullRomInterpolator::
    #      m_inputFramesConsumed
    return self.uglySide.call(
        'ritual_get_20QAudioHelperInternal22CatmullRomInterpolator21m_input'
        'FramesConsumed',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nChannels.SET
  def _setM_nChannels(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAudioHelperInternal::CatmullRomInterpolator::m_nChannels'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nChannels', value, int)
    #  writes the data member int
    #      QAudioHelperInternal::CatmullRomInterpolator::m_nChannels
    self.uglySide.call(
        'ritual_set_20QAudioHelperInternal22CatmullRomInterpolator11m_nChan'
        'nels',
        value,
    )

  @m_ratio.SET
  def _setM_ratio(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QAudioHelperInternal::CatmullRomInterpolator::m_ratio'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_ratio', value, int, float)
    #  writes the data member float
    #      QAudioHelperInternal::CatmullRomInterpolator::m_ratio
    self.uglySide.call(
        'ritual_set_20QAudioHelperInternal22CatmullRomInterpolator7m_ratio',
        value,
    )

  @m_iPos.SET
  def _setM_iPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QAudioHelperInternal::CatmullRomInterpolator::m_iPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_iPos', value, int)
    #  writes the data member qsizetype
    #      QAudioHelperInternal::CatmullRomInterpolator::m_iPos
    self.uglySide.call(
        'ritual_set_20QAudioHelperInternal22CatmullRomInterpolator6m_iPos',
        value,
    )

  @m_fPos.SET
  def _setM_fPos(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QAudioHelperInternal::CatmullRomInterpolator::m_fPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_fPos', value, int, float)
    #  writes the data member float
    #      QAudioHelperInternal::CatmullRomInterpolator::m_fPos
    self.uglySide.call(
        'ritual_set_20QAudioHelperInternal22CatmullRomInterpolator6m_fPos',
        value,
    )

  @m_inputFramesConsumed.SET
  def _setM_inputFramesConsumed(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QAudioHelperInternal::CatmullRomInterpolator::m_inputFramesConsumed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_inputFramesConsumed', value, int)
    #  writes the data member qsizetype
    #      QAudioHelperInternal::CatmullRomInterpolator::
    #      m_inputFramesConsumed
    self.uglySide.call(
        'ritual_set_20QAudioHelperInternal22CatmullRomInterpolator21m_input'
        'FramesConsumed',
        value,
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

  @overload(int, int, int)
  def __init__(
      self,
      nChannels: int,
      inputRate: int,
      outputRate: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAudioHelperInternal::CatmullRomInterpolator::CatmullRomInterpolator(int
    nChannels, int inputRate, int outputRate)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiohelperinternal-catmullrominterpolator.html

    Parameters
    ----------

    nChannels : int
      Passed on as it is.

    inputRate : int
      Passed on as it is.

    outputRate : int
      Passed on as it is.
    """
    #  QAudioHelperInternal::CatmullRomInterpolator::
    #      CatmullRomInterpolator(int nChannels, int inputRate, int
    #      outputRate)
    self._noteCreation(CatmullRomInterpolator, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN20QAudioHelperInternal22CatmullRomInterpolatorC1Eiii',
        nChannels, inputRate, outputRate,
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QAudioHelperInternal::CatmullRomInterpolator::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiohelperinternal-catmullrominterpolator.html
    """
    #  void QAudioHelperInternal::CatmullRomInterpolator::reset()
    self.uglySide.call(
        'ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator5resetEv',
    )

  def advancePosition(self) -> None:
    """
    Calls Qt's 'void
    QAudioHelperInternal::CatmullRomInterpolator::advancePosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaudiohelperinternal-catmullrominterpolator.html
    """
    #  void QAudioHelperInternal::CatmullRomInterpolator::advancePosition()
    self.uglySide.call(
        'ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator15advancePo'
        'sitionEv',
    )

  @staticmethod
  def process(*__, **_) -> Never:
    """
    Qt's 'ResampleResult (QSpan<const float>, QSpan<float>) noexcept
    __attribute__
    QAudioHelperInternal::CatmullRomInterpolator::process(QSpan<const float>
    input, QSpan<float> output)': the compiler refuses its ritual as it would
    be written here: expected ')'.
    """
    raise NotImplementedError(
        "'QAudioHelperInternal.CatmullRomInterpolator.process' has no cute "
        "function yet. Qt's 'ResampleResult (QSpan<const float>, "
        "QSpan<float>) noexcept __attribute__ "
        "QAudioHelperInternal::CatmullRomInterpolator::process(QSpan<const "
        "float> input, QSpan<float> output)': the compiler refuses its "
        "ritual as it would be written here: expected ')'.")
