"""
QPropertyBindingDataPointer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPropertyBindingDataPointer to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QPropertyBindingPrivate, QPropertyObserver
  from . import QPropertyObserverPointer, QPropertyProxyBindingData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPropertyObserver = WAIT['QPropertyObserver']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyBindingDataPointer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPropertyBindingDataPointer: a plain Python object
  standing in front of one C++ QPropertyBindingDataPointer.

  C++ hands a QPropertyBindingDataPointer around as a copy, so every C++
  QPropertyBindingDataPointer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QPropertyBindingDataPointer that has a ritual and
  that Python can call so far, 7 names in all: 'binding', 'setObservers',
  'fixupAfterMove', 'setFirstObserver', 'firstObserver', 'proxyData',
  'observerCount'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QPropertyBindingDataPointer that Python can read are
  attributes, 1 in all: 'ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPropertyBindingDataPointer::~QPropertyBindingDataPointer()': the
    destructor: Python removes its C++ QPropertyBindingDataPointer by it, and
    has no other use for it.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 1 a template; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QPropertyBindingDataPointer is created at the first use, not by
    'QPropertyBindingDataPointer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPropertyBindingDataPointer back gives a copy the
    ritual made for Python, in a new cute QPropertyBindingDataPointer.
  - Each name of Qt's QPropertyBindingDataPointer that has no cute function
    yet, 'addObserver', 'get', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QtPrivate.QPropertyBindingData'])
  @overload(NoneType)
  def fixupAfterMove(ptr: Optional[QtPrivate.QPropertyBindingData]) -> None:
    """
    Calls Qt's 'void QPropertyBindingDataPointer::fixupAfterMove(QtPrivate::
    QPropertyBindingData *ptr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html#fixupAfterMove

    Parameters
    ----------

    ptr : Optional[QtPrivate.QPropertyBindingData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyBindingDataPointer::fixupAfterMove(QtPrivate::
    #      QPropertyBindingData *ptr)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN27QPropertyBindingDataPointer14fixupAfterMoveEPN9QtPrivat'
        'e20QPropertyBindingDataE',
        CuteMixin._addressOf(ptr),
    )

  @staticmethod
  @overload(WAIT['QtPrivate.QPropertyBindingData'])
  @overload(NoneType)
  def proxyData(
      ptr: Optional[QtPrivate.QPropertyBindingData],
  ) -> Optional[QPropertyProxyBindingData]:
    """
    Calls Qt's 'QPropertyProxyBindingData
    *QPropertyBindingDataPointer::proxyData(QtPrivate::QPropertyBindingData
    *ptr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html#proxyData

    Parameters
    ----------

    ptr : Optional[QtPrivate.QPropertyBindingData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPropertyProxyBindingData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPropertyProxyBindingData
    #      *QPropertyBindingDataPointer::proxyData(QtPrivate::
    #      QPropertyBindingData *ptr)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN27QPropertyBindingDataPointer9proxyDataEPN9QtPrivate20QPr'
        'opertyBindingDataE',
        CuteMixin._addressOf(ptr),
    )
    from . import QPropertyProxyBindingData
    return QPropertyProxyBindingData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyBindingDataPointer'

  #  Qt's '~QPropertyBindingDataPointer()'. Naming it makes this a value
  #  class: Python owns every C++ QPropertyBindingDataPointer behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QPropertyBindingDataPointerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyBindingDataPointer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.GET
  def _getPtr(self) -> Optional[QtPrivate.QPropertyBindingData]:
    """
    Reads Qt's data member 'const QtPrivate::QPropertyBindingData *
    QPropertyBindingDataPointer::ptr'.
    """
    #  reads the data member const QtPrivate::QPropertyBindingData *
    #      QPropertyBindingDataPointer::ptr
    address = self.uglySide.call(
        'ritual_get_27QPropertyBindingDataPointer3ptr',
    )
    return QtPrivate.QPropertyBindingData._cuteAt(address)

  def binding(self) -> Optional[QPropertyBindingPrivate]:
    """
    Calls Qt's 'QPropertyBindingPrivate
    *QPropertyBindingDataPointer::binding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html#binding

    Returns
    -------

    Optional[QPropertyBindingPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPropertyBindingPrivate *QPropertyBindingDataPointer::binding() const
    address = self.uglySide.call(
        'ritual_ZNK27QPropertyBindingDataPointer7bindingEv',
    )
    from . import QPropertyBindingPrivate
    return QPropertyBindingPrivate._cuteAt(address)

  def firstObserver(self) -> QPropertyObserverPointer:
    """
    Calls Qt's 'QPropertyObserverPointer
    QPropertyBindingDataPointer::firstObserver() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html#firstObserver

    Returns
    -------

    QPropertyObserverPointer
      A new cute QPropertyObserverPointer around the copy Qt gave back.
      Python owns it.
    """
    #  QPropertyObserverPointer QPropertyBindingDataPointer::firstObserver()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK27QPropertyBindingDataPointer13firstObserverEv',
    )
    from . import QPropertyObserverPointer
    return QPropertyObserverPointer._cuteOwning(address)

  def observerCount(self) -> int:
    """
    Calls Qt's 'int QPropertyBindingDataPointer::observerCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html#observerCount
    """
    #  int QPropertyBindingDataPointer::observerCount() const
    return self.uglySide.call(
        'ritual_ZNK27QPropertyBindingDataPointer13observerCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.SET
  def _setPtr(self, value: QtPrivate.QPropertyBindingData) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QPropertyBindingData *
    QPropertyBindingDataPointer::ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QPropertyBindingData, NoneType)):
      raise TypeException(
          'ptr', value, QtPrivate.QPropertyBindingData, NoneType)
    #  writes the data member const QtPrivate::QPropertyBindingData *
    #      QPropertyBindingDataPointer::ptr
    self.uglySide.call(
        'ritual_set_27QPropertyBindingDataPointer3ptr',
        self._addressOf(value),
    )

  @overload(QPropertyObserver)
  @overload(NoneType)
  def setObservers(self, observer: Optional[QPropertyObserver]) -> None:
    """
    Calls Qt's 'void
    QPropertyBindingDataPointer::setObservers(QPropertyObserver *observer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html#setObservers

    Parameters
    ----------

    observer : Optional[QPropertyObserver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyBindingDataPointer::setObservers(QPropertyObserver
    #      *observer)
    self.uglySide.call(
        'ritual_ZN27QPropertyBindingDataPointer12setObserversEP17QPropertyO'
        'bserver',
        self._addressOf(observer),
    )

  @overload(QPropertyObserver)
  @overload(NoneType)
  def setFirstObserver(self, observer: Optional[QPropertyObserver]) -> None:
    """
    Calls Qt's 'void
    QPropertyBindingDataPointer::setFirstObserver(QPropertyObserver
    *observer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html#setFirstObserver

    Parameters
    ----------

    observer : Optional[QPropertyObserver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyBindingDataPointer::setFirstObserver(QPropertyObserver
    #      *observer)
    self.uglySide.call(
        'ritual_ZN27QPropertyBindingDataPointer16setFirstObserverEP17QPrope'
        'rtyObserver',
        self._addressOf(observer),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPropertyBindingDataPointer:
    """
    Gives a new QPropertyBindingDataPointer made by Qt's copy constructor: a
    C++ QPropertyBindingDataPointer of its own, which Python owns, holding
    what this one holds.
    """
    return QPropertyBindingDataPointer(self)

  def __deepcopy__(self, memo: dict) -> QPropertyBindingDataPointer:
    """As '__copy__': C++ copies a QPropertyBindingDataPointer whole."""
    return QPropertyBindingDataPointer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingDataPointer::QPropertyBindingDataPointer()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html
    """
    #  QPropertyBindingDataPointer::QPropertyBindingDataPointer()
    self._noteCreation(QPropertyBindingDataPointer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QPropertyBindingDataPointerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPropertyBindingDataPointer) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingDataPointer::QPropertyBindingDataPointer(const
    QPropertyBindingDataPointer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingdatapointer.html

    Parameters
    ----------

    other : QPropertyBindingDataPointer
      Passed on as a value: Qt reads the C++ QPropertyBindingDataPointer,
      which stays Python's own.
    """
    #  QPropertyBindingDataPointer::QPropertyBindingDataPointer(const
    #      QPropertyBindingDataPointer &other)
    self._noteCreation(QPropertyBindingDataPointer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QPropertyBindingDataPointerC1ERKS_',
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
  def addObserver(*__, **_) -> Never:
    """
    Qt's 'void QPropertyBindingDataPointer::addObserver(QPropertyObserver
    *observer)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'QPropertyBindingData'; did you mean 'QtPrivate::QPropertyBindingData'?.
    """
    raise NotImplementedError(
        "'QPropertyBindingDataPointer.addObserver' has no cute function "
        "yet. Qt's 'void "
        "QPropertyBindingDataPointer::addObserver(QPropertyObserver "
        "*observer)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QPropertyBindingData'; did you mean "
        "'QtPrivate::QPropertyBindingData'?.")

  @staticmethod
  def get(*__, **_) -> Never:
    """
    Qt's 'QPropertyBindingDataPointer::get': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QPropertyBindingDataPointer.get' has no cute function yet. Qt's "
        "'QPropertyBindingDataPointer::get': a template: a pattern and no "
        "single function.")
