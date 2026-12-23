"""
QScxmlDataModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmldatamodel.h, Qt 6.12.0. Changes made here are lost, save
#  'bindableStateMachine', written by hand on 2026-12-04, and '__doc__',
#  'ForeachLoopBody.__doc__', 'ForeachLoopBody.__init__',
#  'ForeachLoopBody.run', written by hand on 2026-12-12, kept by hand; see
#  bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  '__virtual_left_out__' and 'ForeachLoopBody.__virtual_left_out__', which
#  held the seven functions evaluating an id and 'run', each among the
#  virtual functions already: the 'bool *ok' Qt hands each is a number given
#  back, which 'CuteMixin' writes where Qt says. So are, for the ledger's
#  P247: '_needMachine', '_needEvaluator', 'evaluateToString',
#  'evaluateToBool', 'evaluateToVariant', 'evaluateToVoid',
#  'evaluateAssignment', 'evaluateInitialization' and 'evaluateForeach',
#  written by hand on 2026-12-23.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QBindable, QMetaObject, QVariant
  from . import QScxmlEvent, QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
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
  can call so far, 19 names in all: 'metaObject', 'tr',
  'createScxmlDataModel', 'setStateMachine', 'stateMachine', 'setup',
  'evaluateToString', 'evaluateToBool', 'evaluateToVariant',
  'evaluateToVoid', 'evaluateAssignment', 'evaluateInitialization',
  'evaluateForeach', 'setScxmlEvent', 'scxmlProperty', 'hasScxmlProperty',
  'setScxmlProperty', 'stateMachineChanged', 'bindableStateMachine'. It can
  be made from Python, in 1 way; see '__init__'. Qt's QScxmlDataModel is
  abstract: as in C++, only an object of a class of a program built on it,
  which writes every abstract method, is made.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScxmlDataModel::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QScxmlDataModel::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap. Qt's
  'QScxmlDataModel::QScxmlDataModel(QObject *parent)', with and without its
  argument, has its ritual: the Cute++ class fills in every function Qt
  leaves open.

  What to expect
  --------------

  - The C++ QScxmlDataModel is created at the first use, not by
    'QScxmlDataModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QScxmlDataModel.
  - Qt tells when it has removed the C++ QScxmlDataModel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'bindableStateMachine' is written by hand (2026-12-04): it gives the
    cute 'QBindable' of the property 'stateMachine'.
  - A class of a program built on QScxmlDataModel writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Each function evaluating an id, as 'evaluateToBool(self, id)', is
    handed the id alone: Qt's 'bool *ok' is a number it gives back after
    its result, '(result, ok)', or alone where Qt's function gives
    nothing, as 'evaluateToVoid' does. It is written where Qt handed a
    place for it, and nowhere where Qt handed none. See
    'CuteMixin._writeReferences'. (By hand, 2026-12-12: these were left
    out before, though the Cute++ class hands Qt's 'bool *ok' over.)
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
    - 'run' runs the body Qt hands a data model's 'evaluateForeach' once,
      and gives back 'ok' (by hand, 2026-12-12), so a data model of Python
      runs Qt's loop body for each item, as one of C++ does.
    - Qt's QScxmlDataModel::ForeachLoopBody is abstract, and so is this
      class: '__init__' makes no object of a class that leaves 'run'
      unwritten, this one included, with 'MissingImplementation' (by hand,
      2026-12-12), as C++ makes none.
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

      The class is abstract: only a class of a program built on it, which
      writes 'run', is made. 'run' is no worktoy '@abstract' (see its
      docstring), so a class leaving it unwritten, this one included, is
      refused here, as worktoy refuses one leaving an abstract method
      unwritten. Written by hand on 2026-12-12.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmldatamodel-foreachloopbody.html

      Raises
      ------

      MissingImplementation
        The class leaves 'run' unwritten. C++ makes no object of an
        abstract class, and Qt would run nothing for the body.
      """
      from worktoy.waitaminute.meta import MissingImplementation
      written, _ = self._findWritten()
      if not any(self._wroteItself(one, 'run') for one in written):
        raise MissingImplementation(type(self), 'run')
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

    def run(self) -> bool:
      """
      Calls Qt's 'void QScxmlDataModel::ForeachLoopBody::run(bool *ok)': runs
      the body of the loop once, for the item the data model set, and gives
      back 'ok', which the body writes, as Qt's own does: whether every
      instruction of it ran. Written by hand on 2026-12-12, on the ritual
      RitualGenerator writes: a data model of Python calls it from its
      'evaluateForeach', once for each item, as one of C++ does.

      In Qt it is an abstract method: a class of a program built on
      QScxmlDataModel.ForeachLoopBody writes it, and Qt calls what it
      wrote, in this shape, 'run(self)' giving back 'ok'. It is no worktoy
      '@abstract', which would run nothing for the body Qt hands a data
      model; '__init__' refuses a class that leaves it unwritten all the
      same, with 'MissingImplementation'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmldatamodel-foreachloopbody.html#run

      Returns
      -------

      bool
        What the body wrote into 'ok'; True where it wrote nothing, as Qt's
        own body starts from True.

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QScxmlDataModel.ForeachLoopBody, as 'super().run()': Qt has no 'run'
        of its own to run.
      """
      #  void QScxmlDataModel::ForeachLoopBody::run(bool *ok)
      if self.uglySide.isOurs():
        infoSpec = """Qt's QScxmlDataModel::ForeachLoopBody has no 'run' of
        its own: it is an abstract method, which '%s' writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      #  The body writes 'ok' here, while 'ok' is here.
      ok = ctypes.c_bool(True)
      self.uglySide.call(
          'ritual_ZN15QScxmlDataModel15ForeachLoopBody3runEPb',
          ctypes.addressof(ok),
      )
      return ok.value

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

  def _needMachine(self) -> QScxmlStateMachine:
    """
    Gives the state machine of the model, which Qt reads without a look.
    Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    RuntimeError
      It has none: 'setStateMachine', or 'setDataModel' of the machine, gives
      it one.
    """
    machine = QScxmlDataModel.stateMachine(self)
    if machine is None:
      infoSpec = """%r is the model of no QScxmlStateMachine: its
      'setDataModel' takes this one."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))
    return machine

  def _needEvaluator(self, id: int, what: str = 'evaluator') -> None:
    """
    Refuses the number of an evaluator Qt cannot be asked for, or of an
    'assignment' or a 'foreach': it reads its table there without a look.
    Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    RuntimeError
      The model has no machine, or that no table.
    ValueError
      The table has none of that number.
    """
    table = self._needMachine().tableData()
    if table is None:
      infoSpec = """The state machine of %r has no table to evaluate from:
      'setTableData' gives it one."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))
    if table.uglySide.isOurs():
      if id < 0:
        raise ValueError('There is no %s %d.' % (what, id))
    else:
      table._needKnown(what, id)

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
  @AbstractCute
  def scxmlProperty(self, name: str) -> QVariant:
    """
    Qt's 'QVariant QScxmlDataModel::scxmlProperty(const QString &name)
    const', an abstract method: a class built on QScxmlDataModel writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#scxmlProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().scxmlProperty(name)': Qt has no 'scxmlProperty' of its own
      to run.
    """
    #  QVariant QScxmlDataModel::scxmlProperty(const QString &name) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'scxmlProperty' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK15QScxmlDataModel13scxmlPropertyERK7QString', name,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(str)
  @AbstractCute
  def hasScxmlProperty(self, name: str) -> bool:
    """
    Qt's 'bool QScxmlDataModel::hasScxmlProperty(const QString &name) const',
    an abstract method: a class built on QScxmlDataModel writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#hasScxmlProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().hasScxmlProperty(name)': Qt has no 'hasScxmlProperty' of
      its own to run.
    """
    #  bool QScxmlDataModel::hasScxmlProperty(const QString &name) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'hasScxmlProperty' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK15QScxmlDataModel16hasScxmlPropertyERK7QString', name,
    )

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
  @AbstractCute
  def setScxmlEvent(self, event: QScxmlEvent) -> None:
    """
    Qt's 'void QScxmlDataModel::setScxmlEvent(const QScxmlEvent &event)', an
    abstract method: a class built on QScxmlDataModel writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#setScxmlEvent

    Parameters
    ----------

    event : QScxmlEvent
      Passed on as a value: Qt reads the C++ QScxmlEvent, which stays
      Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().setScxmlEvent(event)': Qt has no 'setScxmlEvent' of its own
      to run.
    """
    #  void QScxmlDataModel::setScxmlEvent(const QScxmlEvent &event)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'setScxmlEvent' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN15QScxmlDataModel13setScxmlEventERK11QScxmlEvent',
        self._valueOf(event),
    )

  @overload(str, QVariant, str)
  @AbstractCute
  def setScxmlProperty(
      self,
      name: str,
      value: QVariant,
      context: str,
  ) -> bool:
    """
    Qt's 'bool QScxmlDataModel::setScxmlProperty(const QString &name, const
    QVariant &value, const QString &context)', an abstract method: a class
    built on QScxmlDataModel writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().setScxmlProperty(name, value, context)': Qt has no
      'setScxmlProperty' of its own to run.
    """
    #  bool QScxmlDataModel::setScxmlProperty(const QString &name, const
    #      QVariant &value, const QString &context)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'setScxmlProperty' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN15QScxmlDataModel16setScxmlPropertyERK7QStringRK8QVariant'
        'S2_',
        name, self._valueOf(value), context,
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QScxmlDataModel::QScxmlDataModel(QObject *parent)' at once:
    Qt watches the object from then on.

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
        self._addressOf(parent),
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

  @overload(QMap[str, QVariant])
  @AbstractCute
  def setup(self, initialDataValues: QMap[str, QVariant]) -> bool:
    """
    Qt's 'bool QScxmlDataModel::setup(const QVariantMap &initialDataValues)',
    an abstract method: a class built on QScxmlDataModel writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmldatamodel.html#setup

    Parameters
    ----------

    initialDataValues : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().setup(initialDataValues)': Qt has no 'setup' of its own to
      run.
    """
    #  bool QScxmlDataModel::setup(const QVariantMap &initialDataValues)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'setup' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN15QScxmlDataModel5setupERK4QMapI7QString8QVariantE',
        self._valueOf(initialDataValues),
    )

  @overload(int)
  @AbstractCute
  def evaluateToString(self, id: int) -> Tuple[str, bool]:
    """
    Qt's 'QString
    QScxmlDataModel::evaluateToString(QScxmlExecutableContent::EvaluatorId
    id, bool *ok)', an abstract method: a class built on QScxmlDataModel
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().evaluateToString(id)': Qt has no 'evaluateToString' of its
      own to run.
    """
    #  QString QScxmlDataModel::evaluateToString(QScxmlExecutableContent::
    #      EvaluatorId id, bool *ok)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'evaluateToString' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needEvaluator(id)
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN15QScxmlDataModel16evaluateToStringEiPb',
        id, ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(int)
  @AbstractCute
  def evaluateToBool(self, id: int) -> Tuple[bool, bool]:
    """
    Qt's 'bool
    QScxmlDataModel::evaluateToBool(QScxmlExecutableContent::EvaluatorId id,
    bool *ok)', an abstract method: a class built on QScxmlDataModel writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().evaluateToBool(id)': Qt has no 'evaluateToBool' of its own
      to run.
    """
    #  bool QScxmlDataModel::evaluateToBool(QScxmlExecutableContent::
    #      EvaluatorId id, bool *ok)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'evaluateToBool' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needEvaluator(id)
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN15QScxmlDataModel14evaluateToBoolEiPb',
        id, ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(int)
  @AbstractCute
  def evaluateToVariant(self, id: int) -> Tuple[QVariant, bool]:
    """
    Qt's 'QVariant
    QScxmlDataModel::evaluateToVariant(QScxmlExecutableContent::EvaluatorId
    id, bool *ok)', an abstract method: a class built on QScxmlDataModel
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().evaluateToVariant(id)': Qt has no 'evaluateToVariant' of
      its own to run.
    """
    #  QVariant QScxmlDataModel::evaluateToVariant(QScxmlExecutableContent::
    #      EvaluatorId id, bool *ok)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'evaluateToVariant' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needEvaluator(id)
    ok = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZN15QScxmlDataModel17evaluateToVariantEiPb',
        id, ctypes.addressof(ok),
    )
    from ..QtCore import QVariant
    given = QVariant._cuteOwning(address)
    return given, ok.value

  @overload(int)
  @AbstractCute
  def evaluateToVoid(self, id: int) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateToVoid(QScxmlExecutableContent::EvaluatorId id,
    bool *ok)', an abstract method: a class built on QScxmlDataModel writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().evaluateToVoid(id)': Qt has no 'evaluateToVoid' of its own
      to run.
    """
    #  void QScxmlDataModel::evaluateToVoid(QScxmlExecutableContent::
    #      EvaluatorId id, bool *ok)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'evaluateToVoid' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needEvaluator(id)
    ok = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN15QScxmlDataModel14evaluateToVoidEiPb',
        id, ctypes.addressof(ok),
    )
    return ok.value

  @overload(int)
  @AbstractCute
  def evaluateAssignment(self, id: int) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateAssignment(QScxmlExecutableContent::EvaluatorId
    id, bool *ok)', an abstract method: a class built on QScxmlDataModel
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().evaluateAssignment(id)': Qt has no 'evaluateAssignment' of
      its own to run.
    """
    #  void QScxmlDataModel::evaluateAssignment(QScxmlExecutableContent::
    #      EvaluatorId id, bool *ok)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'evaluateAssignment' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needEvaluator(id, 'assignment')
    ok = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN15QScxmlDataModel18evaluateAssignmentEiPb',
        id, ctypes.addressof(ok),
    )
    return ok.value

  @overload(int)
  @AbstractCute
  def evaluateInitialization(self, id: int) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateInitialization(QScxmlExecutableContent::
    EvaluatorId id, bool *ok)', an abstract method: a class built on
    QScxmlDataModel writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().evaluateInitialization(id)': Qt has no
      'evaluateInitialization' of its own to run.
    """
    #  void QScxmlDataModel::evaluateInitialization(QScxmlExecutableContent::
    #      EvaluatorId id, bool *ok)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'evaluateInitialization'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needEvaluator(id, 'assignment')
    ok = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN15QScxmlDataModel22evaluateInitializationEiPb',
        id, ctypes.addressof(ok),
    )
    return ok.value

  @overload(int, ForeachLoopBody)
  @AbstractCute
  def evaluateForeach(
      self,
      id: int,
      body: ForeachLoopBody,
  ) -> bool:
    """
    Qt's 'void
    QScxmlDataModel::evaluateForeach(QScxmlExecutableContent::EvaluatorId id,
    bool *ok, ForeachLoopBody *body)', an abstract method: a class built on
    QScxmlDataModel writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmldatamodel.html#evaluateForeach

    Parameters
    ----------

    id : int
      Passed on as it is.

    body : ForeachLoopBody
      Passed on as the address of its C++ object.

    Returns
    -------

    bool
      The number Qt takes back for 'ok', written nowhere where Qt hands no
      place for it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlDataModel,
      as 'super().evaluateForeach(id, body)': Qt has no 'evaluateForeach' of
      its own to run.
    """
    #  void QScxmlDataModel::evaluateForeach(QScxmlExecutableContent::
    #      EvaluatorId id, bool *ok, ForeachLoopBody *body)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlDataModel has no 'evaluateForeach' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needEvaluator(id, 'foreach')
    ok = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN15QScxmlDataModel15evaluateForeachEiPbPNS_15ForeachLoopBo'
        'dyE',
        id, ctypes.addressof(ok), self._addressOf(body),
    )
    return ok.value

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
