"""
QtPrivate::QPropertyBindingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost, save
#  'd_ref', written by hand on 2026-12-06, and 'notifyObserver_helper',
#  written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterable, List, Never, Optional, Tuple

  from . import QBindingStorage, QPropertyBindingPrivate
  from . import QPropertyProxyBindingData, QUntypedPropertyBinding
  from . import QUntypedPropertyData
  from . import QPropertyBindingPrivatePtr, QPropertyObserverPointer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBindingStorage = WAIT['QBindingStorage']
  QUntypedPropertyBinding = WAIT['QUntypedPropertyBinding']
  QUntypedPropertyData = WAIT['QUntypedPropertyData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyBindingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::QPropertyBindingData: a plain Python
  object standing in front of one C++ QtPrivate::QPropertyBindingData.

  What exists
  -----------

  Every function of Qt's QtPrivate::QPropertyBindingData that has a ritual
  and that Python can call so far, 14 names in all: 'hasBinding',
  'isNotificationDelayed', 'setBinding', 'binding', 'evaluateIfDirty',
  'removeBinding', 'registerWithCurrentlyEvaluatingBinding',
  'notifyObservers', 'd', 'proxyData',
  'registerWithCurrentlyEvaluatingBinding_helper', 'removeBinding_helper',
  'd_ref', 'notifyObserver_helper'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QtPrivate::QPropertyBindingData
  that Python can read are attributes, 1 in all: 'd_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QPropertyBindingData::QPropertyBindingData(
    QPropertyBindingData &&other)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QtPrivate::QPropertyBindingData::~QPropertyBindingData()': the
    destructor: Python never removes a C++ QtPrivate::QPropertyBindingData.

  What has no ritual
  ------------------

  3 of the 22 functions Qt declares: 3 forbidden. The 1 more RitualGenerator
  leaves out, as it gives a type that could not be passed, 'd_ref', has a
  ritual written by hand on 2026-11-25.

  What to expect
  --------------

  - The C++ QtPrivate::QPropertyBindingData is created at the first use, not
    by 'QtPrivate::QPropertyBindingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtPrivate::QPropertyBindingData.
  - Qt's function giving its number by reference, 'd_ref', is written by
    hand: it gives a 'ctypes.c_size_t' standing at the number, whose
    'value' reads and writes it in place. It holds the cute object.
  - Qt's 'notifyObserver_helper' is written by hand: Qt's
    'PendingBindingObserverList', which Qt takes by reference and fills, is
    any iterable of QPropertyBindingPrivatePtr going in, and what Qt left
    in it comes back after the result, as a list of Python:
    'data.notifyObserver_helper(None, None, observer, [])' gives
    '(NotificationResult.Evaluated, [])' where no binding is evaluated.
  """

  #  The enums Qt writes inside QtPrivate::QPropertyBindingData, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class NotificationResult(CuteNum):
    """
    The enum 'QtPrivate::QPropertyBindingData::NotificationResult' of Qt,
    with the 2 names Qt gives in it.
    """

    Delayed = Kee[int](0)
    Evaluated = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QPropertyBindingData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QPropertyBindingData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> int:
    """
    Reads Qt's data member 'quintptr QtPrivate::QPropertyBindingData::d_ptr'.
    """
    #  reads the data member quintptr QtPrivate::QPropertyBindingData::d_ptr
    return self.uglySide.call(
        'ritual_get_9QtPrivate20QPropertyBindingData5d_ptr',
    )

  def hasBinding(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QPropertyBindingData::hasBinding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html#hasBinding
    """
    #  bool QtPrivate::QPropertyBindingData::hasBinding() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData10hasBindingEv',
    )

  def isNotificationDelayed(self) -> bool:
    """
    Calls Qt's 'bool QtPrivate::QPropertyBindingData::isNotificationDelayed()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html
    """
    #  bool QtPrivate::QPropertyBindingData::isNotificationDelayed() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData21isNotificationDelayedE'
        'v',
    )

  def binding(self) -> Optional[QPropertyBindingPrivate]:
    """
    Calls Qt's 'QPropertyBindingPrivate
    *QtPrivate::QPropertyBindingData::binding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html#binding

    Returns
    -------

    Optional[QPropertyBindingPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPropertyBindingPrivate *QtPrivate::QPropertyBindingData::binding()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData7bindingEv',
    )
    from . import QPropertyBindingPrivate
    return QPropertyBindingPrivate._cuteAt(address)

  def d(self) -> int:
    """
    Calls Qt's 'quintptr QtPrivate::QPropertyBindingData::d() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html#d
    """
    #  quintptr QtPrivate::QPropertyBindingData::d() const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData1dEv',
    )

  def proxyData(self) -> Optional[QPropertyProxyBindingData]:
    """
    Calls Qt's 'QPropertyProxyBindingData
    *QtPrivate::QPropertyBindingData::proxyData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html#proxyData

    Returns
    -------

    Optional[QPropertyProxyBindingData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPropertyProxyBindingData
    #      *QtPrivate::QPropertyBindingData::proxyData() const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData9proxyDataEv',
    )
    from . import QPropertyProxyBindingData
    return QPropertyProxyBindingData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr
    QtPrivate::QPropertyBindingData::d_ptr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('d_ptr', value, int)
    #  writes the data member quintptr QtPrivate::QPropertyBindingData::d_ptr
    self.uglySide.call(
        'ritual_set_9QtPrivate20QPropertyBindingData5d_ptr', value,
    )

  @overload(QUntypedPropertyBinding, QUntypedPropertyData)
  @overload(QUntypedPropertyBinding, NoneType)
  @overload(QUntypedPropertyBinding, QUntypedPropertyData, int)
  @overload(QUntypedPropertyBinding, QUntypedPropertyData, NoneType)
  @overload(QUntypedPropertyBinding, NoneType, int)
  @overload(QUntypedPropertyBinding, NoneType, NoneType)
  @overload(QUntypedPropertyBinding, QUntypedPropertyData, int, int)
  @overload(QUntypedPropertyBinding, QUntypedPropertyData, int, NoneType)
  @overload(QUntypedPropertyBinding, QUntypedPropertyData, NoneType, int)
  @overload(
      QUntypedPropertyBinding, QUntypedPropertyData, NoneType, NoneType,
  )
  @overload(QUntypedPropertyBinding, NoneType, int, int)
  @overload(QUntypedPropertyBinding, NoneType, int, NoneType)
  @overload(QUntypedPropertyBinding, NoneType, NoneType, int)
  @overload(QUntypedPropertyBinding, NoneType, NoneType, NoneType)
  def setBinding(
      self,
      newBinding: QUntypedPropertyBinding,
      propertyDataPtr: Optional[QUntypedPropertyData],
      staticObserverCallback: Optional[int] = None,
      bindingWrapper: Optional[int] = None,
  ) -> QUntypedPropertyBinding:
    """
    Calls Qt's 'QUntypedPropertyBinding
    QtPrivate::QPropertyBindingData::setBinding(const QUntypedPropertyBinding
    &newBinding, QUntypedPropertyData *propertyDataPtr,
    QPropertyObserverCallback staticObserverCallback, QPropertyBindingWrapper
    bindingWrapper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html#setBinding

    Parameters
    ----------

    newBinding : QUntypedPropertyBinding
      Passed on as a value: Qt reads the C++ QUntypedPropertyBinding, which
      stays Python's own.

    propertyDataPtr : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    staticObserverCallback : Optional[int]
      The address of a 'void (*)(QUntypedPropertyData *)', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address. May be left out, as in Qt: it is then None.

    bindingWrapper : Optional[int]
      The address of a 'bool (*)(QMetaType, QUntypedPropertyData *,
      QtPrivate::QPropertyBindingFunction)', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address. May be left out, as in Qt: it is then None.

    Returns
    -------

    QUntypedPropertyBinding
      A new cute QUntypedPropertyBinding around the copy Qt gave back. Python
      owns it.
    """
    #  QUntypedPropertyBinding
    #      QtPrivate::QPropertyBindingData::setBinding(const
    #      QUntypedPropertyBinding &newBinding, QUntypedPropertyData
    #      *propertyDataPtr, QPropertyObserverCallback
    #      staticObserverCallback, QPropertyBindingWrapper bindingWrapper)
    address = self.uglySide.call(
        'ritual_ZN9QtPrivate20QPropertyBindingData10setBindingERK23QUntyped'
        'PropertyBindingP20QUntypedPropertyDataPFvS5_EPFb9QMetaTypeS5_NS_24'
        'QPropertyBindingFunctionEE',
        self._valueOf(newBinding), self._addressOf(propertyDataPtr),
        staticObserverCallback, bindingWrapper,
    )
    from . import QUntypedPropertyBinding
    return QUntypedPropertyBinding._cuteOwning(address)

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
    'QtPrivate::QPropertyBindingData::QPropertyBindingData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html
    """
    #  QtPrivate::QPropertyBindingData::QPropertyBindingData()
    self._noteCreation(QPropertyBindingData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate20QPropertyBindingDataC1Ev',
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

  @overload(QUntypedPropertyData)
  @overload(NoneType)
  def evaluateIfDirty(self, a0: Optional[QUntypedPropertyData]) -> None:
    """
    Calls Qt's 'void QtPrivate::QPropertyBindingData::evaluateIfDirty(const
    QUntypedPropertyData *a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html

    Parameters
    ----------

    a0 : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtPrivate::QPropertyBindingData::evaluateIfDirty(const
    #      QUntypedPropertyData *a0) const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData15evaluateIfDirtyEPK20QU'
        'ntypedPropertyData',
        self._addressOf(a0),
    )

  def removeBinding(self) -> None:
    """
    Calls Qt's 'void QtPrivate::QPropertyBindingData::removeBinding()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html#removeBinding
    """
    #  void QtPrivate::QPropertyBindingData::removeBinding()
    self.uglySide.call(
        'ritual_ZN9QtPrivate20QPropertyBindingData13removeBindingEv',
    )

  @overload(WAIT['QtPrivate.BindingEvaluationState'])
  @overload(NoneType)
  def registerWithCurrentlyEvaluatingBinding(
      self,
      currentBinding: Optional[QtPrivate.BindingEvaluationState],
  ) -> None:
    """
    Calls Qt's 'void
    QtPrivate::QPropertyBindingData::registerWithCurrentlyEvaluatingBinding(
    QtPrivate::BindingEvaluationState *currentBinding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html

    Parameters
    ----------

    currentBinding : Optional[QtPrivate.BindingEvaluationState]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtPrivate::QPropertyBindingData::
    #      registerWithCurrentlyEvaluatingBinding(QtPrivate::
    #      BindingEvaluationState *currentBinding) const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData38registerWithCurrentlyE'
        'valuatingBindingEPNS_22BindingEvaluationStateE',
        self._addressOf(currentBinding),
    )

  @overload()
  def registerWithCurrentlyEvaluatingBinding(self) -> None:
    """
    Calls Qt's 'void
    QtPrivate::QPropertyBindingData::registerWithCurrentlyEvaluatingBinding()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html
    """
    #  void QtPrivate::QPropertyBindingData::
    #      registerWithCurrentlyEvaluatingBinding() const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData38registerWithCurrentlyE'
        'valuatingBindingEv',
    )

  @overload(QUntypedPropertyData)
  @overload(NoneType)
  def notifyObservers(
      self,
      propertyDataPtr: Optional[QUntypedPropertyData],
  ) -> None:
    """
    Calls Qt's 'void
    QtPrivate::QPropertyBindingData::notifyObservers(QUntypedPropertyData
    *propertyDataPtr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html

    Parameters
    ----------

    propertyDataPtr : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtPrivate::QPropertyBindingData::notifyObservers(
    #      QUntypedPropertyData *propertyDataPtr) const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData15notifyObserversEP20QUn'
        'typedPropertyData',
        self._addressOf(propertyDataPtr),
    )

  @overload(QUntypedPropertyData, QBindingStorage)
  @overload(QUntypedPropertyData, NoneType)
  @overload(NoneType, QBindingStorage)
  @overload(NoneType, NoneType)
  def notifyObservers(
      self,
      propertyDataPtr: Optional[QUntypedPropertyData],
      storage: Optional[QBindingStorage],
  ) -> None:
    """
    Calls Qt's 'void
    QtPrivate::QPropertyBindingData::notifyObservers(QUntypedPropertyData
    *propertyDataPtr, QBindingStorage *storage) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html

    Parameters
    ----------

    propertyDataPtr : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    storage : Optional[QBindingStorage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtPrivate::QPropertyBindingData::notifyObservers(
    #      QUntypedPropertyData *propertyDataPtr, QBindingStorage *storage)
    #      const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData15notifyObserversEP20QUn'
        'typedPropertyDataP15QBindingStorage',
        self._addressOf(propertyDataPtr), self._addressOf(storage),
    )

  @overload(WAIT['QtPrivate.BindingEvaluationState'])
  @overload(NoneType)
  def registerWithCurrentlyEvaluatingBinding_helper(
      self,
      currentBinding: Optional[QtPrivate.BindingEvaluationState],
  ) -> None:
    """
    Calls Qt's 'void QtPrivate::QPropertyBindingData::
    registerWithCurrentlyEvaluatingBinding_helper(BindingEvaluationState
    *currentBinding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html

    Parameters
    ----------

    currentBinding : Optional[QtPrivate.BindingEvaluationState]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtPrivate::QPropertyBindingData::
    #      registerWithCurrentlyEvaluatingBinding_helper(
    #      BindingEvaluationState *currentBinding) const
    self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData45registerWithCurrentlyE'
        'valuatingBinding_helperEPNS_22BindingEvaluationStateE',
        self._addressOf(currentBinding),
    )

  def removeBinding_helper(self) -> None:
    """
    Calls Qt's 'void
    QtPrivate::QPropertyBindingData::removeBinding_helper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html
    """
    #  void QtPrivate::QPropertyBindingData::removeBinding_helper()
    self.uglySide.call(
        'ritual_ZN9QtPrivate20QPropertyBindingData20removeBinding_helperEv',
    )

  def d_ref(self) -> object:
    """
    Gives Qt's number of the binding data in place, as Qt's 'quintptr
    &QtPrivate::QPropertyBindingData::d_ref() const': a 'ctypes.c_size_t'
    standing at the data member 'd_ptr' of the C++
    QtPrivate::QPropertyBindingData, or, while its notifications are
    delayed and 'd_ptr' points to a QPropertyProxyBindingData, at the
    'd_ptr' of that, as Qt's function does. Its 'value' reads and writes
    it, as C++ may through the reference ('d_ptr' is 'mutable'). Written
    by hand, on the ritual written by hand on 2026-11-25. Qt's 'quintptr'
    is the whole number without a sign that holds an address, which is
    'ctypes.c_size_t' on Linux, macOS and Windows.

    What the number means is Qt's: the address of the binding or of the
    first observer, its lowest bit saying which ('d' reads it as a copy).
    Writing it is writing Qt's inside, as in C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html#d_ref

    How long it is good
    -------------------

    The number holds this QtPrivate::QPropertyBindingData and stands for
    the 'd_ptr' itself, not a copy, as long as the C++ object lives:
    Python never removes it, whoever made it does. Where it stands in a
    QPropertyProxyBindingData, only as long as Qt keeps the notifications
    delayed, as in C++. As 'ctypes' does, 'value' cuts a whole number too
    large or below 0 without a word.

    Returns
    -------

    ctypes.c_size_t
      The 'd_ptr' in place.
    """
    import ctypes
    #  quintptr &QtPrivate::QPropertyBindingData::d_ref() const
    address = self.uglySide.call(
        'ritual_ZNK9QtPrivate20QPropertyBindingData5d_refEv')
    number = ctypes.c_size_t.from_address(address)
    number.__held_inside__ = self
    return number

  @overload(
      QUntypedPropertyData, QBindingStorage,
      WAIT['QPropertyObserverPointer'], object)
  @overload(
      QUntypedPropertyData, NoneType, WAIT['QPropertyObserverPointer'],
      object)
  @overload(
      NoneType, QBindingStorage, WAIT['QPropertyObserverPointer'], object)
  @overload(NoneType, NoneType, WAIT['QPropertyObserverPointer'], object)
  def notifyObserver_helper(
      self,
      propertyDataPtr: Optional[QUntypedPropertyData],
      storage: Optional[QBindingStorage],
      observer: QPropertyObserverPointer,
      bindingObservers: Iterable[QPropertyBindingPrivatePtr],
  ) -> Tuple[NotificationResult, List[QPropertyBindingPrivatePtr]]:
    """
    Calls Qt's 'NotificationResult
    QtPrivate::QPropertyBindingData::notifyObserver_helper(
    QUntypedPropertyData *propertyDataPtr, QBindingStorage *storage,
    QPropertyObserverPointer observer, PendingBindingObserverList
    &bindingObservers) const', the step of 'notifyObservers' that either
    puts the property off, inside a group of property updates, or has the
    bindings from 'observer' on evaluate themselves. Written by hand: Qt's
    'PendingBindingObserverList', a 'QVarLengthArray' of
    QPropertyBindingPrivatePtr that Qt takes by reference and fills, is
    made of the elements given, and what Qt left in it comes back after
    the result, on rituals written by hand in this class's ritual file.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qpropertybindingdata.html

    Parameters
    ----------

    propertyDataPtr : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    storage : Optional[QBindingStorage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    observer : QPropertyObserverPointer
      Passed on as a value: Qt reads the C++ QPropertyObserverPointer,
      which stays Python's own.

    bindingObservers : Iterable[QPropertyBindingPrivatePtr]
      What Qt's list holds before the call: any iterable of Python, a list
      or a tuple, holding QPropertyBindingPrivatePtr objects and nothing
      else; an empty one for a new list, as Qt's 'notifyObservers' hands
      over. Each is copied into Qt's list, and stays as it is.

    Returns
    -------

    Tuple[NotificationResult, List[QPropertyBindingPrivatePtr]]
      The member of 'NotificationResult' standing for the number Qt gave
      back, then a list of Python of what Qt's list held after the call:
      those given, then the bindings Qt added, each a new cute
      QPropertyBindingPrivatePtr around a copy, which Python owns.

    Raises
    ------

    TypeException
      'bindingObservers' is no iterable, or holds something that is no
      QPropertyBindingPrivatePtr. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from collections.abc import Iterable as IterableType
    from . import QPropertyBindingPrivatePtr
    try:
      given = list(bindingObservers)
    except TypeError as typeError:
      raise TypeException(
          'bindingObservers', bindingObservers, IterableType,
      ) from typeError
    for index, element in enumerate(given):
      if not isinstance(element, QPropertyBindingPrivatePtr):
        raise TypeException(
            'bindingObservers[%d]' % index, element,
            QPropertyBindingPrivatePtr)
    #  Qt's PendingBindingObserverList, made for the call, Python's to
    #  remove whatever happens.
    pending = Rituals.callFrom(
        'QtCore', 'ritual_cute_pending_binding_list_make')
    try:
      for element in given:
        Rituals.callFrom(
            'QtCore', 'ritual_cute_pending_binding_list_add',
            pending, CuteMixin._valueOf(element))
      #  NotificationResult QtPrivate::QPropertyBindingData::
      #      notifyObserver_helper(QUntypedPropertyData *propertyDataPtr,
      #      QBindingStorage *storage, QPropertyObserverPointer observer,
      #      PendingBindingObserverList &bindingObservers) const
      number = self.uglySide.call(
          'ritual_ZNK9QtPrivate20QPropertyBindingData21notifyObserver_helpe'
          'rEP20QUntypedPropertyDataP15QBindingStorage24QPropertyObserverPo'
          'interR15QVarLengthArrayI26QPropertyBindingPrivatePtrLx256EE',
          self._addressOf(propertyDataPtr), self._addressOf(storage),
          self._valueOf(observer), pending,
      )
      count = Rituals.callFrom(
          'QtCore', 'ritual_cute_pending_binding_list_size', pending)
      left = [
          QPropertyBindingPrivatePtr._cuteOwning(Rituals.callFrom(
              'QtCore', 'ritual_cute_pending_binding_list_at',
              pending, index))
          for index in range(count)
      ]
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_cute_pending_binding_list_drop', pending)
    return QPropertyBindingData.NotificationResult(number), left
