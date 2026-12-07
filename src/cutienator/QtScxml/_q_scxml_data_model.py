"""
QScxmlDataModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmldatamodel.h, Qt 6.12.0. Changes made here are lost, save
#  'bindableStateMachine', written by hand on 2026-12-04 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QBindable, QMetaObject, QVariant
  from . import QScxmlDataModelPrivate, QScxmlEvent, QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlDataModelPrivate = WAIT['QScxmlDataModelPrivate']
  QScxmlEvent = WAIT['QScxmlEvent']
  QScxmlStateMachine = WAIT['QScxmlStateMachine']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlDataModel(QObject):
  """
  The cute side of Qt's QScxmlDataModel: a plain Python object standing in
  front of one C++ QScxmlDataModel.

  It is built on the cute 'QObject', as Qt's QScxmlDataModel is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlDataModel that has a ritual and that Python
  can call so far, 20 names in all: 'metaObject', 'tr', 'd_func',
  'createScxmlDataModel', 'setStateMachine', 'stateMachine', 'setup',
  'evaluateToString', 'evaluateToBool', 'evaluateToVariant',
  'evaluateToVoid', 'evaluateAssignment', 'evaluateInitialization',
  'evaluateForeach', 'setScxmlEvent', 'scxmlProperty', 'hasScxmlProperty',
  'setScxmlProperty', 'stateMachineChanged', 'bindableStateMachine'. None
  can be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScxmlDataModel::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QScxmlDataModel::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QScxmlDataModelPrivate *QScxmlDataModel::d_func() const':
    takes in Python what 'QScxmlDataModelPrivate *QScxmlDataModel::d_func()'
    takes.

  What has no ritual
  ------------------

  4 of the 27 functions Qt declares: 2 not a gap; 2 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QScxmlDataModel is created at the first use, not by
    'QScxmlDataModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlDataModel.
  - Qt tells when it has removed the C++ QScxmlDataModel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QScxmlDataModel that has no cute function yet,
    '__init__', 'bindableStateMachine', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QScxmlDataModel, each a class in here as in
  #  C++.

  class ForeachLoopBody(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlDataModel::ForeachLoopBody: a plain Python
    object standing in front of one C++ QScxmlDataModel::ForeachLoopBody.

    What exists
    -----------

    Every function of Qt's QScxmlDataModel::ForeachLoopBody that has a ritual
    and that Python can call so far, 1 name in all: 'run'. It can be made
    from Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScxmlDataModel::ForeachLoopBody::~ForeachLoopBody()': the
      destructor: Python never removes a C++
      QScxmlDataModel::ForeachLoopBody.

    What has no ritual
    ------------------

    2 of the 5 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QScxmlDataModel::ForeachLoopBody is created at the first use,
      not by 'QScxmlDataModel::ForeachLoopBody(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QScxmlDataModel::ForeachLoopBody.
    - A class of a program built on QScxmlDataModel::ForeachLoopBody writes a
      function of '__virtual_functions__' in the shape of the cute function
      of its name. Where Qt hands text as C has it, it is handed a 'str';
      where Qt hands memory, an address as a whole number, bytes as 'bytes',
      or memory to fill as a memoryview for the call alone; a number Qt takes
      back through its address it gives back after its result. See
      'CuteMixin._turnHanded'.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlDataModel::ForeachLoopBody'

    #  The functions Qt calls itself that QScxmlDataModel::ForeachLoopBody is
    #  the first to declare and that cannot be handed to Python yet, each as
    #  Qt declares it. A class of a program that writes one of them anew is
    #  refused, since Qt would never call what it wrote; see
    #  'CuteMixin._refuseLeftOut'.
    __virtual_left_out__ = {
        'run': (
            'void QScxmlDataModel::ForeachLoopBody::run(bool *)',
        ),
    }

    #  A C++ QScxmlDataModel::ForeachLoopBody Python makes is of a Cute++
    #  class, in which Python can take functions over. This ritual hands one
    #  over; see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QScxmlDataModel_ForeachLoopBody'

    #  The functions Qt calls itself that QScxmlDataModel::ForeachLoopBody is
    #  the first to declare. A class of a program built on it can write one
    #  anew, and Qt then calls that. For each name: the key C++ knows the
    #  function by, what it gives, and what it takes.
    __virtual_functions__ = {
        'run': (
            ('_ZN15QScxmlDataModel15ForeachLoopBody3runEPb',
             ('nothing', 'nothing', ''),
             (
                 ('address', 'number given back', 'bool'),
             )),
        ),
    }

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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlDataModel::ForeachLoopBody::ForeachLoopBody()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmldatamodel-foreachloopbody.html
      """
      #  QScxmlDataModel::ForeachLoopBody::ForeachLoopBody()
      self._noteCreation(
          QScxmlDataModel.ForeachLoopBody, lambda: Rituals.callFrom(
              'QtScxml', 'ritual_ZN15QScxmlDataModel15ForeachLoopBodyC1Ev',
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

    @abstract
    def run(self) -> bool:
      """
      Qt's 'void QScxmlDataModel::ForeachLoopBody::run(bool *ok)', an
      abstract method: a class built on QScxmlDataModel.ForeachLoopBody
      writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
      object of a class that leaves it unwritten.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmldatamodel-foreachloopbody.html#run

      Returns
      -------

      bool
        The number Qt takes back for 'ok', written nowhere where Qt hands no
        place for it.
      """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QScxmlDataModel::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlDataModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtScxml', 'ritual_ZN15QScxmlDataModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(str)
  def createScxmlDataModel(pluginKey: str) -> Optional[QScxmlDataModel]:
    """
    Calls Qt's 'QScxmlDataModel *QScxmlDataModel::createScxmlDataModel(const
    QString &pluginKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#createScxmlDataModel

    Parameters
    ----------

    pluginKey : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QScxmlDataModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlDataModel *QScxmlDataModel::createScxmlDataModel(const QString
    #      &pluginKey)
    address = Rituals.callFrom(
        'QtScxml',
        'ritual_ZN15QScxmlDataModel20createScxmlDataModelERK7QString',
        pluginKey,
    )
    return QScxmlDataModel._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlDataModel'
  #  The signals Qt declares in QScxmlDataModel, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('stateMachineChanged',)

  #  A C++ QScxmlDataModel Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlDataModel'

  #  The functions Qt calls itself that QScxmlDataModel is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'evaluateToString': (
          'QString '
          'QScxmlDataModel::evaluateToString(QScxmlExecutableContent::Evalu'
          'atorId, bool *)',
      ),
      'evaluateToBool': (
          'bool '
          'QScxmlDataModel::evaluateToBool(QScxmlExecutableContent::Evaluat'
          'orId, bool *)',
      ),
      'evaluateToVariant': (
          'QVariant '
          'QScxmlDataModel::evaluateToVariant(QScxmlExecutableContent::Eval'
          'uatorId, bool *)',
      ),
      'evaluateToVoid': (
          'void '
          'QScxmlDataModel::evaluateToVoid(QScxmlExecutableContent::Evaluat'
          'orId, bool *)',
      ),
      'evaluateAssignment': (
          'void '
          'QScxmlDataModel::evaluateAssignment(QScxmlExecutableContent::Eva'
          'luatorId, bool *)',
      ),
      'evaluateInitialization': (
          'void '
          'QScxmlDataModel::evaluateInitialization(QScxmlExecutableContent:'
          ':EvaluatorId, bool *)',
      ),
      'evaluateForeach': (
          'void '
          'QScxmlDataModel::evaluateForeach(QScxmlExecutableContent::Evalua'
          'torId, bool *, ForeachLoopBody *)',
      ),
  }

  #  The functions Qt calls itself that QScxmlDataModel is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setup': (
          ('_ZN15QScxmlDataModel5setupERK4QMapI7QString8QVariantE',
           ('bool', 'number', ''),
           (
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'evaluateToString': (
          ('_ZN15QScxmlDataModel16evaluateToStringEiPb',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'evaluateToBool': (
          ('_ZN15QScxmlDataModel14evaluateToBoolEiPb',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'evaluateToVariant': (
          ('_ZN15QScxmlDataModel17evaluateToVariantEiPb',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'evaluateToVoid': (
          ('_ZN15QScxmlDataModel14evaluateToVoidEiPb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'evaluateAssignment': (
          ('_ZN15QScxmlDataModel18evaluateAssignmentEiPb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'evaluateInitialization': (
          ('_ZN15QScxmlDataModel22evaluateInitializationEiPb',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
           )),
      ),
      'evaluateForeach': (
          ('_ZN15QScxmlDataModel15evaluateForeachEiPbPNS_15ForeachLoopBodyE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'number given back', 'bool'),
               ('address', 'address',
                'QtScxml:QScxmlDataModel.ForeachLoopBody'),
           )),
      ),
      'setScxmlEvent': (
          ('_ZN15QScxmlDataModel13setScxmlEventERK11QScxmlEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtScxml:QScxmlEvent'),
           )),
      ),
      'scxmlProperty': (
          ('_ZNK15QScxmlDataModel13scxmlPropertyERK7QString',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'text', ''),
           )),
      ),
      'hasScxmlProperty': (
          ('_ZNK15QScxmlDataModel16hasScxmlPropertyERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setScxmlProperty': (
          ('_ZN15QScxmlDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QScxmlDataModel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScxmlDataModel::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QScxmlDataModel10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def stateMachine(self) -> Optional[QScxmlStateMachine]:
    """
    Calls Qt's 'QScxmlStateMachine *QScxmlDataModel::stateMachine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#stateMachine

    Returns
    -------

    Optional[QScxmlStateMachine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStateMachine *QScxmlDataModel::stateMachine() const
    address = self.uglySide.call(
        'ritual_ZNK15QScxmlDataModel12stateMachineEv',
    )
    from . import QScxmlStateMachine
    return QScxmlStateMachine._cuteAt(address)

  @overload(str)
  @abstract
  def scxmlProperty(self, name: str) -> QVariant:
    """
    Qt's 'QVariant QScxmlDataModel::scxmlProperty(const QString &name)
    const', an abstract method: a class built on QScxmlDataModel writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#scxmlProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """

  @overload(str)
  @abstract
  def hasScxmlProperty(self, name: str) -> bool:
    """
    Qt's 'bool QScxmlDataModel::hasScxmlProperty(const QString &name) const',
    an abstract method: a class built on QScxmlDataModel writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#hasScxmlProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QScxmlStateMachine)
  @overload(NoneType)
  def setStateMachine(
      self,
      stateMachine: Optional[QScxmlStateMachine],
  ) -> None:
    """
    Calls Qt's 'void QScxmlDataModel::setStateMachine(QScxmlStateMachine
    *stateMachine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#setStateMachine

    Parameters
    ----------

    stateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlDataModel::setStateMachine(QScxmlStateMachine
    #      *stateMachine)
    self.uglySide.call(
        'ritual_ZN15QScxmlDataModel15setStateMachineEP18QScxmlStateMachine',
        self._addressOf(stateMachine),
    )

  @overload(QScxmlEvent)
  @abstract
  def setScxmlEvent(self, event: QScxmlEvent) -> None:
    """
    Qt's 'void QScxmlDataModel::setScxmlEvent(const QScxmlEvent &event)', an
    abstract method: a class built on QScxmlDataModel writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#setScxmlEvent

    Parameters
    ----------

    event : QScxmlEvent
      Passed on as a value: Qt reads the C++ QScxmlEvent, which stays
      Python's own.
    """

  @overload(str, QVariant, str)
  @abstract
  def setScxmlProperty(
      self,
      name: str,
      value: QVariant,
      context: str,
  ) -> bool:
    """
    Qt's 'bool QScxmlDataModel::setScxmlProperty(const QString &name, const
    QVariant &value, const QString &context)', an abstract method: a class
    built on QScxmlDataModel writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#setScxmlProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    context : str
      Passed on as it is: a QString is made of it for the call.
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QScxmlDataModel::QScxmlDataModel(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#QScxmlDataModel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QScxmlDataModel::QScxmlDataModel(QObject *parent)
    self._noteCreation(QScxmlDataModel, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN15QScxmlDataModelC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QScxmlDataModelPrivate)
  @overload(QScxmlDataModelPrivate, QObject)
  @overload(QScxmlDataModelPrivate, NoneType)
  def __init__(
      self,
      dd: QScxmlDataModelPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlDataModel::QScxmlDataModel(QScxmlDataModelPrivate &dd, QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#QScxmlDataModel

    Parameters
    ----------

    dd : QScxmlDataModelPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QScxmlDataModel::QScxmlDataModel(QScxmlDataModelPrivate &dd, QObject
    #      *parent)
    self._noteCreation(QScxmlDataModel, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN15QScxmlDataModelC1ER22QScxmlDataModelPrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QScxmlDataModelPrivate]:
    """
    Calls Qt's 'QScxmlDataModelPrivate *QScxmlDataModel::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#d_func

    Returns
    -------

    Optional[QScxmlDataModelPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlDataModelPrivate *QScxmlDataModel::d_func()
    address = self.uglySide.call('ritual_ZN15QScxmlDataModel6d_funcEv')
    from . import QScxmlDataModelPrivate
    return QScxmlDataModelPrivate._cuteAt(address)

  @overload(QMap[str, QVariant])
  @abstract
  def setup(self, initialDataValues: QMap[str, QVariant]) -> bool:
    """
    Qt's 'bool QScxmlDataModel::setup(const QVariantMap &initialDataValues)',
    an abstract method: a class built on QScxmlDataModel writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#setup

    Parameters
    ----------

    initialDataValues : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """

  @overload(int)
  @abstract
  def evaluateToString(self, id: int) -> Tuple[str, bool]:
    """
    Qt's 'QString
    QScxmlDataModel::evaluateToString(QScxmlExecutableContent::EvaluatorId
    id, bool *ok)', an abstract method: a class built on QScxmlDataModel
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateToString

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Tuple[str, bool]
      The result Qt takes, then the number Qt takes back for 'ok', written
      nowhere where Qt hands no place for it.
    """

  @overload(int)
  @abstract
  def evaluateToBool(self, id: int) -> Tuple[bool, bool]:
    """
    Qt's 'bool
    QScxmlDataModel::evaluateToBool(QScxmlExecutableContent::EvaluatorId id,
    bool *ok)', an abstract method: a class built on QScxmlDataModel writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateToBool

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, bool]
      The result Qt takes, then the number Qt takes back for 'ok', written
      nowhere where Qt hands no place for it.
    """

  @overload(int)
  @abstract
  def evaluateToVariant(self, id: int) -> Tuple[QVariant, bool]:
    """
    Qt's 'QVariant
    QScxmlDataModel::evaluateToVariant(QScxmlExecutableContent::EvaluatorId
    id, bool *ok)', an abstract method: a class built on QScxmlDataModel
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateToVariant

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Tuple[QVariant, bool]
      The result Qt takes, then the number Qt takes back for 'ok', written
      nowhere where Qt hands no place for it.
    """

  @overload(int)
  @abstract
  def evaluateToVoid(self, id: int) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateToVoid(QScxmlExecutableContent::EvaluatorId id,
    bool *ok)', an abstract method: a class built on QScxmlDataModel writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateToVoid

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    bool
      The number Qt takes back for 'ok', written nowhere where Qt hands no
      place for it.
    """

  @overload(int)
  @abstract
  def evaluateAssignment(self, id: int) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateAssignment(QScxmlExecutableContent::EvaluatorId
    id, bool *ok)', an abstract method: a class built on QScxmlDataModel
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateAssignment

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    bool
      The number Qt takes back for 'ok', written nowhere where Qt hands no
      place for it.
    """

  @overload(int)
  @abstract
  def evaluateInitialization(self, id: int) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateInitialization(QScxmlExecutableContent::
    EvaluatorId id, bool *ok)', an abstract method: a class built on
    QScxmlDataModel writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateInitialization

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    bool
      The number Qt takes back for 'ok', written nowhere where Qt hands no
      place for it.
    """

  @overload(int, ForeachLoopBody)
  @overload(int, NoneType)
  @abstract
  def evaluateForeach(
      self,
      id: int,
      body: Optional[ForeachLoopBody],
  ) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateForeach(QScxmlExecutableContent::EvaluatorId id,
    bool *ok, ForeachLoopBody *body)', an abstract method: a class built on
    QScxmlDataModel writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateForeach

    Parameters
    ----------

    id : int
      Passed on as it is.

    body : Optional[ForeachLoopBody]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    bool
      The number Qt takes back for 'ok', written nowhere where Qt hands no
      place for it.
    """

  @overload(QScxmlStateMachine)
  @overload(NoneType)
  def stateMachineChanged(
      self,
      stateMachine: Optional[QScxmlStateMachine],
  ) -> None:
    """
    Calls Qt's 'void QScxmlDataModel::stateMachineChanged(QScxmlStateMachine
    *stateMachine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#stateMachineChanged

    Parameters
    ----------

    stateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlDataModel::stateMachineChanged(QScxmlStateMachine
    #      *stateMachine)
    self.uglySide.call(
        'ritual_ZN15QScxmlDataModel19stateMachineChangedEP18QScxmlStateMach'
        'ine',
        self._addressOf(stateMachine),
    )

  def bindableStateMachine(self) -> QBindable:
    """
    Gives the binding of the property 'stateMachine', as Qt's
    'QBindable<QScxmlStateMachine *> QScxmlDataModel::bindableStateMachine()'
    does; see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'stateMachine')
