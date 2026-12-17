"""
QRangeModelDetails::ConnectionStorage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost, save
#  '_getContext', '_getConnections', '_setContext', '_setConnections',
#  written by hand on 2026-12-17 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals
from .. import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ConnectionStorage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRangeModelDetails::ConnectionStorage: a plain Python
  object standing in front of one C++ QRangeModelDetails::ConnectionStorage.

  C++ hands a QRangeModelDetails::ConnectionStorage around as a copy, so
  every C++ QRangeModelDetails::ConnectionStorage behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QRangeModelDetails::ConnectionStorage yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRangeModelDetails::ConnectionStorage that Python can read are attributes,
  2 in all: 'context', 'connections'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRangeModelDetails::ConnectionStorage::~ConnectionStorage()': the
    destructor: Python removes its C++ QRangeModelDetails::ConnectionStorage
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRangeModelDetails::ConnectionStorage is created by
    'QRangeModelDetails::ConnectionStorage(...)' at once where it is handed a
    cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRangeModelDetails::ConnectionStorage back gives a
    copy the ritual made for Python, in a new cute
    QRangeModelDetails::ConnectionStorage.
  """

  #  The classes Qt writes inside QRangeModelDetails::ConnectionStorage, each
  #  a class in here as in C++.

  class Connection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRangeModelDetails::ConnectionStorage::Connection:
    a plain Python object standing in front of one C++
    QRangeModelDetails::ConnectionStorage::Connection.

    C++ hands a QRangeModelDetails::ConnectionStorage::Connection around as a
    copy, so every C++ QRangeModelDetails::ConnectionStorage::Connection
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QRangeModelDetails::ConnectionStorage::Connection
    that has a ritual and that Python can call so far, 1 name in all:
    '__eq__'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QRangeModelDetails::ConnectionStorage::Connection that
    Python can read are attributes, 2 in all: 'sender', 'role'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QRangeModelDetails::ConnectionStorage::Connection::~Connection()': the
      destructor: Python removes its C++
      QRangeModelDetails::ConnectionStorage::Connection by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QRangeModelDetails::ConnectionStorage::Connection is created by
      'QRangeModelDetails::ConnectionStorage::Connection(...)' at once where
      it is handed a cute object, a list, a map or memory, which Qt reads as
      it is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRangeModelDetails::ConnectionStorage::Connection
      back gives a copy the ritual made for Python, in a new cute
      QRangeModelDetails::ConnectionStorage::Connection.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRangeModelDetails::ConnectionStorage::Connection'

    #  Qt's '~QRangeModelDetails::ConnectionStorage::Connection()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QRangeModelDetails::ConnectionStorage::Connection behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN18QRangeModelDetails17ConnectionStorage10ConnectionD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QRangeModelDetails::ConnectionStorage::Connection, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    sender = Field()
    role = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sender.GET
    def _getSender(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'const QObject *
      QRangeModelDetails::ConnectionStorage::Connection::sender'.
      """
      #  reads the data member const QObject *
      #      QRangeModelDetails::ConnectionStorage::Connection::sender
      address = self.uglySide.call(
          'ritual_get_18QRangeModelDetails17ConnectionStorage10Connection6s'
          'ender',
      )
      from .. import QObject
      return QObject._cuteAt(address)

    @role.GET
    def _getRole(self) -> int:
      """
      Reads Qt's data member 'int
      QRangeModelDetails::ConnectionStorage::Connection::role'.
      """
      #  reads the data member int
      #      QRangeModelDetails::ConnectionStorage::Connection::role
      return self.uglySide.call(
          'ritual_get_18QRangeModelDetails17ConnectionStorage10Connection4r'
          'ole',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sender.SET
    def _setSender(self, value: QObject) -> None:
      """
      Writes Qt's data member 'const QObject *
      QRangeModelDetails::ConnectionStorage::Connection::sender'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from .. import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('sender', value, QObject, NoneType)
      #  writes the data member const QObject *
      #      QRangeModelDetails::ConnectionStorage::Connection::sender
      self.uglySide.call(
          'ritual_set_18QRangeModelDetails17ConnectionStorage10Connection6s'
          'ender',
          self._addressOf(value),
      )

    @role.SET
    def _setRole(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRangeModelDetails::ConnectionStorage::Connection::role'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('role', value, int)
      #  writes the data member int
      #      QRangeModelDetails::ConnectionStorage::Connection::role
      self.uglySide.call(
          'ritual_set_18QRangeModelDetails17ConnectionStorage10Connection4r'
          'ole',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Connection:
      """
      Gives a new QRangeModelDetails::ConnectionStorage::Connection made by
      Qt's copy constructor: a C++
      QRangeModelDetails::ConnectionStorage::Connection of its own, which
      Python owns, holding what this one holds.
      """
      return ConnectionStorage.Connection(self)

    def __deepcopy__(self, memo: dict) -> Connection:
      """As '__copy__': C++ copies a QRangeModelDetails::ConnectionStorage::Connection whole."""
      return ConnectionStorage.Connection(self)

    @overload(THIS)
    def __eq__(self, rhs: ConnectionStorage.Connection) -> bool:
      """
      Calls Qt's 'bool operator==(const Connection &lhs, const Connection
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrangemodeldetails-connectionstorage-connection.html

      Parameters
      ----------

      rhs : ConnectionStorage.Connection
        Passed on as a value: Qt reads the C++
        QRangeModelDetails::ConnectionStorage::Connection, which stays
        Python's own.
      """
      #  bool operator==(const Connection &lhs, const Connection &rhs)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZN18QRangeModelDetailseqERKNS_17ConnectionStorage10Connec'
          'tionES3_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRangeModelDetails::ConnectionStorage::Connection::Connection()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrangemodeldetails-connectionstorage-connection.html
      """
      #  QRangeModelDetails::ConnectionStorage::Connection::Connection()
      self._noteCreation(
          ConnectionStorage.Connection, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN18QRangeModelDetails17ConnectionStorage10Connection'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: ConnectionStorage.Connection) -> None:
      """
      Calls Qt's
      'QRangeModelDetails::ConnectionStorage::Connection::Connection(const
      QRangeModelDetails::ConnectionStorage::Connection &other)' at once, as
      C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qrangemodeldetails-connectionstorage-connection.html

      Parameters
      ----------

      other : ConnectionStorage.Connection
        Passed on as a value: Qt reads the C++
        QRangeModelDetails::ConnectionStorage::Connection, which stays
        Python's own.
      """
      #  QRangeModelDetails::ConnectionStorage::Connection::Connection(const
      #      QRangeModelDetails::ConnectionStorage::Connection &other)
      self._noteCreation(
          ConnectionStorage.Connection, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN18QRangeModelDetails17ConnectionStorage10Connection'
              'C1ERKS1_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  #  Qt's 'QSet<QRangeModelDetails::ConnectionStorage::Connection>': the set
  #  of QRangeModelDetails::ConnectionStorage::Connection, which
  #  'QSet[Connection]' gives. It is made here, so that there is one as soon
  #  as there can be a QRangeModelDetails::ConnectionStorage::Connection.
  QSet.createSpecialization(
      Connection, 'value',
      make='ritual_qset_make_QRangeModelDetails__ConnectionStorage__Connection',
      add='ritual_qset_add_QRangeModelDetails__ConnectionStorage__Connection',
      size='ritual_qset_size_QRangeModelDetails__ConnectionStorage__Connection',
      at='ritual_qset_at_QRangeModelDetails__ConnectionStorage__Connection',
      drop='ritual_qset_drop_QRangeModelDetails__ConnectionStorage__Connection',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRangeModelDetails::ConnectionStorage'

  #  Qt's '~QRangeModelDetails::ConnectionStorage()'. Naming it makes this a
  #  value class: Python owns every C++ QRangeModelDetails::ConnectionStorage
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18QRangeModelDetails17ConnectionStorageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRangeModelDetails::ConnectionStorage, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  context = Field()
  connections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.GET
  def _getContext(self) -> Optional[QRangeModelDetails.AutoConnectContext]:
    """
    Reads Qt's data member 'QRangeModelDetails::AutoConnectContext *
    QRangeModelDetails::ConnectionStorage::context'.
    """
    #  reads the data member AutoConnectContext *
    #      QRangeModelDetails::ConnectionStorage::context
    address = self.uglySide.call(
        'ritual_get_18QRangeModelDetails17ConnectionStorage7context',
    )
    from . import AutoConnectContext
    return AutoConnectContext._cuteAt(address)

  @connections.GET
  def _getConnections(self) -> QSet[Connection]:
    """
    Reads Qt's data member
    'QSet<QRangeModelDetails::ConnectionStorage::Connection>
    QRangeModelDetails::ConnectionStorage::connections' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRangeModelDetails::ConnectionStorage. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSet<Connection>
    #      QRangeModelDetails::ConnectionStorage::connections
    address = self.uglySide.call(
        'ritual_get_18QRangeModelDetails17ConnectionStorage11connections',
    )
    return QSet[ConnectionStorage.Connection]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.SET
  def _setContext(
      self,
      value: QRangeModelDetails.AutoConnectContext,
  ) -> None:
    """
    Writes Qt's data member 'QRangeModelDetails::AutoConnectContext *
    QRangeModelDetails::ConnectionStorage::context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import AutoConnectContext
    if not isinstance(value, (AutoConnectContext, NoneType)):
      raise TypeException('context', value, AutoConnectContext, NoneType)
    #  writes the data member AutoConnectContext *
    #      QRangeModelDetails::ConnectionStorage::context
    self.uglySide.call(
        'ritual_set_18QRangeModelDetails17ConnectionStorage7context',
        self._addressOf(value),
    )

  @connections.SET
  def _setConnections(self, value: QSet[Connection]) -> None:
    """
    Writes Qt's data member
    'QSet<QRangeModelDetails::ConnectionStorage::Connection>
    QRangeModelDetails::ConnectionStorage::connections'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    connections = QSet[ConnectionStorage.Connection]
    if isinstance(value, (list, tuple)):
      value = connections(value)
    if not isinstance(value, connections):
      raise TypeException('connections', value, connections)
    #  writes the data member QSet<Connection>
    #      QRangeModelDetails::ConnectionStorage::connections
    self.uglySide.call(
        'ritual_set_18QRangeModelDetails17ConnectionStorage11connections',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ConnectionStorage:
    """
    Gives a new QRangeModelDetails::ConnectionStorage made by Qt's copy
    constructor: a C++ QRangeModelDetails::ConnectionStorage of its own,
    which Python owns, holding what this one holds.
    """
    return ConnectionStorage(self)

  def __deepcopy__(self, memo: dict) -> ConnectionStorage:
    """As '__copy__': C++ copies a QRangeModelDetails::ConnectionStorage whole."""
    return ConnectionStorage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRangeModelDetails::ConnectionStorage::ConnectionStorage()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodeldetails-connectionstorage.html
    """
    #  QRangeModelDetails::ConnectionStorage::ConnectionStorage()
    self._noteCreation(ConnectionStorage, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRangeModelDetails17ConnectionStorageC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ConnectionStorage) -> None:
    """
    Calls Qt's
    'QRangeModelDetails::ConnectionStorage::ConnectionStorage(const
    QRangeModelDetails::ConnectionStorage &other)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodeldetails-connectionstorage.html

    Parameters
    ----------

    other : ConnectionStorage
      Passed on as a value: Qt reads the C++
      QRangeModelDetails::ConnectionStorage, which stays Python's own.
    """
    #  QRangeModelDetails::ConnectionStorage::ConnectionStorage(const
    #      QRangeModelDetails::ConnectionStorage &other)
    self._noteCreation(ConnectionStorage, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRangeModelDetails17ConnectionStorageC1ERKS0_',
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
