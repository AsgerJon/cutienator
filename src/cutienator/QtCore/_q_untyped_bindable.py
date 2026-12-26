"""
QUntypedBindable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost, save
#  'addNotifier', 'onValueChanged', 'subscribe', written by hand on
#  2026-12-04, and 'observe', written by hand on 2026-12-12, and
#  '_needObject', written by hand on 2026-12-24, and 'makeBinding', written
#  by hand on 2026-12-26 (the ledger's P373), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QMetaType, QPropertyBindingSourceLocation, QPropertyObserver
  from . import QMetaProperty, QObject, QUntypedPropertyBinding
  from . import QPropertyChangeHandler
else:
  QMetaProperty = WAIT['QMetaProperty']
  QObject = WAIT['QObject']
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPropertyBindingSourceLocation = WAIT['QPropertyBindingSourceLocation']
  QPropertyObserver = WAIT['QPropertyObserver']
  QUntypedPropertyBinding = WAIT['QUntypedPropertyBinding']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QUntypedBindable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUntypedBindable: a plain Python object standing in
  front of one C++ QUntypedBindable.

  C++ hands a QUntypedBindable around as a copy, so every C++
  QUntypedBindable behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUntypedBindable that has a ritual and that Python
  can call so far, 13 names in all: 'isValid', 'isBindable', 'isReadOnly',
  'makeBinding', 'takeBinding', 'observe', 'binding', 'setBinding',
  'hasBinding', 'metaType', and Qt's templates 'addNotifier',
  'onValueChanged', 'subscribe', written by hand for a function of Python;
  see 'QPropertyChangeHandler'. It can be made from Python, in 5 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUntypedBindable::~QUntypedBindable()': the destructor: Python
    removes its C++ QUntypedBindable by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 4 a template, 3 of them written by
  hand.

  What to expect
  --------------

  - The C++ QUntypedBindable is created at the first use, not by
    'QUntypedBindable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUntypedBindable back gives a copy the ritual made
    for Python, in a new cute QUntypedBindable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUntypedBindable'

  #  Qt's '~QUntypedBindable()'. Naming it makes this a value class: Python
  #  owns every C++ QUntypedBindable behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QUntypedBindableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The QObject whose property it is of, as 'QMetaProperty.bindable' was
  #  handed it, or None where none is known.
  __bound_object__ = None  # type: Any

  def _needObject(self) -> None:
    """Refuses a function that looks at the property of an object that is
    gone, where Qt read freed memory. Written by hand on 2026-12-24 (the
    ledger's P269)."""
    if self.__bound_object__ is not None:
      self.__bound_object__.uglySide.getAddress()

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QUntypedBindable::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#isValid
    """
    #  bool QUntypedBindable::isValid() const
    return self.uglySide.call('ritual_ZNK16QUntypedBindable7isValidEv')

  def isBindable(self) -> bool:
    """
    Calls Qt's 'bool QUntypedBindable::isBindable() const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#isBindable
    """
    #  bool QUntypedBindable::isBindable() const
    return self.uglySide.call('ritual_ZNK16QUntypedBindable10isBindableEv')

  def isReadOnly(self) -> bool:
    """
    Calls Qt's 'bool QUntypedBindable::isReadOnly() const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#isReadOnly
    """
    #  bool QUntypedBindable::isReadOnly() const
    return self.uglySide.call('ritual_ZNK16QUntypedBindable10isReadOnlyEv')

  @overload()
  @overload(QPropertyBindingSourceLocation)
  def makeBinding(
      self,
      location: Optional[QPropertyBindingSourceLocation] = None,
  ) -> QUntypedPropertyBinding:
    """
    Calls Qt's 'QUntypedPropertyBinding QUntypedBindable::makeBinding(const
    QPropertyBindingSourceLocation &location) const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#makeBinding

    Parameters
    ----------

    location : Optional[QPropertyBindingSourceLocation]
      May be left out, as in Qt: it is then one of nowhere.
      Passed on as a value: Qt reads the C++ QPropertyBindingSourceLocation,
      which stays Python's own.

    Returns
    -------

    QUntypedPropertyBinding
      A new cute QUntypedPropertyBinding around the copy Qt gave back. Python
      owns it.
    """
    self._needObject()
    if location is None:
      from . import QPropertyBindingSourceLocation
      location = QPropertyBindingSourceLocation()
    #  QUntypedPropertyBinding QUntypedBindable::makeBinding(const
    #      QPropertyBindingSourceLocation &location) const
    address = self.uglySide.call(
        'ritual_ZNK16QUntypedBindable11makeBindingERK30QPropertyBindingSour'
        'ceLocation',
        self._valueOf(location),
    )
    from . import QUntypedPropertyBinding
    return QUntypedPropertyBinding._cuteOwning(address)

  def binding(self) -> QUntypedPropertyBinding:
    """
    Calls Qt's 'QUntypedPropertyBinding QUntypedBindable::binding() const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#binding

    Returns
    -------

    QUntypedPropertyBinding
      A new cute QUntypedPropertyBinding around the copy Qt gave back. Python
      owns it.
    """
    self._needObject()
    #  QUntypedPropertyBinding QUntypedBindable::binding() const
    address = self.uglySide.call('ritual_ZNK16QUntypedBindable7bindingEv')
    from . import QUntypedPropertyBinding
    return QUntypedPropertyBinding._cuteOwning(address)

  def hasBinding(self) -> bool:
    """
    Calls Qt's 'bool QUntypedBindable::hasBinding() const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#hasBinding
    """
    self._needObject()
    #  bool QUntypedBindable::hasBinding() const
    return self.uglySide.call('ritual_ZNK16QUntypedBindable10hasBindingEv')

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QUntypedBindable::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QUntypedBindable::metaType() const
    address = self.uglySide.call('ritual_ZNK16QUntypedBindable8metaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUntypedPropertyBinding)
  def setBinding(self, binding: QUntypedPropertyBinding) -> bool:
    """
    Calls Qt's 'bool QUntypedBindable::setBinding(const
    QUntypedPropertyBinding &binding)'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#setBinding

    Parameters
    ----------

    binding : QUntypedPropertyBinding
      Passed on as a value: Qt reads the C++ QUntypedPropertyBinding, which
      stays Python's own.
    """
    self._needObject()
    #  bool QUntypedBindable::setBinding(const QUntypedPropertyBinding
    #      &binding)
    return self.uglySide.call(
        'ritual_ZN16QUntypedBindable10setBindingERK23QUntypedPropertyBindin'
        'g',
        self._valueOf(binding),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUntypedBindable:
    """
    Gives a new QUntypedBindable made by Qt's copy constructor: a C++
    QUntypedBindable of its own, which Python owns, holding what this one
    holds.
    """
    return QUntypedBindable(self)

  def __deepcopy__(self, memo: dict) -> QUntypedBindable:
    """As '__copy__': C++ copies a QUntypedBindable whole."""
    return QUntypedBindable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUntypedBindable::QUntypedBindable()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedbindable.html#QUntypedBindable
    """
    #  QUntypedBindable::QUntypedBindable()
    self._noteCreation(QUntypedBindable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QUntypedBindableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUntypedBindable) -> None:
    """
    Calls Qt's 'QUntypedBindable::QUntypedBindable(const QUntypedBindable
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/quntypedbindable.html#QUntypedBindable

    Parameters
    ----------

    other : QUntypedBindable
      Passed on as a value: Qt reads the C++ QUntypedBindable, which stays
      Python's own.
    """
    self.__bound_object__ = other.__bound_object__
    #  QUntypedBindable::QUntypedBindable(const QUntypedBindable &other)
    self._noteCreation(QUntypedBindable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QUntypedBindableC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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

  def takeBinding(self) -> QUntypedPropertyBinding:
    """
    Calls Qt's 'QUntypedPropertyBinding QUntypedBindable::takeBinding()'.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#takeBinding

    Returns
    -------

    QUntypedPropertyBinding
      A new cute QUntypedPropertyBinding around the copy Qt gave back. Python
      owns it.
    """
    self._needObject()
    #  QUntypedPropertyBinding QUntypedBindable::takeBinding()
    address = self.uglySide.call(
        'ritual_ZN16QUntypedBindable11takeBindingEv',
    )
    from . import QUntypedPropertyBinding
    return QUntypedPropertyBinding._cuteOwning(address)

  @overload(QPropertyObserver)
  @overload(NoneType)
  def observe(self, observer: Optional[QPropertyObserver]) -> None:
    """
    Calls Qt's 'void QUntypedBindable::observe(QPropertyObserver *observer)
    const'. Written by hand on 2026-12-12: no observer, and one made with
    no change handler, are refused before C++, as either would end the
    program.

    Qt's own words: https://doc.qt.io/qt-6/quntypedbindable.html#observe

    Parameters
    ----------

    observer : Optional[QPropertyObserver]
      Passed on as the address of its C++ object. None is refused: Qt takes
      a 'QPropertyObserver *', and calls through it.

    Raises
    ------

    ValueError
      'observer' is None, or was made with no change handler, as
      'QPropertyObserver()', 'QPropertyObserver(None)' or
      'QPropertyObserver(0)'. Qt would call through no object, or read the
      observer as one of its own bindings watching, or call the handler at
      address 0, as the property changes; nothing reaches C++.
    """
    self._needObject()
    if observer is None:
      infoSpec = """No observer was given: Qt would call through no object,
      and so end the program. Make one as
      'QPropertyObserver(changeHandler)', or use
      'QBindable.onValueChanged'."""
      raise ValueError(' '.join(infoSpec.split()))
    if not observer.__change_handler__:
      infoSpec = """The observer was made with no change handler: Qt
      would read it as one of its own bindings, or call the handler at
      address 0, as the property changes, and so end the program. Make
      it as 'QPropertyObserver(changeHandler)', or use
      'QBindable.onValueChanged'."""
      raise ValueError(' '.join(infoSpec.split()))
    #  void QUntypedBindable::observe(QPropertyObserver *observer) const
    self.uglySide.call(
        'ritual_ZNK16QUntypedBindable7observeEP17QPropertyObserver',
        self._addressOf(observer),
    )

  @overload(Callable)
  def addNotifier(self, f: Callable) -> QPropertyChangeHandler:
    """
    Calls the function with nothing each time the property changes, for
    as long as what this gives is held, as Qt's template
    'QPropertyNotifier QUntypedBindable::addNotifier(Functor f)' does;
    see 'QPropertyChangeHandler'.

    Raises
    ------

    ValueError
      This is not valid: no property is behind it.
    """
    self._needObject()
    from . import QPropertyChangeHandler
    return QPropertyChangeHandler(self, f)

  @overload(Callable)
  def onValueChanged(self, f: Callable) -> QPropertyChangeHandler:
    """
    Calls the function with nothing each time the property changes, for
    as long as what this gives is held, as Qt's template
    'QPropertyChangeHandler<Functor> QUntypedBindable::onValueChanged(
    Functor f)' does; see 'QPropertyChangeHandler'.

    Raises
    ------

    ValueError
      This is not valid: no property is behind it.
    """
    self._needObject()
    from . import QPropertyChangeHandler
    return QPropertyChangeHandler(self, f)

  @overload(Callable)
  def subscribe(self, f: Callable) -> QPropertyChangeHandler:
    """
    Calls the function with nothing at once, and each time the property
    changes, for as long as what this gives is held, as Qt's template
    'QPropertyChangeHandler<Functor> QUntypedBindable::subscribe(Functor
    f)' does; see 'QPropertyChangeHandler'.

    Raises
    ------

    ValueError
      This is not valid: no property is behind it.
    """
    self._needObject()
    handler = self.onValueChanged(f)
    f()
    return handler
