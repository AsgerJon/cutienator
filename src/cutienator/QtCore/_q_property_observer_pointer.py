"""
QPropertyObserverPointer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPropertyObserverPointer to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QPropertyBindingPrivate, QUntypedPropertyData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPropertyBindingPrivate = WAIT['QPropertyBindingPrivate']
  QUntypedPropertyData = WAIT['QUntypedPropertyData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyObserverPointer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPropertyObserverPointer: a plain Python object
  standing in front of one C++ QPropertyObserverPointer.

  C++ hands a QPropertyObserverPointer around as a copy, so every C++
  QPropertyObserverPointer behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPropertyObserverPointer that has a ritual and that
  Python can call so far, 11 names in all: 'unlink', 'unlink_fast',
  'setBindingToNotify', 'setBindingToNotify_unsafe', 'setChangeHandler',
  'notify', 'noSelfDependencies', '__bool__', 'nextObserver', 'binding',
  'unlink_common'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QPropertyObserverPointer that Python can read are
  attributes, 1 in all: 'ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QPropertyObserverPointer::evaluateBindings(PendingBindingObserverList
    &bindingObservers, QBindingStatus *status)': names
    'PendingBindingObserverList', which has no cute class yet.
  - Qt's 'QPropertyObserverPointer::~QPropertyObserverPointer()': the
    destructor: Python removes its C++ QPropertyObserverPointer by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 16 functions Qt declares: 1 leans on 'QPropertyBindingDataPointer.

  What to expect
  --------------

  - The C++ QPropertyObserverPointer is created at the first use, not by
    'QPropertyObserverPointer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPropertyObserverPointer back gives a copy the ritual
    made for Python, in a new cute QPropertyObserverPointer.
  - Each name of Qt's QPropertyObserverPointer that has no cute function yet,
    'evaluateBindings', 'observeProperty', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QPropertyObserverPointer, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Notify(CuteNum, scoped=True):
    """
    The enum 'QPropertyObserverPointer::Notify' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Everything = Kee[int](0)
    OnlyChangeHandlers = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyObserverPointer'

  #  Qt's '~QPropertyObserverPointer()'. Naming it makes this a value class:
  #  Python owns every C++ QPropertyObserverPointer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QPropertyObserverPointerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyObserverPointer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.GET
  def _getPtr(self) -> Optional[QPropertyObserver]:
    """
    Reads Qt's data member 'QPropertyObserver *
    QPropertyObserverPointer::ptr'.
    """
    #  reads the data member QPropertyObserver *
    #      QPropertyObserverPointer::ptr
    address = self.uglySide.call('ritual_get_24QPropertyObserverPointer3ptr')
    from . import QPropertyObserver
    return QPropertyObserver._cuteAt(address)

  def nextObserver(self) -> QPropertyObserverPointer:
    """
    Calls Qt's 'QPropertyObserverPointer
    QPropertyObserverPointer::nextObserver() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#nextObserver

    Returns
    -------

    QPropertyObserverPointer
      A new cute QPropertyObserverPointer around the copy Qt gave back.
      Python owns it.
    """
    #  QPropertyObserverPointer QPropertyObserverPointer::nextObserver()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QPropertyObserverPointer12nextObserverEv',
    )
    return QPropertyObserverPointer._cuteOwning(address)

  def binding(self) -> Optional[QPropertyBindingPrivate]:
    """
    Calls Qt's 'QPropertyBindingPrivate *QPropertyObserverPointer::binding()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#binding

    Returns
    -------

    Optional[QPropertyBindingPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPropertyBindingPrivate *QPropertyObserverPointer::binding() const
    address = self.uglySide.call(
        'ritual_ZNK24QPropertyObserverPointer7bindingEv',
    )
    from . import QPropertyBindingPrivate
    return QPropertyBindingPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.SET
  def _setPtr(self, value: QPropertyObserver) -> None:
    """
    Writes Qt's data member 'QPropertyObserver *
    QPropertyObserverPointer::ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPropertyObserver
    if not isinstance(value, (QPropertyObserver, NoneType)):
      raise TypeException('ptr', value, QPropertyObserver, NoneType)
    #  writes the data member QPropertyObserver *
    #      QPropertyObserverPointer::ptr
    self.uglySide.call(
        'ritual_set_24QPropertyObserverPointer3ptr', self._addressOf(value),
    )

  @overload(QPropertyBindingPrivate)
  @overload(NoneType)
  def setBindingToNotify(
      self,
      binding: Optional[QPropertyBindingPrivate],
  ) -> None:
    """
    Calls Qt's 'void
    QPropertyObserverPointer::setBindingToNotify(QPropertyBindingPrivate
    *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#setBindingToNotify

    Parameters
    ----------

    binding : Optional[QPropertyBindingPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyObserverPointer::setBindingToNotify(
    #      QPropertyBindingPrivate *binding)
    self.uglySide.call(
        'ritual_ZN24QPropertyObserverPointer18setBindingToNotifyEP23QProper'
        'tyBindingPrivate',
        self._addressOf(binding),
    )

  @overload(QPropertyBindingPrivate)
  @overload(NoneType)
  def setBindingToNotify_unsafe(
      self,
      binding: Optional[QPropertyBindingPrivate],
  ) -> None:
    """
    Calls Qt's 'void QPropertyObserverPointer::setBindingToNotify_unsafe(
    QPropertyBindingPrivate *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html

    Parameters
    ----------

    binding : Optional[QPropertyBindingPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyObserverPointer::setBindingToNotify_unsafe(
    #      QPropertyBindingPrivate *binding)
    self.uglySide.call(
        'ritual_ZN24QPropertyObserverPointer25setBindingToNotify_unsafeEP23'
        'QPropertyBindingPrivate',
        self._addressOf(binding),
    )

  @overload(int)
  @overload(NoneType)
  def setChangeHandler(self, changeHandler: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QPropertyObserverPointer::setChangeHandler(QPropertyObserver::
    ChangeHandler changeHandler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#setChangeHandler

    Parameters
    ----------

    changeHandler : Optional[int]
      The address of a 'void (*)(QPropertyObserver *, QUntypedPropertyData
      *)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.
    """
    #  void QPropertyObserverPointer::setChangeHandler(QPropertyObserver::
    #      ChangeHandler changeHandler)
    self.uglySide.call(
        'ritual_ZN24QPropertyObserverPointer16setChangeHandlerEPFvP17QPrope'
        'rtyObserverP20QUntypedPropertyDataE',
        changeHandler,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPropertyObserverPointer:
    """
    Gives a new QPropertyObserverPointer made by Qt's copy constructor: a C++
    QPropertyObserverPointer of its own, which Python owns, holding what this
    one holds.
    """
    return QPropertyObserverPointer(self)

  def __deepcopy__(self, memo: dict) -> QPropertyObserverPointer:
    """As '__copy__': C++ copies a QPropertyObserverPointer whole."""
    return QPropertyObserverPointer(self)

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QPropertyObserverPointer::operator bool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#operator bool
    """
    #  bool QPropertyObserverPointer::operator bool() const
    return self.uglySide.call('ritual_ZNK24QPropertyObserverPointercvbEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyObserverPointer::QPropertyObserverPointer()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html
    """
    #  QPropertyObserverPointer::QPropertyObserverPointer()
    self._noteCreation(QPropertyObserverPointer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QPropertyObserverPointerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPropertyObserverPointer) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyObserverPointer::QPropertyObserverPointer(const
    QPropertyObserverPointer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html

    Parameters
    ----------

    other : QPropertyObserverPointer
      Passed on as a value: Qt reads the C++ QPropertyObserverPointer, which
      stays Python's own.
    """
    #  QPropertyObserverPointer::QPropertyObserverPointer(const
    #      QPropertyObserverPointer &other)
    self._noteCreation(QPropertyObserverPointer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QPropertyObserverPointerC1ERKS_',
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

  def unlink(self) -> None:
    """
    Calls Qt's 'void QPropertyObserverPointer::unlink()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#unlink
    """
    #  void QPropertyObserverPointer::unlink()
    self.uglySide.call('ritual_ZN24QPropertyObserverPointer6unlinkEv')

  def unlink_fast(self) -> None:
    """
    Calls Qt's 'void QPropertyObserverPointer::unlink_fast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#unlink_fast
    """
    #  void QPropertyObserverPointer::unlink_fast()
    self.uglySide.call('ritual_ZN24QPropertyObserverPointer11unlink_fastEv')

  @overload(QUntypedPropertyData)
  @overload(NoneType)
  def notify(self, propertyDataPtr: Optional[QUntypedPropertyData]) -> None:
    """
    Calls Qt's 'void QPropertyObserverPointer::notify(QUntypedPropertyData
    *propertyDataPtr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#notify

    Parameters
    ----------

    propertyDataPtr : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyObserverPointer::notify(QUntypedPropertyData
    #      *propertyDataPtr)
    self.uglySide.call(
        'ritual_ZN24QPropertyObserverPointer6notifyEP20QUntypedPropertyData',
        self._addressOf(propertyDataPtr),
    )

  @overload(QPropertyBindingPrivate)
  @overload(NoneType)
  def noSelfDependencies(
      self,
      binding: Optional[QPropertyBindingPrivate],
  ) -> None:
    """
    Calls Qt's 'void
    QPropertyObserverPointer::noSelfDependencies(QPropertyBindingPrivate
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#noSelfDependencies

    Parameters
    ----------

    binding : Optional[QPropertyBindingPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyObserverPointer::noSelfDependencies(
    #      QPropertyBindingPrivate *a0)
    self.uglySide.call(
        'ritual_ZN24QPropertyObserverPointer18noSelfDependenciesEP23QProper'
        'tyBindingPrivate',
        self._addressOf(binding),
    )

  def unlink_common(self) -> None:
    """
    Calls Qt's 'void QPropertyObserverPointer::unlink_common()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserverpointer.html#unlink_common
    """
    #  void QPropertyObserverPointer::unlink_common()
    self.uglySide.call(
        'ritual_ZN24QPropertyObserverPointer13unlink_commonEv',
    )

  @staticmethod
  def evaluateBindings(*__, **_) -> Never:
    """
    Qt's 'void
    QPropertyObserverPointer::evaluateBindings(PendingBindingObserverList
    &bindingObservers, QBindingStatus *status)': names
    'PendingBindingObserverList', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QPropertyObserverPointer.evaluateBindings' has no cute function "
        "yet. Qt's 'void "
        "QPropertyObserverPointer::evaluateBindings(PendingBindingObserverLi"
        "st &bindingObservers, QBindingStatus *status)': names "
        "'PendingBindingObserverList', which has no cute class yet.")

  @staticmethod
  def observeProperty(*__, **_) -> Never:
    """
    Qt's 'void
    QPropertyObserverPointer::observeProperty(QPropertyBindingDataPointer
    property)': leans on
    'QPropertyBindingDataPointer::addObserver(QPropertyObserver*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QPropertyObserverPointer.observeProperty' has no cute function "
        "yet. Qt's 'void "
        "QPropertyObserverPointer::observeProperty(QPropertyBindingDataPoint"
        "er property)': leans on "
        "'QPropertyBindingDataPointer::addObserver(QPropertyObserver*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
