"""
QtPrivate::QPropertyBindingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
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
  from typing import Never, Optional

  from . import QBindingStorage, QPropertyBindingPrivate
  from . import QPropertyProxyBindingData, QUntypedPropertyBinding
  from . import QUntypedPropertyData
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
  and that Python can call so far, 12 names in all: 'hasBinding',
  'isNotificationDelayed', 'setBinding', 'binding', 'evaluateIfDirty',
  'removeBinding', 'registerWithCurrentlyEvaluatingBinding',
  'notifyObservers', 'd', 'proxyData',
  'registerWithCurrentlyEvaluatingBinding_helper', 'removeBinding_helper'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QtPrivate::QPropertyBindingData that Python can read are attributes, 1 in
  all: 'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QPropertyBindingData::QPropertyBindingData(
    QPropertyBindingData &&other)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QtPrivate::QPropertyBindingData::~QPropertyBindingData()': the
    destructor: Python never removes a C++ QtPrivate::QPropertyBindingData.
  - Qt's 'NotificationResult
    QtPrivate::QPropertyBindingData::notifyObserver_helper(
    QUntypedPropertyData *propertyDataPtr, QBindingStorage *storage,
    QPropertyObserverPointer observer, PendingBindingObserverList
    &bindingObservers) const': names 'PendingBindingObserverList', which has
    no cute class yet.

  What has no ritual
  ------------------

  4 of the 22 functions Qt declares: 3 forbidden; 1 takes or gives a type
  that cannot be passed yet.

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
  - Each name of Qt's QtPrivate::QPropertyBindingData that has no cute
    function yet, 'd_ref', 'notifyObserver_helper', holds a function that
    raises 'NotImplementedError', and its docstring says why.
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

  @staticmethod
  def d_ref(*__, **_) -> Never:
    """
    Qt's 'quintptr &QtPrivate::QPropertyBindingData::d_ref() const': takes or
    gives a type that cannot be passed yet: quintptr &.
    """
    raise NotImplementedError(
        "'QtPrivate.QPropertyBindingData.d_ref' has no cute function yet. "
        "Qt's 'quintptr &QtPrivate::QPropertyBindingData::d_ref() const': "
        "takes or gives a type that cannot be passed yet: quintptr &.")

  @staticmethod
  def notifyObserver_helper(*__, **_) -> Never:
    """
    Qt's 'NotificationResult
    QtPrivate::QPropertyBindingData::notifyObserver_helper(
    QUntypedPropertyData *propertyDataPtr, QBindingStorage *storage,
    QPropertyObserverPointer observer, PendingBindingObserverList
    &bindingObservers) const': names 'PendingBindingObserverList', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QtPrivate.QPropertyBindingData.notifyObserver_helper' has no cute "
        "function yet. Qt's 'NotificationResult "
        "QtPrivate::QPropertyBindingData::notifyObserver_helper(QUntypedProp"
        "ertyData *propertyDataPtr, QBindingStorage *storage, "
        "QPropertyObserverPointer observer, PendingBindingObserverList "
        "&bindingObservers) const': names 'PendingBindingObserverList', "
        "which has no cute class yet.")
