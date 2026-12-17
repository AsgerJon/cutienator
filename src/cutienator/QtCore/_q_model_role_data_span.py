"""
QModelRoleDataSpan binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost, save
#  'dataForRole', written by hand on 2026-12-07, and '__getitem__',
#  '__iter__', '__len__', written by hand on 2026-12-17, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Optional

  from . import QModelRoleData, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelRoleData = WAIT['QModelRoleData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QModelRoleDataSpan(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QModelRoleDataSpan: a plain Python object standing in
  front of one C++ QModelRoleDataSpan.

  C++ hands a QModelRoleDataSpan around as a copy, so every C++
  QModelRoleDataSpan behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QModelRoleDataSpan that has a ritual and that Python
  can call so far, 7 names in all: 'size', 'length', 'data', 'begin', 'end',
  '__getitem__', 'dataForRole'. It can be made from Python, in 4 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QModelRoleDataSpan::~QModelRoleDataSpan()': the destructor: Python
    removes its C++ QModelRoleDataSpan by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 13 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QModelRoleDataSpan is created at the first use, not by
    'QModelRoleDataSpan(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QModelRoleDataSpan back gives a copy the ritual made
    for Python, in a new cute QModelRoleDataSpan.
  - 'dataForRole' takes a member of 'Qt.ItemDataRole', as
    'Qt.ToolTipRole', where Qt declares an 'int', as C++ does, and a plain
    number for a role of a program's own, as 'Qt.UserRole + 1'. A role no
    QModelRoleData of the span has is refused with 'KeyError', where Qt
    would read past the end of the span, and a number beyond an 'int' of
    C++ with 'OverflowError'. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModelRoleDataSpan'

  #  What C++ makes a QModelRoleDataSpan of, unasked, where a
  #  QModelRoleDataSpan is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QModelRoleDataSpan is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QModelRoleData',)

  #  Qt's '~QModelRoleDataSpan()'. Naming it makes this a value class: Python
  #  owns every C++ QModelRoleDataSpan behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QModelRoleDataSpanD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QModelRoleDataSpan::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledataspan.html#size
    """
    #  qsizetype QModelRoleDataSpan::size() const
    return self.uglySide.call('ritual_ZNK18QModelRoleDataSpan4sizeEv')

  def length(self) -> int:
    """
    Calls Qt's 'qsizetype QModelRoleDataSpan::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledataspan.html#length
    """
    #  qsizetype QModelRoleDataSpan::length() const
    return self.uglySide.call('ritual_ZNK18QModelRoleDataSpan6lengthEv')

  def data(self) -> Optional[QModelRoleData]:
    """
    Calls Qt's 'QModelRoleData *QModelRoleDataSpan::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledataspan.html#data

    Returns
    -------

    Optional[QModelRoleData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModelRoleData *QModelRoleDataSpan::data() const
    address = self.uglySide.call('ritual_ZNK18QModelRoleDataSpan4dataEv')
    from . import QModelRoleData
    return QModelRoleData._cuteAt(address)

  def begin(self) -> Optional[QModelRoleData]:
    """
    Calls Qt's 'QModelRoleData *QModelRoleDataSpan::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledataspan.html#begin

    Returns
    -------

    Optional[QModelRoleData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModelRoleData *QModelRoleDataSpan::begin() const
    address = self.uglySide.call('ritual_ZNK18QModelRoleDataSpan5beginEv')
    from . import QModelRoleData
    return QModelRoleData._cuteAt(address)

  def end(self) -> Optional[QModelRoleData]:
    """
    Calls Qt's 'QModelRoleData *QModelRoleDataSpan::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledataspan.html#end

    Returns
    -------

    Optional[QModelRoleData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModelRoleData *QModelRoleDataSpan::end() const
    address = self.uglySide.call('ritual_ZNK18QModelRoleDataSpan3endEv')
    from . import QModelRoleData
    return QModelRoleData._cuteAt(address)

  @overload(CuteNum)
  def dataForRole(self, role: CuteNum) -> Optional[QVariant]:
    """
    Calls Qt's 'QVariant *QModelRoleDataSpan::dataForRole(int role) const'
    with a role Qt names, as 'span.dataForRole(Qt.ToolTipRole)'. Written
    by hand on 2026-12-07: Qt declares an 'int' where its callers pass a
    member of 'Qt::ItemDataRole', and C++ makes the number of the member
    unasked, as it makes one of a member of any enum Qt declares without
    'class'. This form takes a member of any enum, as the 'int' forms of
    cute functions do: the signature names every enum, as the file
    brings in no 'Qt' of its own.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodelroledataspan.html#dataForRole

    Parameters
    ----------

    role : CuteNum
      A member of 'Qt.ItemDataRole', as 'Qt.ToolTipRole'. Passed on as its
      number.

    Returns
    -------

    Optional[QVariant]
      The cute object standing for the data of the QModelRoleData of the
      role in the span, which the span keeps owning.

    Raises
    ------

    KeyError
      No QModelRoleData of the span has the role. Qt asserts that one
      has, and reads past the end of the span where none has.
    """
    return self.dataForRole(role.value)

  @overload(int)
  def dataForRole(self, role: int) -> Optional[QVariant]:
    """
    Calls Qt's 'QVariant *QModelRoleDataSpan::dataForRole(int role) const'
    with a role given by its number, as a role of a program's own,
    'Qt.UserRole + 1'. Written by hand on 2026-12-07: a role no
    QModelRoleData of the span has is refused before C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodelroledataspan.html#dataForRole

    Parameters
    ----------

    role : int
      Passed on as it is.

    Returns
    -------

    Optional[QVariant]
      The cute object standing for the data of the QModelRoleData of the
      role in the span, which the span keeps owning.

    Raises
    ------

    KeyError
      No QModelRoleData of the span has the role. Qt asserts that one
      has, and reads past the end of the span where none has.

    OverflowError
      'role' is beyond what an 'int' of C++ holds.
    """
    if not -2 ** 31 <= role < 2 ** 31:
      infoSpec = """A role is an 'int' of C++, from %d to %d, but received
      %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, role)
      raise OverflowError(' '.join(info.split()))
    if all(self[at].role() != role for at in range(self.size())):
      infoSpec = """No QModelRoleData of the span has the role %d: Qt's
      'dataForRole' takes only a role the span has."""
      raise KeyError(' '.join((infoSpec % role).split()))
    #  QVariant *QModelRoleDataSpan::dataForRole(int role) const
    address = self.uglySide.call(
        'ritual_ZNK18QModelRoleDataSpan11dataForRoleEi', role,
    )
    from . import QVariant
    return QVariant._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QModelRoleDataSpan:
    """
    Gives a new QModelRoleDataSpan made by Qt's copy constructor: a C++
    QModelRoleDataSpan of its own, which Python owns, holding what this one
    holds.
    """
    return QModelRoleDataSpan(self)

  def __deepcopy__(self, memo: dict) -> QModelRoleDataSpan:
    """As '__copy__': C++ copies a QModelRoleDataSpan whole."""
    return QModelRoleDataSpan(self)

  @overload(int)
  def __getitem__(self, index: int) -> Optional[QModelRoleData]:
    """
    Calls Qt's 'QModelRoleData &QModelRoleDataSpan::operator[](qsizetype
    index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelroledataspan.html#operator[]

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QModelRoleData]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own. A
      negative one is counted from the end, as in a list of Python.
    """
    #  QModelRoleData &QModelRoleDataSpan::operator[](qsizetype index) const
    index = self._placeFromEnd(index, self.size())
    address = self.uglySide.call('ritual_ZNK18QModelRoleDataSpanixEx', index)
    from . import QModelRoleData
    return QModelRoleData._cuteAt(address)

  def __iter__(self) -> Iterator[QModelRoleData]:
    """Gives each QModelRoleData, from the first to the last. Written by
    hand: Python asks '[]' for 0, 1, 2 and on where there is no '__iter__',
    and C++ never says that there are no more."""
    for index in range(self.size()):
      yield self[index]

  def __len__(self) -> int:
    """Gives how many it spans, as 'size()'. Written by hand."""
    return self.size()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QModelRoleDataSpan::QModelRoleDataSpan()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodelroledataspan.html#QModelRoleDataSpan
    """
    #  QModelRoleDataSpan::QModelRoleDataSpan()
    self._noteCreation(QModelRoleDataSpan, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QModelRoleDataSpanC1Ev',
    ))

  @overload(QModelRoleData)
  def __init__(self, modelRoleData: QModelRoleData) -> None:
    """
    Calls Qt's 'QModelRoleDataSpan::QModelRoleDataSpan(QModelRoleData
    &modelRoleData)' at once, as C++ does: Qt reads what it is handed as it
    is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodelroledataspan.html#QModelRoleDataSpan

    Parameters
    ----------

    modelRoleData : QModelRoleData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QModelRoleDataSpan::QModelRoleDataSpan(QModelRoleData &modelRoleData)
    self._noteCreation(QModelRoleDataSpan, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QModelRoleDataSpanC1ER14QModelRoleData',
        self._addressOf(modelRoleData),
    ))
    self._getUglySide()

  @overload(QModelRoleData, int)
  @overload(NoneType, int)
  def __init__(
      self,
      modelRoleData: Optional[QModelRoleData],
      len: int,
  ) -> None:
    """
    Calls Qt's 'QModelRoleDataSpan::QModelRoleDataSpan(QModelRoleData
    *modelRoleData, qsizetype len)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodelroledataspan.html#QModelRoleDataSpan

    Parameters
    ----------

    modelRoleData : Optional[QModelRoleData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.
    """
    #  QModelRoleDataSpan::QModelRoleDataSpan(QModelRoleData *modelRoleData,
    #      qsizetype len)
    self._noteCreation(QModelRoleDataSpan, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QModelRoleDataSpanC1EP14QModelRoleDatax',
        self._addressOf(modelRoleData), len,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QModelRoleDataSpan) -> None:
    """
    Calls Qt's 'QModelRoleDataSpan::QModelRoleDataSpan(const
    QModelRoleDataSpan &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodelroledataspan.html#QModelRoleDataSpan

    Parameters
    ----------

    other : QModelRoleDataSpan
      Passed on as a value: Qt reads the C++ QModelRoleDataSpan, which stays
      Python's own.
    """
    #  QModelRoleDataSpan::QModelRoleDataSpan(const QModelRoleDataSpan
    #      &other)
    self._noteCreation(QModelRoleDataSpan, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QModelRoleDataSpanC1ERKS_',
        self._valueOf(other),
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
