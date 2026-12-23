"""
QPropertyObserver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', '__change_handler__' and 'setSource', written by hand on
#  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from ..cute import WAIT

from ..occult import Rituals
from . import QPropertyObserverBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional
  from . import QUntypedBindable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUntypedBindable = WAIT['QUntypedBindable']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyObserver(QPropertyObserverBase):
  """
  The cute side of Qt's QPropertyObserver: a plain Python object standing in
  front of one C++ QPropertyObserver.

  It is built on the cute 'QPropertyObserverBase', as Qt's QPropertyObserver
  is built on Qt's QPropertyObserverBase, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPropertyObserver that Python can call so far, 1
  name in all: 'setSource', written by hand. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPropertyObserver::QPropertyObserver(QPropertyObserver &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QPropertyObserver &QPropertyObserver::operator=(QPropertyObserver
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QPropertyObserver::~QPropertyObserver()': the destructor: Python
    never removes a C++ QPropertyObserver.

  What has no ritual
  ------------------

  6 of the 11 functions Qt declares: 3 not a gap; 2 forbidden; 1 a template,
  'setSource', written by hand on the ritual of 'QUntypedBindable.observe'.

  What to expect
  --------------

  - The C++ QPropertyObserver is created at the first use, not by
    'QPropertyObserver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPropertyObserver.
  - Qt's template 'setSource<Property>(const Property &property)', which
    takes a property of any class of Qt's properties, is written by hand:
    Python reaches a property through the QBindable standing for it, as
    'observer.setSource(timer.bindableInterval())', on the ritual of Qt's
    public 'QUntypedBindable::observe', which runs the specialization for
    the property's own class.
  - 'setSource' refuses an observer made with no change handler, as
    'QPropertyObserver()': in C++, a change of the property it watches
    would end the program.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyObserver'

  #  The address of the change handler 'QPropertyObserver(changeHandler)'
  #  was given, None for an observer made with none; 'setSource' refuses
  #  an observer without one. Written by hand on 2026-12-12.
  __change_handler__ = None

  #  Qt's '~QPropertyObserver()'. C++ cannot copy the class, and nothing of
  #  Qt takes one over, so Python owns the C++ QPropertyObserver behind a
  #  cute one a program made, and removes it by this ritual when the cute
  #  object goes.
  __delete_ritual__ = 'ritual_ZN17QPropertyObserverD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QPropertyObserver::QPropertyObserver()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserver.html#QPropertyObserver
    """
    #  QPropertyObserver::QPropertyObserver()
    self._noteCreation(QPropertyObserver, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QPropertyObserverC1Ev',
    ))

  @overload(int)
  @overload(NoneType)
  def __init__(self, changeHandler: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyObserver::QPropertyObserver(ChangeHandler changeHandler)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserver.html#QPropertyObserver

    Parameters
    ----------

    changeHandler : Optional[int]
      The address of a 'void (*)(QPropertyObserver *, QUntypedPropertyData
      *)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.
    """
    #  QPropertyObserver::QPropertyObserver(ChangeHandler changeHandler)
    changeHandler = self._anAddress(changeHandler)
    self.__change_handler__ = changeHandler
    self._noteCreation(QPropertyObserver, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN17QPropertyObserverC1EPFvPS_P20QUntypedPropertyDataE',
        changeHandler,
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

  @overload(QUntypedBindable)
  def setSource(self, property: QUntypedBindable) -> None:
    """
    Has this observer watch a property, as Qt's template 'template
    <typename Property, QtPrivate::IsUntypedPropertyData<Property> = true>
    void QPropertyObserver::setSource(const Property &property)': Qt then
    tells the observer of each change of the property, and of nothing it
    watched before. Python reaches a property of Qt only through the
    QBindable standing for it, so the property is given as one:
    'observer.setSource(timer.bindableInterval())'. Written by hand, on
    the ritual of Qt's public 'QUntypedBindable::observe'.

    What it stands on
    -----------------

    C++'s template takes the property of any class of Qt's properties and
    calls 'setSource(property.bindingData())'. This hands the observer to
    'property.observe', Qt's public 'void
    QUntypedBindable::observe(QPropertyObserver *observer) const', and the
    QBindable's interface, which Qt wrote for the property's own class,
    runs exactly that: the specialization of the template for that class.

    As in C++, Qt keeps the observer's address with the property, and
    Python never removes a C++ QPropertyObserver, so none is gone while Qt
    holds it. To call a function of Python as the property changes, use
    'QBindable.onValueChanged' instead.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertyobserver.html#setSource

    Parameters
    ----------

    property : QUntypedBindable
      The QBindable, or QUntypedBindable, standing for the property.

    Raises
    ------

    ValueError
      The observer was made with no change handler, as
      'QPropertyObserver()', 'QPropertyObserver(None)' or
      'QPropertyObserver(0)'. Qt reads such an observer as one of its own
      bindings watching, or calls the handler at address 0, so the next
      change of the property would end the program; nothing reaches C++.
    ValueError
      The QBindable stands for no property ('isValid' is False). Qt would
      do nothing, and say so only in a build made for debugging; nothing
      reaches C++ here.
    """
    if not self.__change_handler__:
      infoSpec = """The observer was made with no change handler: Qt
      would read it as one of its own bindings, or call the handler at
      address 0, as the property changes, and so end the program. Make
      it as 'QPropertyObserver(changeHandler)', or use
      'QBindable.onValueChanged'."""
      raise ValueError(' '.join(infoSpec.split()))
    if not property.isValid():
      infoSpec = """The QBindable stands for no property, so there is
      nothing for the observer to watch."""
      raise ValueError(' '.join(infoSpec.split()))
    #  void QPropertyObserver::setSource<Property>(const Property
    #      &property), through Qt's public
    #  void QUntypedBindable::observe(QPropertyObserver *observer) const
    property.observe(self)
