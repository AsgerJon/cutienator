"""
QFutureInterfaceBasePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfutureinterface_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFutureInterfaceBasePrivate to be private: it declares the class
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

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QFutureInterfaceBase, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QFutureCallOutEvent, QFutureCallOutInterface, QThreadPool
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFutureCallOutEvent = WAIT['QFutureCallOutEvent']
  QFutureCallOutInterface = WAIT['QFutureCallOutInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFutureInterfaceBasePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFutureInterfaceBasePrivate: a plain Python object
  standing in front of one C++ QFutureInterfaceBasePrivate.

  What exists
  -----------

  Every function of Qt's QFutureInterfaceBasePrivate that has a ritual and
  that Python can call so far, 11 names in all: 'pool',
  'internal_resultCount', 'internal_isResultReadyAt',
  'internal_waitForNextResult', 'internal_setThrottled', 'sendCallOut',
  'sendCallOuts', 'connectOutputInterface', 'disconnectOutputInterface',
  'setState', 'cancelImpl'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QFutureInterfaceBasePrivate that
  Python can read are attributes, 16 in all: 'outputConnections',
  'progressTime', 'runnable', 'm_pool', 'continuationData',
  'nonConcludedParent', 'refCount', 'state', 'm_progressValue',
  'm_expectedResultCount', 'launchAsync', 'isValid', 'hasException',
  'addResultsIfCanceled', 'continuationExecuted', 'continuationType'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFutureInterfaceBasePrivate::~QFutureInterfaceBasePrivate()': the
    destructor: Python never removes a C++ QFutureInterfaceBasePrivate.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QFutureInterfaceBasePrivate is created at the first use, not by
    'QFutureInterfaceBasePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFutureInterfaceBasePrivate.
  - Each name of Qt's QFutureInterfaceBasePrivate that has no cute function
    yet, 'internal_updateProgress', 'internal_updateProgressValue', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QFutureInterfaceBasePrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class CancelOption(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QFutureInterfaceBasePrivate::CancelOption' of Qt, with
    the 2 names Qt gives in it. Qt names the type of its combinations
    'QFutureInterfaceBasePrivate::CancelOptions'. C++ keeps these names
    inside the enum, so the class that holds the enum does not have them.
    """

    NULL = 0x0
    CancelContinuations = 0x1

  CancelOptions = CancelOption

  class ContinuationState(CuteNum):
    """
    The enum 'QFutureInterfaceBasePrivate::ContinuationState' of Qt, with the
    3 names Qt gives in it.
    """

    Default = Kee[int](0)
    Canceled = Kee[int](1)
    Cleaned = Kee[int](2)

  #  The classes Qt writes inside QFutureInterfaceBasePrivate, each a class
  #  in here as in C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFutureInterfaceBasePrivate::Data: a plain Python
    object standing in front of one C++ QFutureInterfaceBasePrivate::Data.

    What exists
    -----------

    No function of Qt's QFutureInterfaceBasePrivate::Data yet. None can be
    made from Python: one comes out of a function of another class that gives
    one back. The data members of Qt's QFutureInterfaceBasePrivate::Data that
    Python can read are attributes, 2 in all: 'm_results',
    'm_exceptionStore'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'void QFutureInterfaceBasePrivate::Data::setException(const
      std::exception_ptr &e)': names 'std::exception_ptr', which has no cute
      class yet.
    - Qt's 'QFutureInterfaceBasePrivate::Data::~Data()': the destructor:
      Python never removes a C++ QFutureInterfaceBasePrivate::Data.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 forbidden.

    What to expect
    --------------

    - The C++ QFutureInterfaceBasePrivate::Data is created at the first use,
      not by 'QFutureInterfaceBasePrivate::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QFutureInterfaceBasePrivate::Data.
    - Each name of Qt's QFutureInterfaceBasePrivate::Data that has no cute
      function yet, 'setException', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFutureInterfaceBasePrivate::Data'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFutureInterfaceBasePrivate::Data, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_results = Field()
    m_exceptionStore = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_results.GET
    def _getM_results(self) -> QtPrivate.ResultStoreBase:
      """
      Reads Qt's data member 'QtPrivate::ResultStoreBase
      QFutureInterfaceBasePrivate::Data::m_results' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QFutureInterfaceBasePrivate::Data. It keeps this object alive while it
      is held.
      """
      #  reads the data member QtPrivate::ResultStoreBase
      #      QFutureInterfaceBasePrivate::Data::m_results
      address = self.uglySide.call(
          'ritual_get_27QFutureInterfaceBasePrivate4Data9m_results',
      )
      return QtPrivate.ResultStoreBase._cuteInside(address, self)

    @m_exceptionStore.GET
    def _getM_exceptionStore(self) -> QtPrivate.ExceptionStore:
      """
      Reads Qt's data member 'QtPrivate::ExceptionStore
      QFutureInterfaceBasePrivate::Data::m_exceptionStore' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QFutureInterfaceBasePrivate::Data. It keeps this object
      alive while it is held.
      """
      #  reads the data member QtPrivate::ExceptionStore
      #      QFutureInterfaceBasePrivate::Data::m_exceptionStore
      address = self.uglySide.call(
          'ritual_get_27QFutureInterfaceBasePrivate4Data16m_exceptionStore',
      )
      return QtPrivate.ExceptionStore._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_results.SET
    def _setM_results(self, value: QtPrivate.ResultStoreBase) -> None:
      """
      Writes Qt's data member 'QtPrivate::ResultStoreBase
      QFutureInterfaceBasePrivate::Data::m_results'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.ResultStoreBase):
        raise TypeException('m_results', value, QtPrivate.ResultStoreBase)
      #  writes the data member QtPrivate::ResultStoreBase
      #      QFutureInterfaceBasePrivate::Data::m_results
      self.uglySide.call(
          'ritual_set_27QFutureInterfaceBasePrivate4Data9m_results',
          self._valueOf(value),
      )

    @m_exceptionStore.SET
    def _setM_exceptionStore(self, value: QtPrivate.ExceptionStore) -> None:
      """
      Writes Qt's data member 'QtPrivate::ExceptionStore
      QFutureInterfaceBasePrivate::Data::m_exceptionStore'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.ExceptionStore):
        raise TypeException(
            'm_exceptionStore', value, QtPrivate.ExceptionStore)
      #  writes the data member QtPrivate::ExceptionStore
      #      QFutureInterfaceBasePrivate::Data::m_exceptionStore
      self.uglySide.call(
          'ritual_set_27QFutureInterfaceBasePrivate4Data16m_exceptionStore',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

    @staticmethod
    def setException(*__, **_) -> Never:
      """
      Qt's 'void QFutureInterfaceBasePrivate::Data::setException(const
      std::exception_ptr &e)': names 'std::exception_ptr', which has no cute
      class yet.
      """
      raise NotImplementedError(
          "'QFutureInterfaceBasePrivate.Data.setException' has no cute "
          "function yet. Qt's 'void "
          "QFutureInterfaceBasePrivate::Data::setException(const "
          "std::exception_ptr &e)': names 'std::exception_ptr', which has "
          "no cute class yet.")

  class ProgressData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFutureInterfaceBasePrivate::ProgressData: a plain
    Python object standing in front of one C++
    QFutureInterfaceBasePrivate::ProgressData.

    C++ hands a QFutureInterfaceBasePrivate::ProgressData around as a copy,
    so every C++ QFutureInterfaceBasePrivate::ProgressData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QFutureInterfaceBasePrivate::ProgressData yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QFutureInterfaceBasePrivate::ProgressData that Python can read are
    attributes, 3 in all: 'minimum', 'maximum', 'text'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFutureInterfaceBasePrivate::ProgressData::~ProgressData()': the
      destructor: Python removes its C++
      QFutureInterfaceBasePrivate::ProgressData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QFutureInterfaceBasePrivate::ProgressData is created at the
      first use, not by 'QFutureInterfaceBasePrivate::ProgressData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFutureInterfaceBasePrivate::ProgressData back
      gives a copy the ritual made for Python, in a new cute
      QFutureInterfaceBasePrivate::ProgressData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFutureInterfaceBasePrivate::ProgressData'

    #  Qt's '~QFutureInterfaceBasePrivate::ProgressData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QFutureInterfaceBasePrivate::ProgressData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QFutureInterfaceBasePrivate12ProgressDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFutureInterfaceBasePrivate::ProgressData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    minimum = Field()
    maximum = Field()
    text = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @minimum.GET
    def _getMinimum(self) -> int:
      """
      Reads Qt's data member 'int
      QFutureInterfaceBasePrivate::ProgressData::minimum'.
      """
      #  reads the data member int
      #      QFutureInterfaceBasePrivate::ProgressData::minimum
      return self.uglySide.call(
          'ritual_get_27QFutureInterfaceBasePrivate12ProgressData7minimum',
      )

    @maximum.GET
    def _getMaximum(self) -> int:
      """
      Reads Qt's data member 'int
      QFutureInterfaceBasePrivate::ProgressData::maximum'.
      """
      #  reads the data member int
      #      QFutureInterfaceBasePrivate::ProgressData::maximum
      return self.uglySide.call(
          'ritual_get_27QFutureInterfaceBasePrivate12ProgressData7maximum',
      )

    @text.GET
    def _getText(self) -> str:
      """
      Reads Qt's data member 'QString
      QFutureInterfaceBasePrivate::ProgressData::text'.
      """
      #  reads the data member QString
      #      QFutureInterfaceBasePrivate::ProgressData::text
      return self.uglySide.call(
          'ritual_get_27QFutureInterfaceBasePrivate12ProgressData4text',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @minimum.SET
    def _setMinimum(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QFutureInterfaceBasePrivate::ProgressData::minimum'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('minimum', value, int)
      #  writes the data member int
      #      QFutureInterfaceBasePrivate::ProgressData::minimum
      self.uglySide.call(
          'ritual_set_27QFutureInterfaceBasePrivate12ProgressData7minimum',
          value,
      )

    @maximum.SET
    def _setMaximum(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QFutureInterfaceBasePrivate::ProgressData::maximum'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maximum', value, int)
      #  writes the data member int
      #      QFutureInterfaceBasePrivate::ProgressData::maximum
      self.uglySide.call(
          'ritual_set_27QFutureInterfaceBasePrivate12ProgressData7maximum',
          value,
      )

    @text.SET
    def _setText(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QFutureInterfaceBasePrivate::ProgressData::text'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('text', value, str)
      #  writes the data member QString
      #      QFutureInterfaceBasePrivate::ProgressData::text
      self.uglySide.call(
          'ritual_set_27QFutureInterfaceBasePrivate12ProgressData4text',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ProgressData:
      """
      Gives a new QFutureInterfaceBasePrivate::ProgressData made by Qt's copy
      constructor: a C++ QFutureInterfaceBasePrivate::ProgressData of its
      own, which Python owns, holding what this one holds.
      """
      return QFutureInterfaceBasePrivate.ProgressData(self)

    def __deepcopy__(self, memo: dict) -> ProgressData:
      """As '__copy__': C++ copies a QFutureInterfaceBasePrivate::ProgressData whole."""
      return QFutureInterfaceBasePrivate.ProgressData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QFutureInterfaceBasePrivate::ProgressData::ProgressData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-progressdata.html
      """
      #  QFutureInterfaceBasePrivate::ProgressData::ProgressData()
      self._noteCreation(
          QFutureInterfaceBasePrivate.ProgressData, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN27QFutureInterfaceBasePrivate12ProgressDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QFutureInterfaceBasePrivate.ProgressData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QFutureInterfaceBasePrivate::ProgressData::ProgressData(const
      QFutureInterfaceBasePrivate::ProgressData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-progressdata.html

      Parameters
      ----------

      other : QFutureInterfaceBasePrivate.ProgressData
        Passed on as a value: Qt reads the C++
        QFutureInterfaceBasePrivate::ProgressData, which stays Python's own.
      """
      #  QFutureInterfaceBasePrivate::ProgressData::ProgressData(const
      #      QFutureInterfaceBasePrivate::ProgressData &other)
      self._noteCreation(
          QFutureInterfaceBasePrivate.ProgressData, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN27QFutureInterfaceBasePrivate12ProgressDataC1ERKS0_',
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

  class RefCount(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFutureInterfaceBasePrivate::RefCount: a plain
    Python object standing in front of one C++
    QFutureInterfaceBasePrivate::RefCount.

    C++ hands a QFutureInterfaceBasePrivate::RefCount around as a copy, so
    every C++ QFutureInterfaceBasePrivate::RefCount behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QFutureInterfaceBasePrivate::RefCount that has a
    ritual and that Python can call so far, 6 names in all: 'ref', 'deref',
    'load', 'refT', 'derefT', 'loadT'. It can be made from Python, in 2 ways;
    see '__init__'. The data members of Qt's
    QFutureInterfaceBasePrivate::RefCount that Python can read are
    attributes, 2 in all: 'm_refCount', 'm_refCountT'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFutureInterfaceBasePrivate::RefCount::~RefCount()': the
      destructor: Python removes its C++
      QFutureInterfaceBasePrivate::RefCount by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QFutureInterfaceBasePrivate::RefCount is created at the first
      use, not by 'QFutureInterfaceBasePrivate::RefCount(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFutureInterfaceBasePrivate::RefCount back gives a
      copy the ritual made for Python, in a new cute
      QFutureInterfaceBasePrivate::RefCount.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFutureInterfaceBasePrivate::RefCount'

    #  What C++ makes a QFutureInterfaceBasePrivate::RefCount of, unasked,
    #  where a QFutureInterfaceBasePrivate::RefCount is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QFutureInterfaceBasePrivate::RefCount is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('int',)

    #  Qt's '~QFutureInterfaceBasePrivate::RefCount()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QFutureInterfaceBasePrivate::RefCount behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN27QFutureInterfaceBasePrivate8RefCountD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFutureInterfaceBasePrivate::RefCount, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    m_refCount = Field()
    m_refCountT = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_refCount.GET
    def _getM_refCount(self) -> QAtomicInt:
      """
      Reads Qt's data member 'QAtomicInt
      QFutureInterfaceBasePrivate::RefCount::m_refCount' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QFutureInterfaceBasePrivate::RefCount. It keeps this
      object alive while it is held.
      """
      #  reads the data member QAtomicInt
      #      QFutureInterfaceBasePrivate::RefCount::m_refCount
      address = self.uglySide.call(
          'ritual_get_27QFutureInterfaceBasePrivate8RefCount10m_refCount',
      )
      from . import QAtomicInt
      return QAtomicInt._cuteInside(address, self)

    @m_refCountT.GET
    def _getM_refCountT(self) -> QAtomicInt:
      """
      Reads Qt's data member 'QAtomicInt
      QFutureInterfaceBasePrivate::RefCount::m_refCountT' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QFutureInterfaceBasePrivate::RefCount. It keeps this
      object alive while it is held.
      """
      #  reads the data member QAtomicInt
      #      QFutureInterfaceBasePrivate::RefCount::m_refCountT
      address = self.uglySide.call(
          'ritual_get_27QFutureInterfaceBasePrivate8RefCount11m_refCountT',
      )
      from . import QAtomicInt
      return QAtomicInt._cuteInside(address, self)

    def load(self) -> int:
      """
      Calls Qt's 'int QFutureInterfaceBasePrivate::RefCount::load() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html#load
      """
      #  int QFutureInterfaceBasePrivate::RefCount::load() const
      return self.uglySide.call(
          'ritual_ZNK27QFutureInterfaceBasePrivate8RefCount4loadEv',
      )

    def loadT(self) -> int:
      """
      Calls Qt's 'int QFutureInterfaceBasePrivate::RefCount::loadT() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html#loadT
      """
      #  int QFutureInterfaceBasePrivate::RefCount::loadT() const
      return self.uglySide.call(
          'ritual_ZNK27QFutureInterfaceBasePrivate8RefCount5loadTEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_refCount.SET
    def _setM_refCount(self, value: QAtomicInt) -> None:
      """
      Writes Qt's data member 'QAtomicInt
      QFutureInterfaceBasePrivate::RefCount::m_refCount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QAtomicInt
      if not isinstance(value, QAtomicInt):
        raise TypeException('m_refCount', value, QAtomicInt)
      #  writes the data member QAtomicInt
      #      QFutureInterfaceBasePrivate::RefCount::m_refCount
      self.uglySide.call(
          'ritual_set_27QFutureInterfaceBasePrivate8RefCount10m_refCount',
          self._valueOf(value),
      )

    @m_refCountT.SET
    def _setM_refCountT(self, value: QAtomicInt) -> None:
      """
      Writes Qt's data member 'QAtomicInt
      QFutureInterfaceBasePrivate::RefCount::m_refCountT'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QAtomicInt
      if not isinstance(value, QAtomicInt):
        raise TypeException('m_refCountT', value, QAtomicInt)
      #  writes the data member QAtomicInt
      #      QFutureInterfaceBasePrivate::RefCount::m_refCountT
      self.uglySide.call(
          'ritual_set_27QFutureInterfaceBasePrivate8RefCount11m_refCountT',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RefCount:
      """
      Gives a new QFutureInterfaceBasePrivate::RefCount made by Qt's copy
      constructor: a C++ QFutureInterfaceBasePrivate::RefCount of its own,
      which Python owns, holding what this one holds.
      """
      return QFutureInterfaceBasePrivate.RefCount(self)

    def __deepcopy__(self, memo: dict) -> RefCount:
      """As '__copy__': C++ copies a QFutureInterfaceBasePrivate::RefCount whole."""
      return QFutureInterfaceBasePrivate.RefCount(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(int)
    @overload(int, int)
    def __init__(self, r: int = 0, rt: int = 0) -> None:
      """
      Notes what was given, for Qt's
      'QFutureInterfaceBasePrivate::RefCount::RefCount(int r, int rt)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html

      Parameters
      ----------

      r : int
        Passed on as it is. May be left out, as in Qt: it is then 0.

      rt : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  QFutureInterfaceBasePrivate::RefCount::RefCount(int r, int rt)
      self._noteCreation(
          QFutureInterfaceBasePrivate.RefCount, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN27QFutureInterfaceBasePrivate8RefCountC1Eii',
              r, rt,
          ))

    @overload(THIS)
    def __init__(self, other: QFutureInterfaceBasePrivate.RefCount) -> None:
      """
      Notes what was given, for Qt's
      'QFutureInterfaceBasePrivate::RefCount::RefCount(const
      QFutureInterfaceBasePrivate::RefCount &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html

      Parameters
      ----------

      other : QFutureInterfaceBasePrivate.RefCount
        Passed on as a value: Qt reads the C++
        QFutureInterfaceBasePrivate::RefCount, which stays Python's own.
      """
      #  QFutureInterfaceBasePrivate::RefCount::RefCount(const
      #      QFutureInterfaceBasePrivate::RefCount &other)
      self._noteCreation(
          QFutureInterfaceBasePrivate.RefCount, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN27QFutureInterfaceBasePrivate8RefCountC1ERKS0_',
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

    def ref(self) -> bool:
      """
      Calls Qt's 'bool QFutureInterfaceBasePrivate::RefCount::ref()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html#ref
      """
      #  bool QFutureInterfaceBasePrivate::RefCount::ref()
      return self.uglySide.call(
          'ritual_ZN27QFutureInterfaceBasePrivate8RefCount3refEv',
      )

    def deref(self) -> bool:
      """
      Calls Qt's 'bool QFutureInterfaceBasePrivate::RefCount::deref()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html#deref
      """
      #  bool QFutureInterfaceBasePrivate::RefCount::deref()
      return self.uglySide.call(
          'ritual_ZN27QFutureInterfaceBasePrivate8RefCount5derefEv',
      )

    def refT(self) -> bool:
      """
      Calls Qt's 'bool QFutureInterfaceBasePrivate::RefCount::refT()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html#refT
      """
      #  bool QFutureInterfaceBasePrivate::RefCount::refT()
      return self.uglySide.call(
          'ritual_ZN27QFutureInterfaceBasePrivate8RefCount4refTEv',
      )

    def derefT(self) -> bool:
      """
      Calls Qt's 'bool QFutureInterfaceBasePrivate::RefCount::derefT()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfutureinterfacebaseprivate-refcount.html#derefT
      """
      #  bool QFutureInterfaceBasePrivate::RefCount::derefT()
      return self.uglySide.call(
          'ritual_ZN27QFutureInterfaceBasePrivate8RefCount6derefTEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFutureInterfaceBasePrivate'

  #  What C++ makes a QFutureInterfaceBasePrivate of, unasked, where a
  #  QFutureInterfaceBasePrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QFutureInterfaceBasePrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QFutureInterfaceBase.State',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFutureInterfaceBasePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  outputConnections = Field()
  progressTime = Field()
  runnable = Field()
  m_pool = Field()
  continuationData = Field()
  nonConcludedParent = Field()
  refCount = Field()
  state = Field()
  m_progressValue = Field()
  m_expectedResultCount = Field()
  launchAsync = Field()
  isValid = Field()
  hasException = Field()
  addResultsIfCanceled = Field()
  continuationExecuted = Field()
  continuationType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @outputConnections.GET
  def _getOutputConnections(self) -> QList[QFutureCallOutInterface]:
    """
    Reads Qt's data member 'QList<QFutureCallOutInterface *>
    QFutureInterfaceBasePrivate::outputConnections' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QFutureInterfaceBasePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QFutureCallOutInterface *>
    #      QFutureInterfaceBasePrivate::outputConnections
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate17outputConnections',
    )
    from . import QFutureCallOutInterface
    return QList[QFutureCallOutInterface]._cuteInside(address, self)

  @progressTime.GET
  def _getProgressTime(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QFutureInterfaceBasePrivate::progressTime' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QFutureInterfaceBasePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QFutureInterfaceBasePrivate::progressTime
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate12progressTime',
    )
    from . import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @runnable.GET
  def _getRunnable(self) -> Optional[QRunnable]:
    """
    Reads Qt's data member 'QRunnable *
    QFutureInterfaceBasePrivate::runnable'.
    """
    #  reads the data member QRunnable *
    #      QFutureInterfaceBasePrivate::runnable
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate8runnable',
    )
    from . import QRunnable
    return QRunnable._cuteAt(address)

  @m_pool.GET
  def _getM_pool(self) -> Optional[QThreadPool]:
    """
    Reads Qt's data member 'QThreadPool *
    QFutureInterfaceBasePrivate::m_pool'.
    """
    #  reads the data member QThreadPool *
    #      QFutureInterfaceBasePrivate::m_pool
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate6m_pool',
    )
    from . import QThreadPool
    return QThreadPool._cuteAt(address)

  @continuationData.GET
  def _getContinuationData(self) -> Optional[QFutureInterfaceBasePrivate]:
    """
    Reads Qt's data member 'QFutureInterfaceBasePrivate *
    QFutureInterfaceBasePrivate::continuationData'.
    """
    #  reads the data member QFutureInterfaceBasePrivate *
    #      QFutureInterfaceBasePrivate::continuationData
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate16continuationData',
    )
    return QFutureInterfaceBasePrivate._cuteAt(address)

  @nonConcludedParent.GET
  def _getNonConcludedParent(self) -> Optional[QFutureInterfaceBasePrivate]:
    """
    Reads Qt's data member 'QFutureInterfaceBasePrivate *
    QFutureInterfaceBasePrivate::nonConcludedParent'.
    """
    #  reads the data member QFutureInterfaceBasePrivate *
    #      QFutureInterfaceBasePrivate::nonConcludedParent
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate18nonConcludedParent',
    )
    return QFutureInterfaceBasePrivate._cuteAt(address)

  @refCount.GET
  def _getRefCount(self) -> RefCount:
    """
    Reads Qt's data member 'QFutureInterfaceBasePrivate::RefCount
    QFutureInterfaceBasePrivate::refCount' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QFutureInterfaceBasePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member RefCount QFutureInterfaceBasePrivate::refCount
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate8refCount',
    )
    return QFutureInterfaceBasePrivate.RefCount._cuteInside(address, self)

  @state.GET
  def _getState(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QFutureInterfaceBasePrivate::state' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFutureInterfaceBasePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QFutureInterfaceBasePrivate::state
    address = self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate5state',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @m_progressValue.GET
  def _getM_progressValue(self) -> int:
    """
    Reads Qt's data member 'int
    QFutureInterfaceBasePrivate::m_progressValue'.
    """
    #  reads the data member int QFutureInterfaceBasePrivate::m_progressValue
    return self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate15m_progressValue',
    )

  @m_expectedResultCount.GET
  def _getM_expectedResultCount(self) -> int:
    """
    Reads Qt's data member 'int
    QFutureInterfaceBasePrivate::m_expectedResultCount'.
    """
    #  reads the data member int
    #      QFutureInterfaceBasePrivate::m_expectedResultCount
    return self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate21m_expectedResultCount',
    )

  @launchAsync.GET
  def _getLaunchAsync(self) -> bool:
    """
    Reads Qt's data member 'bool QFutureInterfaceBasePrivate::launchAsync'.
    """
    #  reads the data member bool QFutureInterfaceBasePrivate::launchAsync
    return self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate11launchAsync',
    )

  @isValid.GET
  def _getIsValid(self) -> bool:
    """
    Reads Qt's data member 'bool QFutureInterfaceBasePrivate::isValid'.
    """
    #  reads the data member bool QFutureInterfaceBasePrivate::isValid
    return self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate7isValid',
    )

  @hasException.GET
  def _getHasException(self) -> bool:
    """
    Reads Qt's data member 'bool QFutureInterfaceBasePrivate::hasException'.
    """
    #  reads the data member bool QFutureInterfaceBasePrivate::hasException
    return self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate12hasException',
    )

  @addResultsIfCanceled.GET
  def _getAddResultsIfCanceled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QFutureInterfaceBasePrivate::addResultsIfCanceled'.
    """
    #  reads the data member bool
    #      QFutureInterfaceBasePrivate::addResultsIfCanceled
    return self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate20addResultsIfCanceled',
    )

  @continuationExecuted.GET
  def _getContinuationExecuted(self) -> bool:
    """
    Reads Qt's data member 'bool
    QFutureInterfaceBasePrivate::continuationExecuted'.
    """
    #  reads the data member bool
    #      QFutureInterfaceBasePrivate::continuationExecuted
    return self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate20continuationExecuted',
    )

  @continuationType.GET
  def _getContinuationType(self) -> QFutureInterfaceBase.ContinuationType:
    """
    Reads Qt's data member 'QFutureInterfaceBase::ContinuationType
    QFutureInterfaceBasePrivate::continuationType'.
    """
    #  reads the data member QFutureInterfaceBase::ContinuationType
    #      QFutureInterfaceBasePrivate::continuationType
    return QFutureInterfaceBase.ContinuationType(self.uglySide.call(
        'ritual_get_27QFutureInterfaceBasePrivate16continuationType',
    ))

  def pool(self) -> Optional[QThreadPool]:
    """
    Calls Qt's 'QThreadPool *QFutureInterfaceBasePrivate::pool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html#pool

    Returns
    -------

    Optional[QThreadPool]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThreadPool *QFutureInterfaceBasePrivate::pool() const
    address = self.uglySide.call(
        'ritual_ZNK27QFutureInterfaceBasePrivate4poolEv',
    )
    from . import QThreadPool
    return QThreadPool._cuteAt(address)

  def internal_resultCount(self) -> int:
    """
    Calls Qt's 'int QFutureInterfaceBasePrivate::internal_resultCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html
    """
    #  int QFutureInterfaceBasePrivate::internal_resultCount() const
    return self.uglySide.call(
        'ritual_ZNK27QFutureInterfaceBasePrivate20internal_resultCountEv',
    )

  @overload(int)
  def internal_isResultReadyAt(self, index: int) -> bool:
    """
    Calls Qt's 'bool
    QFutureInterfaceBasePrivate::internal_isResultReadyAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QFutureInterfaceBasePrivate::internal_isResultReadyAt(int index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK27QFutureInterfaceBasePrivate24internal_isResultReadyAtE'
        'i',
        index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @outputConnections.SET
  def _setOutputConnections(
      self,
      value: QList[QFutureCallOutInterface],
  ) -> None:
    """
    Writes Qt's data member 'QList<QFutureCallOutInterface *>
    QFutureInterfaceBasePrivate::outputConnections'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QFutureCallOutInterface
    if isinstance(value, (list, tuple)):
      value = QList[QFutureCallOutInterface](value)
    if not isinstance(value, QList[QFutureCallOutInterface]):
      raise TypeException(
          'outputConnections', value, QList[QFutureCallOutInterface])
    #  writes the data member QList<QFutureCallOutInterface *>
    #      QFutureInterfaceBasePrivate::outputConnections
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate17outputConnections',
        self._valueOf(value),
    )

  @progressTime.SET
  def _setProgressTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QFutureInterfaceBasePrivate::progressTime'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('progressTime', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QFutureInterfaceBasePrivate::progressTime
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate12progressTime',
        self._valueOf(value),
    )

  @runnable.SET
  def _setRunnable(self, value: QRunnable) -> None:
    """
    Writes Qt's data member 'QRunnable *
    QFutureInterfaceBasePrivate::runnable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRunnable
    if not isinstance(value, (QRunnable, NoneType)):
      raise TypeException('runnable', value, QRunnable, NoneType)
    #  writes the data member QRunnable *
    #      QFutureInterfaceBasePrivate::runnable
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate8runnable',
        self._addressOf(value, 'QRunnable'),
    )

  @m_pool.SET
  def _setM_pool(self, value: QThreadPool) -> None:
    """
    Writes Qt's data member 'QThreadPool *
    QFutureInterfaceBasePrivate::m_pool'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QThreadPool
    if not isinstance(value, (QThreadPool, NoneType)):
      raise TypeException('m_pool', value, QThreadPool, NoneType)
    #  writes the data member QThreadPool *
    #      QFutureInterfaceBasePrivate::m_pool
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate6m_pool',
        self._addressOf(value),
    )

  @continuationData.SET
  def _setContinuationData(self, value: QFutureInterfaceBasePrivate) -> None:
    """
    Writes Qt's data member 'QFutureInterfaceBasePrivate *
    QFutureInterfaceBasePrivate::continuationData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QFutureInterfaceBasePrivate, NoneType)):
      raise TypeException(
          'continuationData', value, QFutureInterfaceBasePrivate, NoneType)
    #  writes the data member QFutureInterfaceBasePrivate *
    #      QFutureInterfaceBasePrivate::continuationData
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate16continuationData',
        self._addressOf(value),
    )

  @nonConcludedParent.SET
  def _setNonConcludedParent(
      self,
      value: QFutureInterfaceBasePrivate,
  ) -> None:
    """
    Writes Qt's data member 'QFutureInterfaceBasePrivate *
    QFutureInterfaceBasePrivate::nonConcludedParent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QFutureInterfaceBasePrivate, NoneType)):
      raise TypeException(
          'nonConcludedParent', value, QFutureInterfaceBasePrivate, NoneType)
    #  writes the data member QFutureInterfaceBasePrivate *
    #      QFutureInterfaceBasePrivate::nonConcludedParent
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate18nonConcludedParent',
        self._addressOf(value),
    )

  @refCount.SET
  def _setRefCount(self, value: RefCount) -> None:
    """
    Writes Qt's data member 'QFutureInterfaceBasePrivate::RefCount
    QFutureInterfaceBasePrivate::refCount'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFutureInterfaceBasePrivate.RefCount):
      raise TypeException(
          'refCount', value, QFutureInterfaceBasePrivate.RefCount)
    #  writes the data member RefCount QFutureInterfaceBasePrivate::refCount
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate8refCount',
        self._valueOf(value),
    )

  @state.SET
  def _setState(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QFutureInterfaceBasePrivate::state'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('state', value, QAtomicInt)
    #  writes the data member QAtomicInt QFutureInterfaceBasePrivate::state
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate5state',
        self._valueOf(value),
    )

  @m_progressValue.SET
  def _setM_progressValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QFutureInterfaceBasePrivate::m_progressValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_progressValue', value, int)
    #  writes the data member int
    #      QFutureInterfaceBasePrivate::m_progressValue
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate15m_progressValue', value,
    )

  @m_expectedResultCount.SET
  def _setM_expectedResultCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QFutureInterfaceBasePrivate::m_expectedResultCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_expectedResultCount', value, int)
    #  writes the data member int
    #      QFutureInterfaceBasePrivate::m_expectedResultCount
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate21m_expectedResultCount',
        value,
    )

  @launchAsync.SET
  def _setLaunchAsync(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFutureInterfaceBasePrivate::launchAsync'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('launchAsync', value, bool)
    #  writes the data member bool QFutureInterfaceBasePrivate::launchAsync
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate11launchAsync', value,
    )

  @isValid.SET
  def _setIsValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFutureInterfaceBasePrivate::isValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isValid', value, bool)
    #  writes the data member bool QFutureInterfaceBasePrivate::isValid
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate7isValid', value,
    )

  @hasException.SET
  def _setHasException(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFutureInterfaceBasePrivate::hasException'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasException', value, bool)
    #  writes the data member bool QFutureInterfaceBasePrivate::hasException
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate12hasException', value,
    )

  @addResultsIfCanceled.SET
  def _setAddResultsIfCanceled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QFutureInterfaceBasePrivate::addResultsIfCanceled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('addResultsIfCanceled', value, bool)
    #  writes the data member bool
    #      QFutureInterfaceBasePrivate::addResultsIfCanceled
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate20addResultsIfCanceled',
        value,
    )

  @continuationExecuted.SET
  def _setContinuationExecuted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QFutureInterfaceBasePrivate::continuationExecuted'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('continuationExecuted', value, bool)
    #  writes the data member bool
    #      QFutureInterfaceBasePrivate::continuationExecuted
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate20continuationExecuted',
        value,
    )

  @continuationType.SET
  def _setContinuationType(
      self,
      value: QFutureInterfaceBase.ContinuationType,
  ) -> None:
    """
    Writes Qt's data member 'QFutureInterfaceBase::ContinuationType
    QFutureInterfaceBasePrivate::continuationType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFutureInterfaceBase.ContinuationType):
      raise TypeException(
          'continuationType', value, QFutureInterfaceBase.ContinuationType)
    #  writes the data member QFutureInterfaceBase::ContinuationType
    #      QFutureInterfaceBasePrivate::continuationType
    self.uglySide.call(
        'ritual_set_27QFutureInterfaceBasePrivate16continuationType',
        value.value,
    )

  @overload(QFutureInterfaceBase.State)
  def setState(self, state: QFutureInterfaceBase.State) -> None:
    """
    Calls Qt's 'void
    QFutureInterfaceBasePrivate::setState(QFutureInterfaceBase::State
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html#setState

    Parameters
    ----------

    state : QFutureInterfaceBase.State
      Passed on as its number.
    """
    #  void QFutureInterfaceBasePrivate::setState(QFutureInterfaceBase::State
    #      state)
    self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate8setStateEN20QFutureInterfac'
        'eBase5StateE',
        state.value,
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

  @overload(QFutureInterfaceBase.State)
  def __init__(self, initialState: QFutureInterfaceBase.State) -> None:
    """
    Notes what was given, for Qt's
    'QFutureInterfaceBasePrivate::QFutureInterfaceBasePrivate(
    QFutureInterfaceBase::State initialState)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html

    Parameters
    ----------

    initialState : QFutureInterfaceBase.State
      Passed on as its number.
    """
    #  QFutureInterfaceBasePrivate::QFutureInterfaceBasePrivate(
    #      QFutureInterfaceBase::State initialState)
    self._noteCreation(QFutureInterfaceBasePrivate, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN27QFutureInterfaceBasePrivateC1EN20QFutureInterfaceBase5S'
        'tateE',
        initialState.value,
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

  def internal_waitForNextResult(self) -> bool:
    """
    Calls Qt's 'bool
    QFutureInterfaceBasePrivate::internal_waitForNextResult()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html
    """
    #  bool QFutureInterfaceBasePrivate::internal_waitForNextResult()
    return self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate26internal_waitForNextResult'
        'Ev',
    )

  @overload(bool)
  def internal_setThrottled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBasePrivate::internal_setThrottled(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QFutureInterfaceBasePrivate::internal_setThrottled(bool enable)
    self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate21internal_setThrottledEb',
        enable,
    )

  @overload(QFutureCallOutEvent)
  def sendCallOut(self, callOut: QFutureCallOutEvent) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBasePrivate::sendCallOut(const
    QFutureCallOutEvent &callOut)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html#sendCallOut

    Parameters
    ----------

    callOut : QFutureCallOutEvent
      Passed on as a value: Qt reads the C++ QFutureCallOutEvent, which stays
      Python's own.
    """
    #  void QFutureInterfaceBasePrivate::sendCallOut(const
    #      QFutureCallOutEvent &callOut)
    self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate11sendCallOutERK19QFutureCal'
        'lOutEvent',
        self._valueOf(callOut),
    )

  @overload(QFutureCallOutEvent, QFutureCallOutEvent)
  def sendCallOuts(
      self,
      callOut1: QFutureCallOutEvent,
      callOut2: QFutureCallOutEvent,
  ) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBasePrivate::sendCallOuts(const
    QFutureCallOutEvent &callOut1, const QFutureCallOutEvent &callOut2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html#sendCallOuts

    Parameters
    ----------

    callOut1 : QFutureCallOutEvent
      Passed on as a value: Qt reads the C++ QFutureCallOutEvent, which stays
      Python's own.

    callOut2 : QFutureCallOutEvent
      Passed on as a value: Qt reads the C++ QFutureCallOutEvent, which stays
      Python's own.
    """
    #  void QFutureInterfaceBasePrivate::sendCallOuts(const
    #      QFutureCallOutEvent &callOut1, const QFutureCallOutEvent
    #      &callOut2)
    self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate12sendCallOutsERK19QFutureCa'
        'llOutEventS2_',
        self._valueOf(callOut1), self._valueOf(callOut2),
    )

  @overload(QFutureCallOutInterface)
  @overload(NoneType)
  def connectOutputInterface(
      self,
      iface: Optional[QFutureCallOutInterface],
  ) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBasePrivate::connectOutputInterface(
    QFutureCallOutInterface *iface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html

    Parameters
    ----------

    iface : Optional[QFutureCallOutInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFutureInterfaceBasePrivate::connectOutputInterface(
    #      QFutureCallOutInterface *iface)
    self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate22connectOutputInterfaceEP23'
        'QFutureCallOutInterface',
        self._addressOf(iface, 'QFutureCallOutInterface'),
    )

  @overload(QFutureCallOutInterface)
  @overload(NoneType)
  def disconnectOutputInterface(
      self,
      iface: Optional[QFutureCallOutInterface],
  ) -> None:
    """
    Calls Qt's 'void QFutureInterfaceBasePrivate::disconnectOutputInterface(
    QFutureCallOutInterface *iface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html

    Parameters
    ----------

    iface : Optional[QFutureCallOutInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFutureInterfaceBasePrivate::disconnectOutputInterface(
    #      QFutureCallOutInterface *iface)
    self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate25disconnectOutputInterfaceE'
        'P23QFutureCallOutInterface',
        self._addressOf(iface, 'QFutureCallOutInterface'),
    )

  @overload(QFutureInterfaceBase.CancelMode, CancelOptions)
  def cancelImpl(
      self,
      mode: QFutureInterfaceBase.CancelMode,
      options: CancelOptions,
  ) -> None:
    """
    Calls Qt's 'void
    QFutureInterfaceBasePrivate::cancelImpl(QFutureInterfaceBase::CancelMode
    mode, CancelOptions options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfutureinterfacebaseprivate.html#cancelImpl

    Parameters
    ----------

    mode : QFutureInterfaceBase.CancelMode
      Passed on as its number.

    options : CancelOptions
      Passed on as its number.
    """
    #  void QFutureInterfaceBasePrivate::cancelImpl(QFutureInterfaceBase::
    #      CancelMode mode, CancelOptions options)
    self.uglySide.call(
        'ritual_ZN27QFutureInterfaceBasePrivate10cancelImplEN20QFutureInter'
        'faceBase10CancelModeE6QFlagsINS_12CancelOptionEE',
        mode.value, options.value,
    )

  @staticmethod
  def internal_updateProgress(*__, **_) -> Never:
    """
    Qt's 'bool QFutureInterfaceBasePrivate::internal_updateProgress(int
    progress, const QString &progressText)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'MaxProgressEmitsPerSecond'.
    """
    raise NotImplementedError(
        "'QFutureInterfaceBasePrivate.internal_updateProgress' has no cute "
        "function yet. Qt's 'bool "
        "QFutureInterfaceBasePrivate::internal_updateProgress(int progress, "
        "const QString &progressText)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'MaxProgressEmitsPerSecond'.")

  @staticmethod
  def internal_updateProgressValue(*__, **_) -> Never:
    """
    Qt's 'bool QFutureInterfaceBasePrivate::internal_updateProgressValue(int
    progress)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'MaxProgressEmitsPerSecond'.
    """
    raise NotImplementedError(
        "'QFutureInterfaceBasePrivate.internal_updateProgressValue' has no "
        "cute function yet. Qt's 'bool "
        "QFutureInterfaceBasePrivate::internal_updateProgressValue(int "
        "progress)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'MaxProgressEmitsPerSecond'.")
