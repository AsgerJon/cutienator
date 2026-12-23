"""
QSqlResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/qsqlresult.h, Qt 6.12.0. Changes made here are lost, save
#  'boundValues', written by hand on 2026-12-17, and 'fetch',
#  'boundValueName', 'bindValue', written by hand on 2026-12-18, and
#  '_needDriver', '_needRows', 'exec', 'prepare' and 'execBatch', written by
#  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList, Qt
from . import QSql

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QSqlDriver, QSqlError, QSqlRecord
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSqlDriver = WAIT['QSqlDriver']
  QSqlError = WAIT['QSqlError']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSqlResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSqlResult: a plain Python object standing in front
  of one C++ QSqlResult.

  What exists
  -----------

  Every function of Qt's QSqlResult that has a ritual and that Python can
  call so far, 51 names in all: 'handle', 'at', 'lastQuery', 'lastError',
  'isValid', 'isActive', 'isSelect', 'isForwardOnly', 'driver', 'setAt',
  'setActive', 'setLastError', 'setQuery', 'setSelect', 'setForwardOnly',
  'exec', 'prepare', 'savePrepare', 'bindValue', 'addBindValue',
  'boundValue', 'bindValueType', 'boundValueCount', 'boundValues',
  'executedQuery', 'boundValueNames', 'boundValueName', 'clear',
  'hasOutValues', 'bindingSyntax', 'data', 'isNull', 'reset', 'fetch',
  'fetchNext', 'fetchPrevious', 'fetchFirst', 'fetchLast', 'size',
  'numRowsAffected', 'record', 'lastInsertId', 'virtual_hook', 'execBatch',
  'detachFromResultSet', 'setNumericalPrecisionPolicy',
  'numericalPrecisionPolicy', 'setPositionalBindingEnabled',
  'isPositionalBindingEnabled', 'nextResult', 'resetBindCount'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSqlResult::~QSqlResult()': the destructor: Python never removes a
    C++ QSqlResult.
  - Qt's 'QVariantList &QSqlResult::boundValues(Qt::Disambiguated_t a0)':
    gives 'QList<QVariant>', which has no cute class yet.

  What has no ritual
  ------------------

  5 of the 62 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSqlResult is created at the first use, not by 'QSqlResult(...)':
    Python never removes it, and what its destructor undoes would last for
    good. Qt reads what it was handed as that is at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSqlResult.
  - A class of a program built on QSqlResult writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QSqlResult, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class BindingSyntax(CuteNum):
    """
    The enum 'QSqlResult::BindingSyntax' of Qt, with the 2 names Qt gives in
    it.
    """

    PositionalBinding = Kee[int](0)
    NamedBinding = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlResult'

  #  A C++ QSqlResult Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSqlResult'

  #  The functions Qt calls itself that QSqlResult is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'handle': (
          ('_ZNK10QSqlResult6handleEv',
           ('address', 'value', 'QtCore:QVariant'),
           ()),
      ),
      'setAt': (
          ('_ZN10QSqlResult5setAtEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setActive': (
          ('_ZN10QSqlResult9setActiveEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setLastError': (
          ('_ZN10QSqlResult12setLastErrorERK9QSqlError',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtSql:QSqlError'),
           )),
      ),
      'setQuery': (
          ('_ZN10QSqlResult8setQueryERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setSelect': (
          ('_ZN10QSqlResult9setSelectEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setForwardOnly': (
          ('_ZN10QSqlResult14setForwardOnlyEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'exec': (
          ('_ZN10QSqlResult4execEv',
           ('bool', 'number', ''),
           ()),
      ),
      'prepare': (
          ('_ZN10QSqlResult7prepareERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'savePrepare': (
          ('_ZN10QSqlResult11savePrepareERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'bindValue': (
          ('_ZN10QSqlResult9bindValueEiRK8QVariant6QFlagsIN4QSql13ParamType'
           'FlagEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QVariant'),
               ('int', 'flags', 'QtSql:QSql.ParamTypeFlag'),
           )),
          ('_ZN10QSqlResult9bindValueERK7QStringRK8QVariant6QFlagsIN4QSql13'
           'ParamTypeFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
               ('int', 'flags', 'QtSql:QSql.ParamTypeFlag'),
           )),
      ),
      'data': (
          ('_ZN10QSqlResult4dataEi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
           )),
      ),
      'isNull': (
          ('_ZN10QSqlResult6isNullEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'reset': (
          ('_ZN10QSqlResult5resetERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'fetch': (
          ('_ZN10QSqlResult5fetchEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'fetchNext': (
          ('_ZN10QSqlResult9fetchNextEv',
           ('bool', 'number', ''),
           ()),
      ),
      'fetchPrevious': (
          ('_ZN10QSqlResult13fetchPreviousEv',
           ('bool', 'number', ''),
           ()),
      ),
      'fetchFirst': (
          ('_ZN10QSqlResult10fetchFirstEv',
           ('bool', 'number', ''),
           ()),
      ),
      'fetchLast': (
          ('_ZN10QSqlResult9fetchLastEv',
           ('bool', 'number', ''),
           ()),
      ),
      'size': (
          ('_ZN10QSqlResult4sizeEv',
           ('int', 'number', ''),
           ()),
      ),
      'numRowsAffected': (
          ('_ZN10QSqlResult15numRowsAffectedEv',
           ('int', 'number', ''),
           ()),
      ),
      'record': (
          ('_ZNK10QSqlResult6recordEv',
           ('address', 'value', 'QtSql:QSqlRecord'),
           ()),
      ),
      'lastInsertId': (
          ('_ZNK10QSqlResult12lastInsertIdEv',
           ('address', 'value', 'QtCore:QVariant'),
           ()),
      ),
      'virtual_hook': (
          ('_ZN10QSqlResult12virtual_hookEiPv',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'memory', ''),
           )),
      ),
      'execBatch': (
          ('_ZN10QSqlResult9execBatchEb',
           ('bool', 'number', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'detachFromResultSet': (
          ('_ZN10QSqlResult19detachFromResultSetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setNumericalPrecisionPolicy': (
          ('_ZN10QSqlResult27setNumericalPrecisionPolicyEN4QSql24NumericalP'
           'recisionPolicyE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtSql:QSql.NumericalPrecisionPolicy'),
           )),
      ),
      'nextResult': (
          ('_ZN10QSqlResult10nextResultEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def handle(self) -> QVariant:
    """
    Calls Qt's 'QVariant QSqlResult::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#handle

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSqlResult::handle() const
    ritual = 'ritual_ZNK10QSqlResult6handleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QSqlResult6handleEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def at(self) -> int:
    """
    Calls Qt's 'int QSqlResult::at() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#at
    """
    #  int QSqlResult::at() const
    return self.uglySide.call('ritual_ZNK10QSqlResult2atEv')

  def lastQuery(self) -> str:
    """
    Calls Qt's 'QString QSqlResult::lastQuery() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#lastQuery

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlResult::lastQuery() const
    return self.uglySide.call('ritual_ZNK10QSqlResult9lastQueryEv')

  def lastError(self) -> QSqlError:
    """
    Calls Qt's 'QSqlError QSqlResult::lastError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#lastError

    Returns
    -------

    QSqlError
      A new cute QSqlError around the copy Qt gave back. Python owns it.
    """
    #  QSqlError QSqlResult::lastError() const
    address = self.uglySide.call('ritual_ZNK10QSqlResult9lastErrorEv')
    from . import QSqlError
    return QSqlError._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#isValid
    """
    #  bool QSqlResult::isValid() const
    return self.uglySide.call('ritual_ZNK10QSqlResult7isValidEv')

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::isActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#isActive
    """
    #  bool QSqlResult::isActive() const
    return self.uglySide.call('ritual_ZNK10QSqlResult8isActiveEv')

  def isSelect(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::isSelect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#isSelect
    """
    #  bool QSqlResult::isSelect() const
    return self.uglySide.call('ritual_ZNK10QSqlResult8isSelectEv')

  def isForwardOnly(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::isForwardOnly() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#isForwardOnly
    """
    #  bool QSqlResult::isForwardOnly() const
    return self.uglySide.call('ritual_ZNK10QSqlResult13isForwardOnlyEv')

  def _needDriver(self) -> None:
    """
    Refuses what Qt does by the driver of the result where there is none.
    Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    RuntimeError
      It was made with None.
    """
    if QSqlResult.driver(self) is None:
      infoSpec = """%r has no QSqlDriver, which writes the values into a
      query."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))

  @staticmethod
  def _needRows(values: QList[QVariant]) -> None:
    """
    Refuses to execute a batch whose lists are of different lengths: Qt takes
    a value out of each for as many rows as the first has, without a look.
    Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    ValueError
      One of the lists is shorter than the first.
    """
    sizes = [len(one.toList()) for one in values]
    if sizes and min(sizes) < sizes[0]:
      infoSpec = """A batch takes a list of values for each placeholder, all
      of one length: the first here has %d, and another %d."""
      raise ValueError(' '.join(
          (infoSpec % (sizes[0], min(sizes))).split()))

  def driver(self) -> Optional[QSqlDriver]:
    """
    Calls Qt's 'const QSqlDriver *QSqlResult::driver() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#driver

    Returns
    -------

    Optional[QSqlDriver]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSqlDriver *QSqlResult::driver() const
    address = self.uglySide.call('ritual_ZNK10QSqlResult6driverEv')
    from . import QSqlDriver
    return QSqlDriver._cuteAt(address)

  @overload(str)
  def boundValue(self, placeholder: str) -> QVariant:
    """
    Calls Qt's 'QVariant QSqlResult::boundValue(const QString &placeholder)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#boundValue

    Parameters
    ----------

    placeholder : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSqlResult::boundValue(const QString &placeholder) const
    address = self.uglySide.call(
        'ritual_ZNK10QSqlResult10boundValueERK7QString', placeholder,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def boundValue(self, pos: int) -> QVariant:
    """
    Calls Qt's 'QVariant QSqlResult::boundValue(int pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#boundValue

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSqlResult::boundValue(int pos) const
    address = self.uglySide.call('ritual_ZNK10QSqlResult10boundValueEi', pos)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(str)
  def bindValueType(self, placeholder: str) -> QSql.ParamType:
    """
    Calls Qt's 'QSql::ParamType QSqlResult::bindValueType(const QString
    &placeholder) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#bindValueType

    Parameters
    ----------

    placeholder : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QSql.ParamType
      The value standing for the combination Qt gave back.
    """
    #  QSql::ParamType QSqlResult::bindValueType(const QString &placeholder)
    #      const
    return QSql.ParamType(self.uglySide.call(
        'ritual_ZNK10QSqlResult13bindValueTypeERK7QString', placeholder,
    ))

  @overload(int)
  def bindValueType(self, pos: int) -> QSql.ParamType:
    """
    Calls Qt's 'QSql::ParamType QSqlResult::bindValueType(int pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#bindValueType

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QSql.ParamType
      The value standing for the combination Qt gave back.
    """
    #  QSql::ParamType QSqlResult::bindValueType(int pos) const
    return QSql.ParamType(self.uglySide.call(
        'ritual_ZNK10QSqlResult13bindValueTypeEi', pos,
    ))

  def boundValueCount(self) -> int:
    """
    Calls Qt's 'int QSqlResult::boundValueCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#boundValueCount
    """
    #  int QSqlResult::boundValueCount() const
    return self.uglySide.call('ritual_ZNK10QSqlResult15boundValueCountEv')

  @overload()
  @overload(WAIT['Qt.Disambiguated_t'])
  def boundValues(
      self,
      a0: Optional[Qt.Disambiguated_t] = None,
  ) -> QList[QVariant]:
    """
    Calls Qt's 'QVariantList QSqlResult::boundValues(Qt::Disambiguated_t a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#boundValues

    Parameters
    ----------

    a0 : Optional[Qt.Disambiguated_t]
      The tag by which Qt tells two functions of one name apart in C++. It
      says nothing, and is left out, as in C++.

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    if a0 is None:
      from ..QtCore import Qt
      a0 = Qt.Disambiguated_t()
    #  QVariantList QSqlResult::boundValues(Qt::Disambiguated_t a0) const
    address = self.uglySide.call(
        'ritual_ZNK10QSqlResult11boundValuesEN2Qt15Disambiguated_tE',
        self._valueOf(a0),
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteOwning(address)

  def executedQuery(self) -> str:
    """
    Calls Qt's 'QString QSqlResult::executedQuery() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#executedQuery

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlResult::executedQuery() const
    return self.uglySide.call('ritual_ZNK10QSqlResult13executedQueryEv')

  def boundValueNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QSqlResult::boundValueNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#boundValueNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QSqlResult::boundValueNames() const
    address = self.uglySide.call('ritual_ZNK10QSqlResult15boundValueNamesEv')
    return QStringList._cuteOwning(address)

  @overload(int)
  def boundValueName(self, pos: int) -> str:
    """
    Calls Qt's 'QString QSqlResult::boundValueName(int pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#boundValueName

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    IndexError
      'pos' is below 0, where C++ reads before its list.
    """
    #  QString QSqlResult::boundValueName(int pos) const
    if pos < 0:
      infoSpec = """There is no bound value %d: Qt would read before its
      first."""
      raise IndexError(' '.join((infoSpec % pos).split()))
    return self.uglySide.call(
        'ritual_ZNK10QSqlResult14boundValueNameEi', pos,
    )

  def hasOutValues(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::hasOutValues() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#hasOutValues
    """
    #  bool QSqlResult::hasOutValues() const
    return self.uglySide.call('ritual_ZNK10QSqlResult12hasOutValuesEv')

  def bindingSyntax(self) -> BindingSyntax:
    """
    Calls Qt's 'BindingSyntax QSqlResult::bindingSyntax() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#bindingSyntax

    Returns
    -------

    BindingSyntax
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'BindingSyntax(number)'
      gives.
    """
    #  BindingSyntax QSqlResult::bindingSyntax() const
    return QSqlResult.BindingSyntax(self.uglySide.call(
        'ritual_ZNK10QSqlResult13bindingSyntaxEv',
    ))

  def record(self) -> QSqlRecord:
    """
    Calls Qt's 'QSqlRecord QSqlResult::record() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#record

    Returns
    -------

    QSqlRecord
      A new cute QSqlRecord around the copy Qt gave back. Python owns it.
    """
    #  QSqlRecord QSqlResult::record() const
    ritual = 'ritual_ZNK10QSqlResult6recordEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QSqlResult6recordEv'
    address = self.uglySide.call(ritual)
    from . import QSqlRecord
    return QSqlRecord._cuteOwning(address)

  def lastInsertId(self) -> QVariant:
    """
    Calls Qt's 'QVariant QSqlResult::lastInsertId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#lastInsertId

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSqlResult::lastInsertId() const
    ritual = 'ritual_ZNK10QSqlResult12lastInsertIdEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QSqlResult12lastInsertIdEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def numericalPrecisionPolicy(self) -> QSql.NumericalPrecisionPolicy:
    """
    Calls Qt's 'QSql::NumericalPrecisionPolicy
    QSqlResult::numericalPrecisionPolicy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresult.html#numericalPrecisionPolicy

    Returns
    -------

    QSql.NumericalPrecisionPolicy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSql.NumericalPrecisionPolicy(number)' gives.
    """
    #  QSql::NumericalPrecisionPolicy QSqlResult::numericalPrecisionPolicy()
    #      const
    return QSql.NumericalPrecisionPolicy(self.uglySide.call(
        'ritual_ZNK10QSqlResult24numericalPrecisionPolicyEv',
    ))

  def isPositionalBindingEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::isPositionalBindingEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresult.html#isPositionalBindingEnabled
    """
    #  bool QSqlResult::isPositionalBindingEnabled() const
    return self.uglySide.call(
        'ritual_ZNK10QSqlResult26isPositionalBindingEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setAt(self, at: int) -> None:
    """
    Calls Qt's 'void QSqlResult::setAt(int at)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#setAt

    Parameters
    ----------

    at : int
      Passed on as it is.
    """
    #  void QSqlResult::setAt(int at)
    ritual = 'ritual_ZN10QSqlResult5setAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult5setAtEi'
    self.uglySide.call(ritual, at)

  @overload(bool)
  def setActive(self, a: bool) -> None:
    """
    Calls Qt's 'void QSqlResult::setActive(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#setActive

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void QSqlResult::setActive(bool a)
    ritual = 'ritual_ZN10QSqlResult9setActiveEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult9setActiveEb'
    self.uglySide.call(ritual, a)

  @overload(QSqlError)
  def setLastError(self, e: QSqlError) -> None:
    """
    Calls Qt's 'void QSqlResult::setLastError(const QSqlError &e)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#setLastError

    Parameters
    ----------

    e : QSqlError
      Passed on as a value: Qt reads the C++ QSqlError, which stays Python's
      own.
    """
    #  void QSqlResult::setLastError(const QSqlError &e)
    ritual = 'ritual_ZN10QSqlResult12setLastErrorERK9QSqlError'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult12setLastErrorERK9QSqlError'
    self.uglySide.call(ritual, self._valueOf(e))

  @overload(str)
  def setQuery(self, query: str) -> None:
    """
    Calls Qt's 'void QSqlResult::setQuery(const QString &query)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#setQuery

    Parameters
    ----------

    query : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSqlResult::setQuery(const QString &query)
    ritual = 'ritual_ZN10QSqlResult8setQueryERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult8setQueryERK7QString'
    self.uglySide.call(ritual, query)

  @overload(bool)
  def setSelect(self, s: bool) -> None:
    """
    Calls Qt's 'void QSqlResult::setSelect(bool s)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#setSelect

    Parameters
    ----------

    s : bool
      Passed on as it is.
    """
    #  void QSqlResult::setSelect(bool s)
    ritual = 'ritual_ZN10QSqlResult9setSelectEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult9setSelectEb'
    self.uglySide.call(ritual, s)

  @overload(bool)
  def setForwardOnly(self, forward: bool) -> None:
    """
    Calls Qt's 'void QSqlResult::setForwardOnly(bool forward)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#setForwardOnly

    Parameters
    ----------

    forward : bool
      Passed on as it is.
    """
    #  void QSqlResult::setForwardOnly(bool forward)
    ritual = 'ritual_ZN10QSqlResult14setForwardOnlyEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult14setForwardOnlyEb'
    self.uglySide.call(ritual, forward)

  @overload(QSql.NumericalPrecisionPolicy)
  def setNumericalPrecisionPolicy(
      self,
      policy: QSql.NumericalPrecisionPolicy,
  ) -> None:
    """
    Calls Qt's 'void
    QSqlResult::setNumericalPrecisionPolicy(QSql::NumericalPrecisionPolicy
    policy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresult.html#setNumericalPrecisionPolicy

    Parameters
    ----------

    policy : QSql.NumericalPrecisionPolicy
      Passed on as its number.
    """
    #  void QSqlResult::setNumericalPrecisionPolicy(QSql::
    #      NumericalPrecisionPolicy policy)
    ritual = (
        'ritual_ZN10QSqlResult27setNumericalPrecisionPolicyEN4QSql24Numeric'
        'alPrecisionPolicyE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QSqlResult27setNumericalPrecisionPolicyEN4QSql24N'
          'umericalPrecisionPolicyE')
    self.uglySide.call(ritual, policy.value)

  @overload(bool)
  def setPositionalBindingEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QSqlResult::setPositionalBindingEnabled(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresult.html#setPositionalBindingEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QSqlResult::setPositionalBindingEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN10QSqlResult27setPositionalBindingEnabledEb', enable,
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

  @overload(QSqlDriver)
  @overload(NoneType)
  def __init__(self, db: Optional[QSqlDriver]) -> None:
    """
    Notes what was given, for Qt's 'QSqlResult::QSqlResult(const QSqlDriver
    *db)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#QSqlResult

    Parameters
    ----------

    db : Optional[QSqlDriver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSqlResult::QSqlResult(const QSqlDriver *db)
    self._noteCreation(QSqlResult, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN10QSqlResultC1EPK10QSqlDriver',
        self._addressOf(db),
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

  def exec(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::exec()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#exec
    """
    #  bool QSqlResult::exec()
    if QSqlResult.boundValueCount(self):
      self._needDriver()
    ritual = 'ritual_ZN10QSqlResult4execEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult4execEv'
    return self.uglySide.call(ritual)

  @overload(str)
  def prepare(self, query: str) -> bool:
    """
    Calls Qt's 'bool QSqlResult::prepare(const QString &query)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#prepare

    Parameters
    ----------

    query : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSqlResult::prepare(const QString &query)
    self._needDriver()
    ritual = 'ritual_ZN10QSqlResult7prepareERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult7prepareERK7QString'
    return self.uglySide.call(ritual, query)

  @overload(str)
  def savePrepare(self, sqlquery: str) -> bool:
    """
    Calls Qt's 'bool QSqlResult::savePrepare(const QString &sqlquery)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#savePrepare

    Parameters
    ----------

    sqlquery : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSqlResult::savePrepare(const QString &sqlquery)
    ritual = 'ritual_ZN10QSqlResult11savePrepareERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult11savePrepareERK7QString'
    return self.uglySide.call(ritual, sqlquery)

  @overload(int, QVariant, QSql.ParamType)
  def bindValue(self, pos: int, val: QVariant, type: QSql.ParamType) -> None:
    """
    Calls Qt's 'void QSqlResult::bindValue(int pos, const QVariant &val,
    QSql::ParamType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#bindValue

    Parameters
    ----------

    pos : int
      Passed on as it is.

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    type : QSql.ParamType
      Passed on as its number.

    Raises
    ------

    IndexError
      'pos' is below 0, where C++ writes before its list.

    OverflowError
      'pos' is the largest an int holds, and Qt's count of one more
      overflows.

    MemoryError
      The system has no room for so many bound values: C++ would end the
      program.
    """
    #  void QSqlResult::bindValue(int pos, const QVariant &val,
    #      QSql::ParamType type)
    self._growTo(pos, 16, 'QSqlResult::bindValue')
    ritual = (
        'ritual_ZN10QSqlResult9bindValueEiRK8QVariant6QFlagsIN4QSql13ParamT'
        'ypeFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QSqlResult9bindValueEiRK8QVariant6QFlagsIN4QSql13'
          'ParamTypeFlagEE')
    self.uglySide.call(ritual, pos, self._valueOf(val), type.value)

  @overload(str, QVariant, QSql.ParamType)
  def bindValue(
      self,
      placeholder: str,
      val: QVariant,
      type: QSql.ParamType,
  ) -> None:
    """
    Calls Qt's 'void QSqlResult::bindValue(const QString &placeholder, const
    QVariant &val, QSql::ParamType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#bindValue

    Parameters
    ----------

    placeholder : str
      Passed on as it is: a QString is made of it for the call.

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    type : QSql.ParamType
      Passed on as its number.
    """
    #  void QSqlResult::bindValue(const QString &placeholder, const QVariant
    #      &val, QSql::ParamType type)
    ritual = (
        'ritual_ZN10QSqlResult9bindValueERK7QStringRK8QVariant6QFlagsIN4QSq'
        'l13ParamTypeFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QSqlResult9bindValueERK7QStringRK8QVariant6QFlags'
          'IN4QSql13ParamTypeFlagEE')
    self.uglySide.call(ritual, placeholder, self._valueOf(val), type.value)

  @overload(QVariant, QSql.ParamType)
  def addBindValue(self, val: QVariant, type: QSql.ParamType) -> None:
    """
    Calls Qt's 'void QSqlResult::addBindValue(const QVariant &val,
    QSql::ParamType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#addBindValue

    Parameters
    ----------

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    type : QSql.ParamType
      Passed on as its number.
    """
    #  void QSqlResult::addBindValue(const QVariant &val, QSql::ParamType
    #      type)
    self.uglySide.call(
        'ritual_ZN10QSqlResult12addBindValueERK8QVariant6QFlagsIN4QSql13Par'
        'amTypeFlagEE',
        self._valueOf(val), type.value,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QSqlResult::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#clear
    """
    #  void QSqlResult::clear()
    self.uglySide.call('ritual_ZN10QSqlResult5clearEv')

  @overload(int)
  @AbstractCute
  def data(self, i: int) -> QVariant:
    """
    Qt's 'QVariant QSqlResult::data(int i)', an abstract method: a class
    built on QSqlResult writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#data

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().data(i)': Qt has no 'data' of its own to run.
    """
    #  QVariant QSqlResult::data(int i)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'data' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZN10QSqlResult4dataEi', i)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def isNull(self, i: int) -> bool:
    """
    Qt's 'bool QSqlResult::isNull(int i)', an abstract method: a class built
    on QSqlResult writes it, and Qt calls what it wrote. No object is made of
    a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#isNull

    Parameters
    ----------

    i : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().isNull(i)': Qt has no 'isNull' of its own to run.
    """
    #  bool QSqlResult::isNull(int i)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'isNull' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZN10QSqlResult6isNullEi', i)

  @overload(str)
  @AbstractCute
  def reset(self, sqlquery: str) -> bool:
    """
    Qt's 'bool QSqlResult::reset(const QString &sqlquery)', an abstract
    method: a class built on QSqlResult writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#reset

    Parameters
    ----------

    sqlquery : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().reset(sqlquery)': Qt has no 'reset' of its own to run.
    """
    #  bool QSqlResult::reset(const QString &sqlquery)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'reset' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN10QSqlResult5resetERK7QString', sqlquery,
    )

  @overload(int)
  @AbstractCute
  def fetch(self, i: int) -> bool:
    """
    Qt's 'bool QSqlResult::fetch(int i)', an abstract method: a class built
    on QSqlResult writes it, and Qt calls what it wrote. No object is made of
    a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#fetch

    Parameters
    ----------

    i : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().fetch(i)': Qt has no 'fetch' of its own to run.

    OverflowError
      'i' is the largest an int holds: Qt counts one row more in an int,
      which overflows, and says it went there.
    """
    #  bool QSqlResult::fetch(int i)
    self._oneMoreFits(i, 'QSqlResult::fetch')
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'fetch' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZN10QSqlResult5fetchEi', i)

  def fetchNext(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::fetchNext()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#fetchNext
    """
    #  bool QSqlResult::fetchNext()
    ritual = 'ritual_ZN10QSqlResult9fetchNextEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult9fetchNextEv'
    return self.uglySide.call(ritual)

  def fetchPrevious(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::fetchPrevious()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#fetchPrevious
    """
    #  bool QSqlResult::fetchPrevious()
    ritual = 'ritual_ZN10QSqlResult13fetchPreviousEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult13fetchPreviousEv'
    return self.uglySide.call(ritual)

  @AbstractCute
  def fetchFirst(self) -> bool:
    """
    Qt's 'bool QSqlResult::fetchFirst()', an abstract method: a class built
    on QSqlResult writes it, and Qt calls what it wrote. No object is made of
    a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#fetchFirst

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().fetchFirst()': Qt has no 'fetchFirst' of its own to run.
    """
    #  bool QSqlResult::fetchFirst()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'fetchFirst' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZN10QSqlResult10fetchFirstEv')

  @AbstractCute
  def fetchLast(self) -> bool:
    """
    Qt's 'bool QSqlResult::fetchLast()', an abstract method: a class built on
    QSqlResult writes it, and Qt calls what it wrote. No object is made of a
    class that leaves it unwritten; see 'AbstractCute'. Called on an eldritch
    object, one Qt made of a class of its own that writes the method in C++,
    it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#fetchLast

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().fetchLast()': Qt has no 'fetchLast' of its own to run.
    """
    #  bool QSqlResult::fetchLast()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'fetchLast' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZN10QSqlResult9fetchLastEv')

  @AbstractCute
  def size(self) -> int:
    """
    Qt's 'int QSqlResult::size()', an abstract method: a class built on
    QSqlResult writes it, and Qt calls what it wrote. No object is made of a
    class that leaves it unwritten; see 'AbstractCute'. Called on an eldritch
    object, one Qt made of a class of its own that writes the method in C++,
    it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#size

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().size()': Qt has no 'size' of its own to run.
    """
    #  int QSqlResult::size()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'size' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZN10QSqlResult4sizeEv')

  @AbstractCute
  def numRowsAffected(self) -> int:
    """
    Qt's 'int QSqlResult::numRowsAffected()', an abstract method: a class
    built on QSqlResult writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#numRowsAffected

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSqlResult, as
      'super().numRowsAffected()': Qt has no 'numRowsAffected' of its own to
      run.
    """
    #  int QSqlResult::numRowsAffected()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSqlResult has no 'numRowsAffected' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZN10QSqlResult15numRowsAffectedEv')

  @overload(int, object)
  def virtual_hook(self, id: int, data: object) -> None:
    """
    Calls Qt's 'void QSqlResult::virtual_hook(int id, void *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#virtual_hook

    Parameters
    ----------

    id : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QSqlResult::virtual_hook(int id, void *data)
    data = self._memoryOf(data, None, True)
    ritual = 'ritual_ZN10QSqlResult12virtual_hookEiPv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult12virtual_hookEiPv'
    self.uglySide.call(ritual, id, data[0])

  @overload()
  @overload(bool)
  def execBatch(self, arrayBind: bool = False) -> bool:
    """
    Calls Qt's 'bool QSqlResult::execBatch(bool arrayBind)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#execBatch

    Parameters
    ----------

    arrayBind : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QSqlResult::execBatch(bool arrayBind)
    self._needRows(QSqlResult.boundValues(self))
    if QSqlResult.boundValueCount(self):
      self._needDriver()
    ritual = 'ritual_ZN10QSqlResult9execBatchEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult9execBatchEb'
    return self.uglySide.call(ritual, arrayBind)

  def detachFromResultSet(self) -> None:
    """
    Calls Qt's 'void QSqlResult::detachFromResultSet()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqlresult.html#detachFromResultSet
    """
    #  void QSqlResult::detachFromResultSet()
    ritual = 'ritual_ZN10QSqlResult19detachFromResultSetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult19detachFromResultSetEv'
    self.uglySide.call(ritual)

  def nextResult(self) -> bool:
    """
    Calls Qt's 'bool QSqlResult::nextResult()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#nextResult
    """
    #  bool QSqlResult::nextResult()
    ritual = 'ritual_ZN10QSqlResult10nextResultEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QSqlResult10nextResultEv'
    return self.uglySide.call(ritual)

  def resetBindCount(self) -> None:
    """
    Calls Qt's 'void QSqlResult::resetBindCount()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqlresult.html#resetBindCount
    """
    #  void QSqlResult::resetBindCount()
    self.uglySide.call('ritual_ZN10QSqlResult14resetBindCountEv')
