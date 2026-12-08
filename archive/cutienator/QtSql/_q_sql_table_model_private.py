"""
QSqlTableModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSql/6.12.0/QtSql/private/qsqltablemodel_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSqlTableModelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QSqlQueryModelPrivate, QSqlTableModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QSqlRecord
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSqlRecord = WAIT['QSqlRecord']
  QVariant = WAIT['QVariant']


class QSqlTableModelPrivate(QSqlQueryModelPrivate):
  """
  The cute side of Qt's QSqlTableModelPrivate: a plain Python object standing
  in front of one C++ QSqlTableModelPrivate.

  It is built on the cute 'QSqlQueryModelPrivate', as Qt's
  QSqlTableModelPrivate is built on Qt's QSqlQueryModelPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSqlTableModelPrivate that has a ritual and that
  Python can call so far, 10 names in all: 'q_func', 'clear', 'clearCache',
  'record', 'exec', 'revertCachedRow', 'nameToIndex', 'strippedFieldName',
  'insertCount', 'initRecordAndPrimaryIndex'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QSqlTableModelPrivate that
  Python can read are attributes, 10 in all: 'db', 'sortColumn', 'sortOrder',
  'strategy', 'busyInsertingRows', 'editQuery', 'primaryIndex', 'tableName',
  'filter', 'autoColumn'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSqlTableModel *QSqlTableModelPrivate::q_func() const': takes
    in Python what 'QSqlTableModel *QSqlTableModelPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QSqlTableModelPrivate is created at the first use, not by
    'QSqlTableModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSqlTableModelPrivate.
  """

  #  The enums Qt writes inside QSqlTableModelPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Op(CuteNum):
    """
    The enum 'QSqlTableModelPrivate::Op' of Qt, with the 4 names Qt gives in
    it.
    """

    NULL = Kee[int](0)
    Insert = Kee[int](1)
    Update = Kee[int](2)
    Delete = Kee[int](3)

  #  The classes Qt writes inside QSqlTableModelPrivate, each a class in here
  #  as in C++.

  class ModifiedRow(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSqlTableModelPrivate::ModifiedRow: a plain Python
    object standing in front of one C++ QSqlTableModelPrivate::ModifiedRow.

    C++ hands a QSqlTableModelPrivate::ModifiedRow around as a copy, so every
    C++ QSqlTableModelPrivate::ModifiedRow behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QSqlTableModelPrivate::ModifiedRow that has a
    ritual and that Python can call so far, 10 names in all: 'rec', 'recRef',
    'setValue', 'submitted', 'setSubmitted', 'refresh', 'insert', 'revert',
    'primaryValues', 'setGenerated'. It can be made from Python, in 1 way;
    see '__init__'. The data members of Qt's
    QSqlTableModelPrivate::ModifiedRow that Python can read are attributes, 4
    in all: 'm_rec', 'm_db_values', 'm_submitted', 'm_insert'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSqlTableModelPrivate::ModifiedRow::ModifiedRow(Op o, const
      QSqlRecord &r)': names the enum 'QSqlTableModelPrivate::Op', whose
      class cannot be named here.
    - Qt's 'Op QSqlTableModelPrivate::ModifiedRow::op() const': gives the
      enum 'QSqlTableModelPrivate::Op', whose class cannot be named here.
    - Qt's 'void QSqlTableModelPrivate::ModifiedRow::setOp(Op o)': names the
      enum 'QSqlTableModelPrivate::Op', whose class cannot be named here.
    - Qt's 'QSqlTableModelPrivate::ModifiedRow::~ModifiedRow()': the
      destructor: Python removes its C++ QSqlTableModelPrivate::ModifiedRow
      by it, and has no other use for it.
    - Qt's 'reads the data member Op
      QSqlTableModelPrivate::ModifiedRow::m_op': gives the enum
      'QSqlTableModelPrivate::Op', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QSqlTableModelPrivate::ModifiedRow is created at the first use,
      not by 'QSqlTableModelPrivate::ModifiedRow(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSqlTableModelPrivate::ModifiedRow back gives a
      copy the ritual made for Python, in a new cute
      QSqlTableModelPrivate::ModifiedRow.
    - Each name of Qt's QSqlTableModelPrivate::ModifiedRow that has no cute
      function yet, 'op', 'setOp', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QSqlRecord = WAIT['QSqlRecord']
      QVariant = WAIT['QVariant']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QSqlRecord, bool)
    def setGenerated(r: QSqlRecord, g: bool) -> None:
      """
      Calls Qt's 'void
      QSqlTableModelPrivate::ModifiedRow::setGenerated(QSqlRecord &r, bool
      g)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html

      Parameters
      ----------

      r : QSqlRecord
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.

      g : bool
        Passed on as it is.
      """
      #  void QSqlTableModelPrivate::ModifiedRow::setGenerated(QSqlRecord &r,
      #      bool g)
      Rituals.callFrom(
          'QtSql',
          'ritual_ZN21QSqlTableModelPrivate11ModifiedRow12setGeneratedER10Q'
          'SqlRecordb',
          CuteMixin._addressOf(r), g,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSqlTableModelPrivate::ModifiedRow'

    #  Qt's '~QSqlTableModelPrivate::ModifiedRow()'. Naming it makes this a
    #  value class: Python owns every C++ QSqlTableModelPrivate::ModifiedRow
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QSqlTableModelPrivate11ModifiedRowD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSqlTableModelPrivate::ModifiedRow, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_rec = Field()
    m_db_values = Field()
    m_submitted = Field()
    m_insert = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_rec.GET
    def _getM_rec(self) -> QSqlRecord:
      """
      Reads Qt's data member 'QSqlRecord
      QSqlTableModelPrivate::ModifiedRow::m_rec' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSqlTableModelPrivate::ModifiedRow. It keeps this object alive while it
      is held.
      """
      #  reads the data member QSqlRecord
      #      QSqlTableModelPrivate::ModifiedRow::m_rec
      address = self.uglySide.call(
          'ritual_get_21QSqlTableModelPrivate11ModifiedRow5m_rec',
      )
      from . import QSqlRecord
      return QSqlRecord._cuteInside(address, self)

    @m_db_values.GET
    def _getM_db_values(self) -> QSqlRecord:
      """
      Reads Qt's data member 'QSqlRecord
      QSqlTableModelPrivate::ModifiedRow::m_db_values' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSqlTableModelPrivate::ModifiedRow. It keeps this object
      alive while it is held.
      """
      #  reads the data member QSqlRecord
      #      QSqlTableModelPrivate::ModifiedRow::m_db_values
      address = self.uglySide.call(
          'ritual_get_21QSqlTableModelPrivate11ModifiedRow11m_db_values',
      )
      from . import QSqlRecord
      return QSqlRecord._cuteInside(address, self)

    @m_submitted.GET
    def _getM_submitted(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSqlTableModelPrivate::ModifiedRow::m_submitted'.
      """
      #  reads the data member bool
      #      QSqlTableModelPrivate::ModifiedRow::m_submitted
      return self.uglySide.call(
          'ritual_get_21QSqlTableModelPrivate11ModifiedRow11m_submitted',
      )

    @m_insert.GET
    def _getM_insert(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSqlTableModelPrivate::ModifiedRow::m_insert'.
      """
      #  reads the data member bool
      #      QSqlTableModelPrivate::ModifiedRow::m_insert
      return self.uglySide.call(
          'ritual_get_21QSqlTableModelPrivate11ModifiedRow8m_insert',
      )

    def rec(self) -> QSqlRecord:
      """
      Calls Qt's 'const QSqlRecord &QSqlTableModelPrivate::ModifiedRow::rec()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html#rec

      Returns
      -------

      QSqlRecord
        A new cute QSqlRecord around the copy Qt gave back. Python owns it.
      """
      #  const QSqlRecord &QSqlTableModelPrivate::ModifiedRow::rec() const
      address = self.uglySide.call(
          'ritual_ZNK21QSqlTableModelPrivate11ModifiedRow3recEv',
      )
      from . import QSqlRecord
      return QSqlRecord._cuteOwning(address)

    def submitted(self) -> bool:
      """
      Calls Qt's 'bool QSqlTableModelPrivate::ModifiedRow::submitted()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html#submitted
      """
      #  bool QSqlTableModelPrivate::ModifiedRow::submitted() const
      return self.uglySide.call(
          'ritual_ZNK21QSqlTableModelPrivate11ModifiedRow9submittedEv',
      )

    def insert(self) -> bool:
      """
      Calls Qt's 'bool QSqlTableModelPrivate::ModifiedRow::insert() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html#insert
      """
      #  bool QSqlTableModelPrivate::ModifiedRow::insert() const
      return self.uglySide.call(
          'ritual_ZNK21QSqlTableModelPrivate11ModifiedRow6insertEv',
      )

    @overload(QSqlRecord)
    def primaryValues(self, pi: QSqlRecord) -> QSqlRecord:
      """
      Calls Qt's 'QSqlRecord
      QSqlTableModelPrivate::ModifiedRow::primaryValues(const QSqlRecord &pi)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html

      Parameters
      ----------

      pi : QSqlRecord
        Passed on as a value: Qt reads the C++ QSqlRecord, which stays
        Python's own.

      Returns
      -------

      QSqlRecord
        A new cute QSqlRecord around the copy Qt gave back. Python owns it.
      """
      #  QSqlRecord QSqlTableModelPrivate::ModifiedRow::primaryValues(const
      #      QSqlRecord &pi) const
      address = self.uglySide.call(
          'ritual_ZNK21QSqlTableModelPrivate11ModifiedRow13primaryValuesERK'
          '10QSqlRecord',
          self._valueOf(pi),
      )
      from . import QSqlRecord
      return QSqlRecord._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_rec.SET
    def _setM_rec(self, value: QSqlRecord) -> None:
      """
      Writes Qt's data member 'QSqlRecord
      QSqlTableModelPrivate::ModifiedRow::m_rec'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSqlRecord
      if not isinstance(value, QSqlRecord):
        raise TypeException('m_rec', value, QSqlRecord)
      #  writes the data member QSqlRecord
      #      QSqlTableModelPrivate::ModifiedRow::m_rec
      self.uglySide.call(
          'ritual_set_21QSqlTableModelPrivate11ModifiedRow5m_rec',
          self._valueOf(value),
      )

    @m_db_values.SET
    def _setM_db_values(self, value: QSqlRecord) -> None:
      """
      Writes Qt's data member 'QSqlRecord
      QSqlTableModelPrivate::ModifiedRow::m_db_values'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSqlRecord
      if not isinstance(value, QSqlRecord):
        raise TypeException('m_db_values', value, QSqlRecord)
      #  writes the data member QSqlRecord
      #      QSqlTableModelPrivate::ModifiedRow::m_db_values
      self.uglySide.call(
          'ritual_set_21QSqlTableModelPrivate11ModifiedRow11m_db_values',
          self._valueOf(value),
      )

    @m_submitted.SET
    def _setM_submitted(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSqlTableModelPrivate::ModifiedRow::m_submitted'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_submitted', value, bool)
      #  writes the data member bool
      #      QSqlTableModelPrivate::ModifiedRow::m_submitted
      self.uglySide.call(
          'ritual_set_21QSqlTableModelPrivate11ModifiedRow11m_submitted',
          value,
      )

    @m_insert.SET
    def _setM_insert(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSqlTableModelPrivate::ModifiedRow::m_insert'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_insert', value, bool)
      #  writes the data member bool
      #      QSqlTableModelPrivate::ModifiedRow::m_insert
      self.uglySide.call(
          'ritual_set_21QSqlTableModelPrivate11ModifiedRow8m_insert', value,
      )

    @overload(int, QVariant)
    def setValue(self, c: int, v: QVariant) -> None:
      """
      Calls Qt's 'void QSqlTableModelPrivate::ModifiedRow::setValue(int c,
      const QVariant &v)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html#setValue

      Parameters
      ----------

      c : int
        Passed on as it is.

      v : QVariant
        Passed on as a value: Qt reads the C++ QVariant, which stays Python's
        own.
      """
      #  void QSqlTableModelPrivate::ModifiedRow::setValue(int c, const
      #      QVariant &v)
      self.uglySide.call(
          'ritual_ZN21QSqlTableModelPrivate11ModifiedRow8setValueEiRK8QVari'
          'ant',
          c, self._valueOf(v),
      )

    def setSubmitted(self) -> None:
      """
      Calls Qt's 'void QSqlTableModelPrivate::ModifiedRow::setSubmitted()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html
      """
      #  void QSqlTableModelPrivate::ModifiedRow::setSubmitted()
      self.uglySide.call(
          'ritual_ZN21QSqlTableModelPrivate11ModifiedRow12setSubmittedEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ModifiedRow:
      """
      Gives a new QSqlTableModelPrivate::ModifiedRow made by Qt's copy
      constructor: a C++ QSqlTableModelPrivate::ModifiedRow of its own, which
      Python owns, holding what this one holds.
      """
      return QSqlTableModelPrivate.ModifiedRow(self)

    def __deepcopy__(self, memo: dict) -> ModifiedRow:
      """As '__copy__': C++ copies a QSqlTableModelPrivate::ModifiedRow whole."""
      return QSqlTableModelPrivate.ModifiedRow(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QSqlTableModelPrivate.ModifiedRow) -> None:
      """
      Notes what was given, for Qt's
      'QSqlTableModelPrivate::ModifiedRow::ModifiedRow(const
      QSqlTableModelPrivate::ModifiedRow &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html

      Parameters
      ----------

      other : QSqlTableModelPrivate.ModifiedRow
        Passed on as a value: Qt reads the C++
        QSqlTableModelPrivate::ModifiedRow, which stays Python's own.
      """
      #  QSqlTableModelPrivate::ModifiedRow::ModifiedRow(const
      #      QSqlTableModelPrivate::ModifiedRow &other)
      self._noteCreation(
          QSqlTableModelPrivate.ModifiedRow, lambda: Rituals.callFrom(
              'QtSql',
              'ritual_ZN21QSqlTableModelPrivate11ModifiedRowC1ERKS0_',
              self._valueOf(other),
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

    def recRef(self) -> Optional[QSqlRecord]:
      """
      Calls Qt's 'QSqlRecord &QSqlTableModelPrivate::ModifiedRow::recRef()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html#recRef

      Returns
      -------

      Optional[QSqlRecord]
        The cute object standing for Qt's own object, which Qt keeps owning.
        None when Qt gave back no object.
      """
      #  QSqlRecord &QSqlTableModelPrivate::ModifiedRow::recRef()
      address = self.uglySide.call(
          'ritual_ZN21QSqlTableModelPrivate11ModifiedRow6recRefEv',
      )
      from . import QSqlRecord
      return QSqlRecord._cuteAt(address)

    @overload(bool, QSqlRecord)
    def refresh(self, exists: bool, newvals: QSqlRecord) -> None:
      """
      Calls Qt's 'void QSqlTableModelPrivate::ModifiedRow::refresh(bool
      exists, const QSqlRecord &newvals)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html#refresh

      Parameters
      ----------

      exists : bool
        Passed on as it is.

      newvals : QSqlRecord
        Passed on as a value: Qt reads the C++ QSqlRecord, which stays
        Python's own.
      """
      #  void QSqlTableModelPrivate::ModifiedRow::refresh(bool exists, const
      #      QSqlRecord &newvals)
      self.uglySide.call(
          'ritual_ZN21QSqlTableModelPrivate11ModifiedRow7refreshEbRK10QSqlR'
          'ecord',
          exists, self._valueOf(newvals),
      )

    def revert(self) -> None:
      """
      Calls Qt's 'void QSqlTableModelPrivate::ModifiedRow::revert()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsqltablemodelprivate-modifiedrow.html#revert
      """
      #  void QSqlTableModelPrivate::ModifiedRow::revert()
      self.uglySide.call(
          'ritual_ZN21QSqlTableModelPrivate11ModifiedRow6revertEv',
      )

    @staticmethod
    def op(*__, **_) -> Never:
      """
      Qt's 'Op QSqlTableModelPrivate::ModifiedRow::op() const': gives the
      enum 'QSqlTableModelPrivate::Op', whose class cannot be named here.
      """
      raise NotImplementedError(
          "'QSqlTableModelPrivate.ModifiedRow.op' has no cute function yet. "
          "Qt's 'Op QSqlTableModelPrivate::ModifiedRow::op() const': gives "
          "the enum 'QSqlTableModelPrivate::Op', whose class cannot be "
          "named here.")

    @staticmethod
    def setOp(*__, **_) -> Never:
      """
      Qt's 'void QSqlTableModelPrivate::ModifiedRow::setOp(Op o)': names the
      enum 'QSqlTableModelPrivate::Op', whose class cannot be named here.
      """
      raise NotImplementedError(
          "'QSqlTableModelPrivate.ModifiedRow.setOp' has no cute function "
          "yet. Qt's 'void QSqlTableModelPrivate::ModifiedRow::setOp(Op "
          "o)': names the enum 'QSqlTableModelPrivate::Op', whose class "
          "cannot be named here.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSqlTableModelPrivate'

  #  A C++ QSqlTableModelPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSqlTableModelPrivate'

  #  The functions Qt calls itself that QSqlTableModelPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'clearCache': (
          ('_ZN21QSqlTableModelPrivate10clearCacheEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'revertCachedRow': (
          ('_ZN21QSqlTableModelPrivate15revertCachedRowEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'nameToIndex': (
          ('_ZNK21QSqlTableModelPrivate11nameToIndexERK7QString',
           ('int', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSqlTableModelPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  db = Field()
  sortColumn = Field()
  sortOrder = Field()
  strategy = Field()
  busyInsertingRows = Field()
  editQuery = Field()
  primaryIndex = Field()
  tableName = Field()
  filter = Field()
  autoColumn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @db.GET
  def _getDb(self) -> QSqlDatabase:
    """
    Reads Qt's data member 'QSqlDatabase QSqlTableModelPrivate::db' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSqlTableModelPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSqlDatabase QSqlTableModelPrivate::db
    address = self.uglySide.call('ritual_get_21QSqlTableModelPrivate2db')
    from . import QSqlDatabase
    return QSqlDatabase._cuteInside(address, self)

  @sortColumn.GET
  def _getSortColumn(self) -> int:
    """
    Reads Qt's data member 'int QSqlTableModelPrivate::sortColumn'.
    """
    #  reads the data member int QSqlTableModelPrivate::sortColumn
    return self.uglySide.call(
        'ritual_get_21QSqlTableModelPrivate10sortColumn',
    )

  @sortOrder.GET
  def _getSortOrder(self) -> Qt.SortOrder:
    """
    Reads Qt's data member 'Qt::SortOrder QSqlTableModelPrivate::sortOrder'.
    """
    #  reads the data member Qt::SortOrder QSqlTableModelPrivate::sortOrder
    return Qt.SortOrder(self.uglySide.call(
        'ritual_get_21QSqlTableModelPrivate9sortOrder',
    ))

  @strategy.GET
  def _getStrategy(self) -> QSqlTableModel.EditStrategy:
    """
    Reads Qt's data member 'QSqlTableModel::EditStrategy
    QSqlTableModelPrivate::strategy'.
    """
    #  reads the data member QSqlTableModel::EditStrategy
    #      QSqlTableModelPrivate::strategy
    return QSqlTableModel.EditStrategy(self.uglySide.call(
        'ritual_get_21QSqlTableModelPrivate8strategy',
    ))

  @busyInsertingRows.GET
  def _getBusyInsertingRows(self) -> bool:
    """
    Reads Qt's data member 'bool QSqlTableModelPrivate::busyInsertingRows'.
    """
    #  reads the data member bool QSqlTableModelPrivate::busyInsertingRows
    return self.uglySide.call(
        'ritual_get_21QSqlTableModelPrivate17busyInsertingRows',
    )

  @editQuery.GET
  def _getEditQuery(self) -> QSqlQuery:
    """
    Reads Qt's data member 'QSqlQuery QSqlTableModelPrivate::editQuery' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSqlTableModelPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSqlQuery QSqlTableModelPrivate::editQuery
    address = self.uglySide.call(
        'ritual_get_21QSqlTableModelPrivate9editQuery',
    )
    from . import QSqlQuery
    return QSqlQuery._cuteInside(address, self)

  @primaryIndex.GET
  def _getPrimaryIndex(self) -> QSqlIndex:
    """
    Reads Qt's data member 'QSqlIndex QSqlTableModelPrivate::primaryIndex' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSqlTableModelPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSqlIndex QSqlTableModelPrivate::primaryIndex
    address = self.uglySide.call(
        'ritual_get_21QSqlTableModelPrivate12primaryIndex',
    )
    from . import QSqlIndex
    return QSqlIndex._cuteInside(address, self)

  @tableName.GET
  def _getTableName(self) -> str:
    """
    Reads Qt's data member 'QString QSqlTableModelPrivate::tableName'.
    """
    #  reads the data member QString QSqlTableModelPrivate::tableName
    return self.uglySide.call('ritual_get_21QSqlTableModelPrivate9tableName')

  @filter.GET
  def _getFilter(self) -> str:
    """
    Reads Qt's data member 'QString QSqlTableModelPrivate::filter'.
    """
    #  reads the data member QString QSqlTableModelPrivate::filter
    return self.uglySide.call('ritual_get_21QSqlTableModelPrivate6filter')

  @autoColumn.GET
  def _getAutoColumn(self) -> str:
    """
    Reads Qt's data member 'QString QSqlTableModelPrivate::autoColumn'.
    """
    #  reads the data member QString QSqlTableModelPrivate::autoColumn
    return self.uglySide.call(
        'ritual_get_21QSqlTableModelPrivate10autoColumn',
    )

  @overload(QList[QVariant])
  def record(self, values: QList[QVariant]) -> QSqlRecord:
    """
    Calls Qt's 'QSqlRecord QSqlTableModelPrivate::record(const
    QList<QVariant> &values) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsqltablemodelprivate.html#record

    Parameters
    ----------

    values : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QSqlRecord
      A new cute QSqlRecord around the copy Qt gave back. Python owns it.
    """
    #  QSqlRecord QSqlTableModelPrivate::record(const QList<QVariant>
    #      &values) const
    address = self.uglySide.call(
        'ritual_ZNK21QSqlTableModelPrivate6recordERK5QListI8QVariantE',
        self._valueOf(values),
    )
    from . import QSqlRecord
    return QSqlRecord._cuteOwning(address)

  @overload(str)
  def nameToIndex(self, name: str) -> int:
    """
    Calls Qt's 'int QSqlTableModelPrivate::nameToIndex(const QString &name)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqltablemodelprivate.html#nameToIndex

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QSqlTableModelPrivate::nameToIndex(const QString &name) const
    ritual = 'ritual_ZNK21QSqlTableModelPrivate11nameToIndexERK7QString'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QSqlTableModelPrivate11nameToIndexERK7QString')
    return self.uglySide.call(ritual, name)

  @overload(str)
  def strippedFieldName(self, name: str) -> str:
    """
    Calls Qt's 'QString QSqlTableModelPrivate::strippedFieldName(const
    QString &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqltablemodelprivate.html#strippedFieldName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSqlTableModelPrivate::strippedFieldName(const QString &name)
    #      const
    return self.uglySide.call(
        'ritual_ZNK21QSqlTableModelPrivate17strippedFieldNameERK7QString',
        name,
    )

  @overload()
  @overload(int)
  def insertCount(self, maxRow: int = -1) -> int:
    """
    Calls Qt's 'int QSqlTableModelPrivate::insertCount(int maxRow) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqltablemodelprivate.html#insertCount

    Parameters
    ----------

    maxRow : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QSqlTableModelPrivate::insertCount(int maxRow) const
    return self.uglySide.call(
        'ritual_ZNK21QSqlTableModelPrivate11insertCountEi', maxRow,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @db.SET
  def _setDb(self, value: QSqlDatabase) -> None:
    """
    Writes Qt's data member 'QSqlDatabase QSqlTableModelPrivate::db'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlDatabase
    if not isinstance(value, QSqlDatabase):
      raise TypeException('db', value, QSqlDatabase)
    #  writes the data member QSqlDatabase QSqlTableModelPrivate::db
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate2db', self._valueOf(value),
    )

  @sortColumn.SET
  def _setSortColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSqlTableModelPrivate::sortColumn'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sortColumn', value, int)
    #  writes the data member int QSqlTableModelPrivate::sortColumn
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate10sortColumn', value,
    )

  @sortOrder.SET
  def _setSortOrder(self, value: Qt.SortOrder) -> None:
    """
    Writes Qt's data member 'Qt::SortOrder QSqlTableModelPrivate::sortOrder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.SortOrder):
      raise TypeException('sortOrder', value, Qt.SortOrder)
    #  writes the data member Qt::SortOrder QSqlTableModelPrivate::sortOrder
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate9sortOrder', value.value,
    )

  @strategy.SET
  def _setStrategy(self, value: QSqlTableModel.EditStrategy) -> None:
    """
    Writes Qt's data member 'QSqlTableModel::EditStrategy
    QSqlTableModelPrivate::strategy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSqlTableModel.EditStrategy):
      raise TypeException('strategy', value, QSqlTableModel.EditStrategy)
    #  writes the data member QSqlTableModel::EditStrategy
    #      QSqlTableModelPrivate::strategy
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate8strategy', value.value,
    )

  @busyInsertingRows.SET
  def _setBusyInsertingRows(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSqlTableModelPrivate::busyInsertingRows'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('busyInsertingRows', value, bool)
    #  writes the data member bool QSqlTableModelPrivate::busyInsertingRows
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate17busyInsertingRows', value,
    )

  @editQuery.SET
  def _setEditQuery(self, value: QSqlQuery) -> None:
    """
    Writes Qt's data member 'QSqlQuery QSqlTableModelPrivate::editQuery'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlQuery
    if not isinstance(value, QSqlQuery):
      raise TypeException('editQuery', value, QSqlQuery)
    #  writes the data member QSqlQuery QSqlTableModelPrivate::editQuery
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate9editQuery', self._valueOf(value),
    )

  @primaryIndex.SET
  def _setPrimaryIndex(self, value: QSqlIndex) -> None:
    """
    Writes Qt's data member 'QSqlIndex QSqlTableModelPrivate::primaryIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSqlIndex
    if not isinstance(value, QSqlIndex):
      raise TypeException('primaryIndex', value, QSqlIndex)
    #  writes the data member QSqlIndex QSqlTableModelPrivate::primaryIndex
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate12primaryIndex',
        self._valueOf(value),
    )

  @tableName.SET
  def _setTableName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlTableModelPrivate::tableName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tableName', value, str)
    #  writes the data member QString QSqlTableModelPrivate::tableName
    self.uglySide.call('ritual_set_21QSqlTableModelPrivate9tableName', value)

  @filter.SET
  def _setFilter(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlTableModelPrivate::filter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('filter', value, str)
    #  writes the data member QString QSqlTableModelPrivate::filter
    self.uglySide.call('ritual_set_21QSqlTableModelPrivate6filter', value)

  @autoColumn.SET
  def _setAutoColumn(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSqlTableModelPrivate::autoColumn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('autoColumn', value, str)
    #  writes the data member QString QSqlTableModelPrivate::autoColumn
    self.uglySide.call(
        'ritual_set_21QSqlTableModelPrivate10autoColumn', value,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSqlTableModelPrivate::QSqlTableModelPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqltablemodelprivate.html#QSqlTableModelPrivate
    """
    #  QSqlTableModelPrivate::QSqlTableModelPrivate()
    self._noteCreation(QSqlTableModelPrivate, lambda: Rituals.callFrom(
        'QtSql', 'ritual_ZN21QSqlTableModelPrivateC1Ev',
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

  def q_func(self) -> Optional[QSqlTableModel]:
    """
    Calls Qt's 'QSqlTableModel *QSqlTableModelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqltablemodelprivate.html#q_func

    Returns
    -------

    Optional[QSqlTableModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSqlTableModel *QSqlTableModelPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QSqlTableModelPrivate6q_funcEv')
    return QSqlTableModel._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void QSqlTableModelPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qsqltablemodelprivate.html#clear
    """
    #  void QSqlTableModelPrivate::clear()
    self.uglySide.call('ritual_ZN21QSqlTableModelPrivate5clearEv')

  def clearCache(self) -> None:
    """
    Calls Qt's 'void QSqlTableModelPrivate::clearCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqltablemodelprivate.html#clearCache
    """
    #  void QSqlTableModelPrivate::clearCache()
    ritual = 'ritual_ZN21QSqlTableModelPrivate10clearCacheEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSqlTableModelPrivate10clearCacheEv'
    self.uglySide.call(ritual)

  @overload(str, bool, QSqlRecord, QSqlRecord)
  def exec(
      self,
      stmt: str,
      prepStatement: bool,
      rec: QSqlRecord,
      whereValues: QSqlRecord,
  ) -> bool:
    """
    Calls Qt's 'bool QSqlTableModelPrivate::exec(const QString &stmt, bool
    prepStatement, const QSqlRecord &rec, const QSqlRecord &whereValues)'.

    Qt's own words: https://doc.qt.io/qt-6/qsqltablemodelprivate.html#exec

    Parameters
    ----------

    stmt : str
      Passed on as it is: a QString is made of it for the call.

    prepStatement : bool
      Passed on as it is.

    rec : QSqlRecord
      Passed on as a value: Qt reads the C++ QSqlRecord, which stays Python's
      own.

    whereValues : QSqlRecord
      Passed on as a value: Qt reads the C++ QSqlRecord, which stays Python's
      own.
    """
    #  bool QSqlTableModelPrivate::exec(const QString &stmt, bool
    #      prepStatement, const QSqlRecord &rec, const QSqlRecord
    #      &whereValues)
    return self.uglySide.call(
        'ritual_ZN21QSqlTableModelPrivate4execERK7QStringbRK10QSqlRecordS5_',
        stmt, prepStatement, self._valueOf(rec), self._valueOf(whereValues),
    )

  @overload(int)
  def revertCachedRow(self, row: int) -> None:
    """
    Calls Qt's 'void QSqlTableModelPrivate::revertCachedRow(int row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqltablemodelprivate.html#revertCachedRow

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  void QSqlTableModelPrivate::revertCachedRow(int row)
    ritual = 'ritual_ZN21QSqlTableModelPrivate15revertCachedRowEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSqlTableModelPrivate15revertCachedRowEi'
    self.uglySide.call(ritual, row)

  def initRecordAndPrimaryIndex(self) -> None:
    """
    Calls Qt's 'void QSqlTableModelPrivate::initRecordAndPrimaryIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsqltablemodelprivate.html
    """
    #  void QSqlTableModelPrivate::initRecordAndPrimaryIndex()
    self.uglySide.call(
        'ritual_ZN21QSqlTableModelPrivate25initRecordAndPrimaryIndexEv',
    )
