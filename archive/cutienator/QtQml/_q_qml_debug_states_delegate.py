"""
QQmlDebugStatesDelegate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldebugstatesdelegate_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlDebugStatesDelegate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QVariant
  from . import QQmlContext, QQmlProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlContext = WAIT['QQmlContext']
  QQmlProperty = WAIT['QQmlProperty']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDebugStatesDelegate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDebugStatesDelegate: a plain Python object
  standing in front of one C++ QQmlDebugStatesDelegate.

  What exists
  -----------

  Every function of Qt's QQmlDebugStatesDelegate that has a ritual and that
  Python can call so far, 3 names in all: 'updateBinding',
  'setBindingForInvalidProperty', 'resetBindingForInvalidProperty'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlDebugStatesDelegate::~QQmlDebugStatesDelegate()': the
    destructor: Python never removes a C++ QQmlDebugStatesDelegate.
  - Qt's 'void QQmlDebugStatesDelegate::buildStatesList(bool cleanList, const
    QList<QPointer<QObject>> &instances)': names 'QList<QPointer<QObject>>',
    which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QQmlDebugStatesDelegate is created at the first use, not by
    'QQmlDebugStatesDelegate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlDebugStatesDelegate.
  - Each name of Qt's QQmlDebugStatesDelegate that has no cute function yet,
    'buildStatesList', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  - A class of a program built on QQmlDebugStatesDelegate writes a function
    of '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDebugStatesDelegate'

  #  A C++ QQmlDebugStatesDelegate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlDebugStatesDelegate'

  #  The functions Qt calls itself that QQmlDebugStatesDelegate is the first
  #  to declare and that cannot be handed to Python yet, each as Qt declares
  #  it. A class of a program that writes one of them anew is refused, since
  #  Qt would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'buildStatesList': (
          'void QQmlDebugStatesDelegate::buildStatesList(bool, const '
          'QList<QPointer<QObject>> &)',
      ),
  }

  #  The functions Qt calls itself that QQmlDebugStatesDelegate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateBinding': (
          ('_ZN23QQmlDebugStatesDelegate13updateBindingEP11QQmlContextRK12Q'
           'QmlPropertyRK8QVariantbRK7QStringiiPb',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlContext'),
               ('address', 'value', 'QtQml:QQmlProperty'),
               ('address', 'value', 'QtCore:QVariant'),
               ('bool', 'number', ''),
               ('address', 'text', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'setBindingForInvalidProperty': (
          ('_ZN23QQmlDebugStatesDelegate28setBindingForInvalidPropertyEP7QO'
           'bjectRK7QStringRK8QVariantb',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
               ('bool', 'number', ''),
           )),
      ),
      'resetBindingForInvalidProperty': (
          ('_ZN23QQmlDebugStatesDelegate30resetBindingForInvalidPropertyEP7'
           'QObjectRK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'text', ''),
           )),
      ),
  }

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

  @overload(QObject, str, QVariant, bool)
  @overload(NoneType, str, QVariant, bool)
  @abstract
  def setBindingForInvalidProperty(
      self,
      object: Optional[QObject],
      propertyName: str,
      expression: QVariant,
      isLiteralValue: bool,
  ) -> bool:
    """
    Qt's 'bool QQmlDebugStatesDelegate::setBindingForInvalidProperty(QObject
    *object, const QString &propertyName, const QVariant &expression, bool
    isLiteralValue)', an abstract method: a class built on
    QQmlDebugStatesDelegate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugstatesdelegate.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    expression : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    isLiteralValue : bool
      Passed on as it is.
    """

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
    'QQmlDebugStatesDelegate::QQmlDebugStatesDelegate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugstatesdelegate.html
    """
    #  QQmlDebugStatesDelegate::QQmlDebugStatesDelegate()
    self._noteCreation(QQmlDebugStatesDelegate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlDebugStatesDelegateC1Ev',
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

  @overload(object, object, object, bool, str, int, int)
  @abstract
  def updateBinding(
      self,
      context: Optional[QQmlContext],
      property: QQmlProperty,
      expression: QVariant,
      isLiteralValue: bool,
      fileName: str,
      line: int,
      column: int,
  ) -> bool:
    """
    Qt's 'void QQmlDebugStatesDelegate::updateBinding(QQmlContext *context,
    const QQmlProperty &property, const QVariant &expression, bool
    isLiteralValue, const QString &fileName, int line, int column, bool
    *inBaseState)', an abstract method: a class built on
    QQmlDebugStatesDelegate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugstatesdelegate.html#updateBinding

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.

    expression : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    isLiteralValue : bool
      Passed on as it is.

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    line : int
      Passed on as it is.

    column : int
      Passed on as it is.

    Returns
    -------

    bool
      The number Qt takes back for 'inBaseState', written nowhere where Qt
      hands no place for it.
    """

  @overload(QObject, str)
  @overload(NoneType, str)
  @abstract
  def resetBindingForInvalidProperty(
      self,
      object: Optional[QObject],
      propertyName: str,
  ) -> None:
    """
    Qt's 'void
    QQmlDebugStatesDelegate::resetBindingForInvalidProperty(QObject *object,
    const QString &propertyName)', an abstract method: a class built on
    QQmlDebugStatesDelegate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldebugstatesdelegate.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.
    """

  @staticmethod
  def buildStatesList(*__, **_) -> Never:
    """
    Qt's 'void QQmlDebugStatesDelegate::buildStatesList(bool cleanList, const
    QList<QPointer<QObject>> &instances)': names 'QList<QPointer<QObject>>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDebugStatesDelegate.buildStatesList' has no cute function "
        "yet. Qt's 'void QQmlDebugStatesDelegate::buildStatesList(bool "
        "cleanList, const QList<QPointer<QObject>> &instances)': names "
        "'QList<QPointer<QObject>>', which has no cute class yet.")
