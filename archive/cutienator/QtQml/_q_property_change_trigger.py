"""
QPropertyChangeTrigger binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPropertyChangeTrigger to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QPropertyObserver

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaProperty, QUntypedPropertyData
  from . import QQmlJavaScriptExpression
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJavaScriptExpression = WAIT['QQmlJavaScriptExpression']
  QUntypedPropertyData = WAIT['QUntypedPropertyData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPropertyChangeTrigger(QPropertyObserver):
  """
  The cute side of Qt's QPropertyChangeTrigger: a plain Python object
  standing in front of one C++ QPropertyChangeTrigger.

  It is built on the cute 'QPropertyObserver', as Qt's QPropertyChangeTrigger
  is built on Qt's QPropertyObserver, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPropertyChangeTrigger that has a ritual and that
  Python can call so far, 2 names in all: 'trigger', 'property'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QPropertyChangeTrigger that Python can read are attributes, 3 in all:
  'target', 'm_expression', 'propertyIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QObject>
    QPropertyChangeTrigger::target': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QPropertyChangeTrigger is created at the first use, not by
    'QPropertyChangeTrigger(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPropertyChangeTrigger.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPropertyObserver, QUntypedPropertyData)
  @overload(QPropertyObserver, NoneType)
  @overload(NoneType, QUntypedPropertyData)
  @overload(NoneType, NoneType)
  def trigger(
      observer: Optional[QPropertyObserver],
      a1: Optional[QUntypedPropertyData],
  ) -> None:
    """
    Calls Qt's 'void QPropertyChangeTrigger::trigger(QPropertyObserver *a0,
    QUntypedPropertyData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertychangetrigger.html#trigger

    Parameters
    ----------

    observer : Optional[QPropertyObserver]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QUntypedPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPropertyChangeTrigger::trigger(QPropertyObserver *a0,
    #      QUntypedPropertyData *a1)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN22QPropertyChangeTrigger7triggerEP17QPropertyObserverP20Q'
        'UntypedPropertyData',
        CuteMixin._addressOf(observer), CuteMixin._addressOf(a1),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyChangeTrigger'

  #  What C++ makes a QPropertyChangeTrigger of, unasked, where a
  #  QPropertyChangeTrigger is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QPropertyChangeTrigger is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlJavaScriptExpression',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyChangeTrigger, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  target = Field()
  m_expression = Field()
  propertyIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QPropertyChangeTrigger::target'.
    """
    #  reads the data member QPointer<QObject> QPropertyChangeTrigger::target
    address = self.uglySide.call(
        'ritual_get_22QPropertyChangeTrigger6target',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_expression.GET
  def _getM_expression(self) -> Optional[QQmlJavaScriptExpression]:
    """
    Reads Qt's data member 'QQmlJavaScriptExpression *
    QPropertyChangeTrigger::m_expression'.
    """
    #  reads the data member QQmlJavaScriptExpression *
    #      QPropertyChangeTrigger::m_expression
    address = self.uglySide.call(
        'ritual_get_22QPropertyChangeTrigger12m_expression',
    )
    from . import QQmlJavaScriptExpression
    return QQmlJavaScriptExpression._cuteAt(address)

  @propertyIndex.GET
  def _getPropertyIndex(self) -> int:
    """
    Reads Qt's data member 'int QPropertyChangeTrigger::propertyIndex'.
    """
    #  reads the data member int QPropertyChangeTrigger::propertyIndex
    return self.uglySide.call(
        'ritual_get_22QPropertyChangeTrigger13propertyIndex',
    )

  def property(self) -> QMetaProperty:
    """
    Calls Qt's 'QMetaProperty QPropertyChangeTrigger::property() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertychangetrigger.html#property

    Returns
    -------

    QMetaProperty
      A new cute QMetaProperty around the copy Qt gave back. Python owns it.
    """
    #  QMetaProperty QPropertyChangeTrigger::property() const
    address = self.uglySide.call(
        'ritual_ZNK22QPropertyChangeTrigger8propertyEv',
    )
    from ..QtCore import QMetaProperty
    return QMetaProperty._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_expression.SET
  def _setM_expression(self, value: QQmlJavaScriptExpression) -> None:
    """
    Writes Qt's data member 'QQmlJavaScriptExpression *
    QPropertyChangeTrigger::m_expression'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlJavaScriptExpression
    if not isinstance(value, (QQmlJavaScriptExpression, NoneType)):
      raise TypeException(
          'm_expression', value, QQmlJavaScriptExpression, NoneType)
    #  writes the data member QQmlJavaScriptExpression *
    #      QPropertyChangeTrigger::m_expression
    self.uglySide.call(
        'ritual_set_22QPropertyChangeTrigger12m_expression',
        self._addressOf(value, 'QQmlJavaScriptExpression'),
    )

  @propertyIndex.SET
  def _setPropertyIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPropertyChangeTrigger::propertyIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('propertyIndex', value, int)
    #  writes the data member int QPropertyChangeTrigger::propertyIndex
    self.uglySide.call(
        'ritual_set_22QPropertyChangeTrigger13propertyIndex', value,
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

  @overload(QQmlJavaScriptExpression)
  @overload(NoneType)
  def __init__(self, expression: Optional[QQmlJavaScriptExpression]) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyChangeTrigger::QPropertyChangeTrigger(QQmlJavaScriptExpression
    *expression)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertychangetrigger.html#QPropertyChangeTrigger

    Parameters
    ----------

    expression : Optional[QQmlJavaScriptExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPropertyChangeTrigger::QPropertyChangeTrigger(
    #      QQmlJavaScriptExpression *expression)
    self._noteCreation(QPropertyChangeTrigger, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN22QPropertyChangeTriggerC1EP24QQmlJavaScriptExpression',
        self._addressOf(expression, 'QQmlJavaScriptExpression'),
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
