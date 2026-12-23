"""
QScxmlTableData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/qscxmltabledata.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', '__virtual_functions__', '__init__', 'instructions',
#  'dataNames', written by hand on 2026-12-12 and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  '__virtual_left_out__', which held 'instructions' and 'dataNames', now
#  among the virtual functions. So are, for the ledger's P247: '_needKnown',
#  'string', 'evaluatorInfo', 'assignmentInfo', 'foreachInfo' and
#  'serviceFactory', written by hand on 2026-12-23.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QScxmlExecutableContent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QScxmlInvokableServiceFactory


class QScxmlTableData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlTableData: a plain Python object standing in
  front of one C++ QScxmlTableData.

  What exists
  -----------

  Every function of Qt's QScxmlTableData that has a ritual and that Python
  can call so far, 10 names in all: 'string', 'instructions',
  'evaluatorInfo', 'assignmentInfo', 'foreachInfo', 'dataNames',
  'initialSetup', 'name', 'stateMachineTable', 'serviceFactory'. It can be
  made from Python, in 1 way, as an object of a class of a program that
  writes every abstract method; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlTableData::~QScxmlTableData()': the destructor: Python never
    removes a C++ QScxmlTableData.

  What has no ritual
  ------------------

  None of the 12 functions Qt declares, since 2026-12-12: 'instructions'
  and 'dataNames' are written by hand on the rituals written by hand on
  2026-11-25, and the constructor C++ writes itself has a ritual written
  by hand, as the Cute++ class fills in every function Qt leaves open.

  What to expect
  --------------

  - The C++ QScxmlTableData is created at the first use, not by
    'QScxmlTableData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlTableData.
  - 'instructions' and 'dataNames' (by hand, 2026-12-12) give memory as
    Qt gives it, its address, a whole number: the 'qint32' instructions,
    whose end Qt alone knows, and the 'qint32' string ids of the data
    names with their count, '(address, count)'. A class of a program writes
    them in the same shape, and keeps the memory it gives the address of
    for as long as Qt may read it, as the object itself.
  - A class of a program built on QScxmlTableData writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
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
  __qt_class__ = 'QScxmlTableData'

  #  A C++ QScxmlTableData Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlTableData'

  #  The functions Qt calls itself that QScxmlTableData is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'string': (
          ('_ZNK15QScxmlTableData6stringEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      #  Written by hand on 2026-12-12, as 'dataNames' below: the memory
      #  crosses as its address, as for 'stateMachineTable'.
      'instructions': (
          ('_ZNK15QScxmlTableData12instructionsEv',
           ('address', 'memory', ''),
           ()),
      ),
      'evaluatorInfo': (
          ('_ZNK15QScxmlTableData13evaluatorInfoEi',
           ('address', 'value',
            'QtScxml:QScxmlExecutableContent.EvaluatorInfo'),
           (
               ('int', 'number', ''),
           )),
      ),
      'assignmentInfo': (
          ('_ZNK15QScxmlTableData14assignmentInfoEi',
           ('address', 'value',
            'QtScxml:QScxmlExecutableContent.AssignmentInfo'),
           (
               ('int', 'number', ''),
           )),
      ),
      'foreachInfo': (
          ('_ZNK15QScxmlTableData11foreachInfoEi',
           ('address', 'value',
            'QtScxml:QScxmlExecutableContent.ForeachInfo'),
           (
               ('int', 'number', ''),
           )),
      ),
      'dataNames': (
          ('_ZNK15QScxmlTableData9dataNamesEPi',
           ('address', 'memory', ''),
           (
               ('address', 'number given back', 'int'),
           )),
      ),
      'initialSetup': (
          ('_ZNK15QScxmlTableData12initialSetupEv',
           ('int', 'number', ''),
           ()),
      ),
      'name': (
          ('_ZNK15QScxmlTableData4nameEv',
           ('address', 'text', ''),
           ()),
      ),
      'stateMachineTable': (
          ('_ZNK15QScxmlTableData17stateMachineTableEv',
           ('address', 'memory', ''),
           ()),
      ),
      'serviceFactory': (
          ('_ZNK15QScxmlTableData14serviceFactoryEi',
           ('address', 'address', 'QtScxml:QScxmlInvokableServiceFactory'),
           (
               ('int', 'number', ''),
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

  def _needKnown(self, what: str, id: int) -> None:
    """
    Refuses the number of something the table has not: Qt reads there without
    a look. Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    ValueError
      There is none of that number.
    RuntimeError
      It is a table of a class of C++ that does not say how many it has.
    """
    kinds = ('string', 'evaluator', 'assignment', 'foreach', 'factory')
    count = self.uglySide.call('ritual_cute_table_count', kinds.index(what))
    if count < 0:
      infoSpec = """This table was compiled into C++, and does not say how
      many it has of each, so it cannot be asked for the %s %d."""
      raise RuntimeError(' '.join((infoSpec % (what, id)).split()))
    if not 0 <= id < count:
      infoSpec = """There is no %s %d in this table, which has %d of them,
      counted from 0."""
      raise ValueError(' '.join((infoSpec % (what, id, count)).split()))

  @overload(int)
  @AbstractCute
  def string(self, id: int) -> str:
    """
    Qt's 'QString QScxmlTableData::string(QScxmlExecutableContent::StringId
    id) const', an abstract method: a class built on QScxmlTableData writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmltabledata.html#string

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().string(id)': Qt has no 'string' of its own to run.
    """
    #  QString QScxmlTableData::string(QScxmlExecutableContent::StringId id)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'string' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    if id == -1:
      #  Qt's 'NoString'.
      return ''
    self._needKnown('string', id)
    return self.uglySide.call('ritual_ZNK15QScxmlTableData6stringEi', id)

  @overload(int)
  @AbstractCute
  def evaluatorInfo(
      self,
      evaluatorId: int,
  ) -> QScxmlExecutableContent.EvaluatorInfo:
    """
    Qt's 'QScxmlExecutableContent::EvaluatorInfo
    QScxmlTableData::evaluatorInfo(QScxmlExecutableContent::EvaluatorId
    evaluatorId) const', an abstract method: a class built on QScxmlTableData
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmltabledata.html#evaluatorInfo

    Parameters
    ----------

    evaluatorId : int
      Passed on as it is.

    Returns
    -------

    QScxmlExecutableContent.EvaluatorInfo
      A new cute QScxmlExecutableContent::EvaluatorInfo around the copy Qt
      gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().evaluatorInfo(evaluatorId)': Qt has no 'evaluatorInfo' of
      its own to run.
    """
    #  QScxmlExecutableContent::EvaluatorInfo
    #      QScxmlTableData::evaluatorInfo(QScxmlExecutableContent::
    #      EvaluatorId evaluatorId) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'evaluatorInfo' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needKnown('evaluator', evaluatorId)
    address = self.uglySide.call(
        'ritual_ZNK15QScxmlTableData13evaluatorInfoEi', evaluatorId,
    )
    return QScxmlExecutableContent.EvaluatorInfo._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def assignmentInfo(
      self,
      assignmentId: int,
  ) -> QScxmlExecutableContent.AssignmentInfo:
    """
    Qt's 'QScxmlExecutableContent::AssignmentInfo
    QScxmlTableData::assignmentInfo(QScxmlExecutableContent::EvaluatorId
    assignmentId) const', an abstract method: a class built on
    QScxmlTableData writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmltabledata.html#assignmentInfo

    Parameters
    ----------

    assignmentId : int
      Passed on as it is.

    Returns
    -------

    QScxmlExecutableContent.AssignmentInfo
      A new cute QScxmlExecutableContent::AssignmentInfo around the copy Qt
      gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().assignmentInfo(assignmentId)': Qt has no 'assignmentInfo'
      of its own to run.
    """
    #  QScxmlExecutableContent::AssignmentInfo
    #      QScxmlTableData::assignmentInfo(QScxmlExecutableContent::
    #      EvaluatorId assignmentId) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'assignmentInfo' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needKnown('assignment', assignmentId)
    address = self.uglySide.call(
        'ritual_ZNK15QScxmlTableData14assignmentInfoEi', assignmentId,
    )
    return QScxmlExecutableContent.AssignmentInfo._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def foreachInfo(
      self,
      foreachId: int,
  ) -> QScxmlExecutableContent.ForeachInfo:
    """
    Qt's 'QScxmlExecutableContent::ForeachInfo
    QScxmlTableData::foreachInfo(QScxmlExecutableContent::EvaluatorId
    foreachId) const', an abstract method: a class built on QScxmlTableData
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmltabledata.html#foreachInfo

    Parameters
    ----------

    foreachId : int
      Passed on as it is.

    Returns
    -------

    QScxmlExecutableContent.ForeachInfo
      A new cute QScxmlExecutableContent::ForeachInfo around the copy Qt gave
      back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().foreachInfo(foreachId)': Qt has no 'foreachInfo' of its own
      to run.
    """
    #  QScxmlExecutableContent::ForeachInfo
    #      QScxmlTableData::foreachInfo(QScxmlExecutableContent::EvaluatorId
    #      foreachId) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'foreachInfo' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needKnown('foreach', foreachId)
    address = self.uglySide.call(
        'ritual_ZNK15QScxmlTableData11foreachInfoEi', foreachId,
    )
    return QScxmlExecutableContent.ForeachInfo._cuteOwning(address)

  @AbstractCute
  def initialSetup(self) -> int:
    """
    Qt's 'QScxmlExecutableContent::ContainerId
    QScxmlTableData::initialSetup() const', an abstract method: a class built
    on QScxmlTableData writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmltabledata.html#initialSetup

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().initialSetup()': Qt has no 'initialSetup' of its own to
      run.
    """
    #  QScxmlExecutableContent::ContainerId QScxmlTableData::initialSetup()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'initialSetup' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK15QScxmlTableData12initialSetupEv')

  @AbstractCute
  def name(self) -> str:
    """
    Qt's 'QString QScxmlTableData::name() const', an abstract method: a class
    built on QScxmlTableData writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qscxmltabledata.html#name

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().name()': Qt has no 'name' of its own to run.
    """
    #  QString QScxmlTableData::name() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'name' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK15QScxmlTableData4nameEv')

  @AbstractCute
  def stateMachineTable(self) -> Optional[int]:
    """
    Qt's 'const qint32 *QScxmlTableData::stateMachineTable() const', an
    abstract method: a class built on QScxmlTableData writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmltabledata.html#stateMachineTable

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().stateMachineTable()': Qt has no 'stateMachineTable' of its
      own to run.
    """
    #  const qint32 *QScxmlTableData::stateMachineTable() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'stateMachineTable' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK15QScxmlTableData17stateMachineTableEv',
    )

  @overload(int)
  @AbstractCute
  def serviceFactory(
      self,
      id: int,
  ) -> Optional[QScxmlInvokableServiceFactory]:
    """
    Qt's 'QScxmlInvokableServiceFactory *QScxmlTableData::serviceFactory(int
    id) const', an abstract method: a class built on QScxmlTableData writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmltabledata.html#serviceFactory

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[QScxmlInvokableServiceFactory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QScxmlTableData,
      as 'super().serviceFactory(id)': Qt has no 'serviceFactory' of its own
      to run.
    """
    #  QScxmlInvokableServiceFactory *QScxmlTableData::serviceFactory(int id)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'serviceFactory' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._needKnown('factory', id)
    address = self.uglySide.call(
        'ritual_ZNK15QScxmlTableData14serviceFactoryEi', id,
    )
    from . import QScxmlInvokableServiceFactory
    return QScxmlInvokableServiceFactory._cuteAt(address)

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
    Notes what was given, for Qt's 'QScxmlTableData::QScxmlTableData()',
    the constructor C++ writes itself, which is called at the first use.
    Written by hand on 2026-12-12, on the ritual
    'ritual_ZN15QScxmlTableDataC1Ev' written by hand: the C++ object is of
    the Cute++ class, which fills in every function Qt leaves open,
    'instructions' and 'dataNames' among them.

    The class is abstract: only a class of a program built on it, which
    writes every abstract method, is made. It writes 'instructions' and
    'dataNames' as well, which are no worktoy '@abstract' (see their
    docstrings), and a class leaving one of them unwritten is refused
    here, as worktoy refuses one leaving an abstract method unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qscxmltabledata.html

    Raises
    ------

    MissingImplementation
      The class of the program leaves 'instructions' or 'dataNames'
      unwritten. Qt reads through the addresses they give, and C++ would
      end the program reading through none.
    """
    from worktoy.waitaminute.meta import MissingImplementation
    written, _ = self._findWritten()
    missing = [name for name in ('instructions', 'dataNames') if not any(
        self._wroteItself(one, name) for one in written)]
    if missing:
      raise MissingImplementation(type(self), *missing)
    #  QScxmlTableData::QScxmlTableData()
    self._noteCreation(QScxmlTableData, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN15QScxmlTableDataC1Ev',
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

  def dataNames(self) -> Tuple[Optional[int], int]:
    """
    Calls Qt's 'QScxmlExecutableContent::StringId
    *QScxmlTableData::dataNames(int *count) const'. Written by hand on
    2026-12-12, on the ritual written by hand on 2026-11-25: Qt gives the
    address of its string ids of the data names, each a 'qint32', and
    writes their count into a number of C's 'int' handed to it. Python
    reads them so:

      address, count = tableData.dataNames()
      ids = (ctypes.c_int32 * count).from_address(address)[:]

    Each id is one 'string' gives the text of. The memory is the table
    data's, for as long as it lives.

    In Qt it is an abstract method: a class of a program built on
    QScxmlTableData writes it, and Qt calls what it wrote, in this shape,
    'dataNames(self)' giving back '(address, count)', the address of
    memory the class keeps for as long as the object lives. It is no
    worktoy '@abstract', which would run nothing for the table data of a
    state machine Qt made; '__init__' refuses a class that leaves it
    unwritten all the same, with 'MissingImplementation'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmltabledata.html#dataNames

    Returns
    -------

    Tuple[Optional[int], int]
      The address Qt gave back, a whole number, None for no address, and
      the count Qt wrote.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QScxmlTableData, as 'super().dataNames()': Qt has no 'dataNames' of
      its own to run.
    """
    import ctypes
    #  QScxmlExecutableContent::StringId *QScxmlTableData::dataNames(int
    #      *count) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'dataNames' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    #  Qt writes the count here, while 'count' is here.
    count = ctypes.c_int(0)
    address = self.uglySide.call(
        'ritual_ZNK15QScxmlTableData9dataNamesEPi', ctypes.addressof(count))
    return address, count.value

  def instructions(self) -> Optional[int]:
    """
    Calls Qt's 'QScxmlExecutableContent::InstructionId
    *QScxmlTableData::instructions() const'. Written by hand on 2026-12-12,
    on the ritual written by hand on 2026-11-25: Qt gives the address of
    the instructions of the executable content of the state machine, each
    a 'qint32', as a whole number. How many there are Qt does not say:
    each id an instruction names is a place in them, as Qt reads them.

    The memory is the table data's, for as long as it lives.

    In Qt it is an abstract method: a class of a program built on
    QScxmlTableData writes it, and Qt calls what it wrote, in this shape,
    'instructions(self)' giving back the address of memory the class keeps
    for as long as the object lives, or None. It is no worktoy '@abstract',
    which would run nothing for the table data of a state machine Qt made;
    '__init__' refuses a class that leaves it unwritten all the same, with
    'MissingImplementation': Qt reads its executable content through the
    address, and C++ would end the program reading through none.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmltabledata.html#instructions

    Returns
    -------

    Optional[int]
      The address Qt gave back, a whole number; None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QScxmlTableData, as 'super().instructions()': Qt has no
      'instructions' of its own to run.
    """
    #  QScxmlExecutableContent::InstructionId
    #      *QScxmlTableData::instructions() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QScxmlTableData has no 'instructions' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK15QScxmlTableData12instructionsEv')
