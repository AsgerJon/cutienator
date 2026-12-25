"""
QMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost, save
#  'staticMetaObject', written by hand on 2026-12-06, 'invokeMethod' (its
#  forms taking a function; the others as ClassGenerator wrote them), written
#  by hand on 2026-12-08, and '__cast_as__', 'Connection.__bool__',
#  'Connection.__doc__', 'SuperData.__doc__', written by hand on 2026-12-07,
#  and 'SuperData.link', written by hand on 2026-12-12, and 'connect',
#  'disconnect', 'disconnectOne', 'connectSlotsByName', 'activate',
#  'metacall', written by hand on 2026-12-16, and 'invokeMethod',
#  'newInstance', written by hand on 2026-12-17, and '__holds_no_class__',
#  '__init__', '_getUglySide', written by hand on 2026-12-22, and
#  'staticMetaObject', '_keptForGood', '__kept_for_good__', written by hand
#  on 2026-12-22, and 'connectSlotsByName', 'staticMetaObject', written by
#  hand on 2026-12-23, and 'SuperData.__init__', written by hand on
#  2026-12-23, and 'connect', 'disconnect', 'disconnectOne', written by hand
#  on 2026-12-24, and 'invokeMethod', 'checkConnectArgs', written by hand on
#  2026-12-25, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from types import ModuleType
from typing import TYPE_CHECKING

from worktoy.core.sentinels import ARGS, THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QList, QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

  from . import QByteArray, QGenericArgument, QGenericReturnArgument
  from . import QMetaClassInfo, QMetaEnum, QMetaMethod, QMetaProperty
  from . import QMetaType, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGenericArgument = WAIT['QGenericArgument']
  QGenericReturnArgument = WAIT['QGenericReturnArgument']
  QMetaMethod = WAIT['QMetaMethod']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaObject: a plain Python object standing in front
  of one C++ QMetaObject.

  C++ hands a QMetaObject around as a copy, so every C++ QMetaObject behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaObject that has a ritual and that Python can
  call so far, 40 names in all: 'className', 'superClass', 'inherits',
  'cast', 'tr', 'metaType', 'methodOffset', 'enumeratorOffset',
  'propertyOffset', 'classInfoOffset', 'constructorCount', 'methodCount',
  'enumeratorCount', 'propertyCount', 'classInfoCount', 'indexOfConstructor',
  'indexOfMethod', 'indexOfSignal', 'indexOfSlot', 'indexOfEnumerator',
  'indexOfProperty', 'indexOfClassInfo', 'constructor', 'method',
  'enumerator', 'property', 'classInfo', 'userProperty', 'checkConnectArgs',
  'normalizedSignature', 'normalizedType', 'connect', 'disconnect',
  'disconnectOne', 'connectSlotsByName', 'activate', 'invokeMethod',
  'newInstance', 'static_metacall', 'metacall'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QObject *QMetaObject::cast(const QObject *obj) const': takes
    in Python what 'QObject *QMetaObject::cast(QObject *obj) const' takes.
  - Qt's 'QMetaObject::~QMetaObject()': the destructor: Python removes its
    C++ QMetaObject by it, and has no other use for it.

  What has no ritual
  ------------------

  14 of the 69 functions Qt declares: 14 a template.

  What to expect
  --------------

  - The C++ QMetaObject is created at the first use, not by
    'QMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaObject back gives a copy the ritual made for
    Python, in a new cute QMetaObject.
  - Qt's templates choosing a type at the call, 'staticMetaObject', are
    written by hand: the type is an argument, as
    'staticMetaObject<QTimer::staticMetaObject>()' is
    'staticMetaObject(QTimer)'.
  - Qt's public templates of 'invokeMethod' taking a function and any
    number of arguments are written by hand, on a hand ritual:
    'invokeMethod(context, function, type, ret, *args)', the type and
    'ret' each given or not, as in C++, has Qt call any function of
    Python for the object, at once or later as the type says, with the
    arguments, each copied as 'QVariant.fromValue' makes a value of it.
    Python holds the function until Qt lets go of it, and what it raises
    is raised where Python was. A function that does not take the
    arguments is refused with 'TypeError', and never reaches C++.
  - Those taking the name of a function, 'invokeMethod(object, name, type,
    place, *args)', and that of 'newInstance' are written by hand too, on
    hand rituals: each argument is made what the function asks for, and the
    place is what 'qReturnArg' gives; see 'NamedCall'.
  - A QMetaObject.SuperData is taken wherever a QMetaObject is, as C++
    converts it by its 'operator const QMetaObject *()': written by hand,
    in '__cast_as__', the call is handed the very meta object the SuperData
    stands for.
  """

  #  The enums Qt writes inside QMetaObject, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Call(CuteNum):
    """
    The enum 'QMetaObject::Call' of Qt, with the 11 names Qt gives in it.
    """

    InvokeMetaMethod = Kee[int](0)
    ReadProperty = Kee[int](1)
    WriteProperty = Kee[int](2)
    ResetProperty = Kee[int](3)
    CreateInstance = Kee[int](4)
    IndexOfMethod = Kee[int](5)
    RegisterPropertyMetaType = Kee[int](6)
    RegisterMethodArgumentMetaType = Kee[int](7)
    BindableProperty = Kee[int](8)
    CustomCall = Kee[int](9)
    ConstructInPlace = Kee[int](10)

  #  The classes Qt writes inside QMetaObject, each a class in here as in
  #  C++.

  class Connection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaObject::Connection: a plain Python object
    standing in front of one C++ QMetaObject::Connection.

    C++ hands a QMetaObject::Connection around as a copy, so every C++
    QMetaObject::Connection behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QMetaObject::Connection that has a ritual and that
    Python can call so far, 2 names in all: 'swap', '__bool__'. It can be
    made from Python, in 3 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaObject::Connection::~Connection()': the destructor: Python
      removes its C++ QMetaObject::Connection by it, and has no other use for
      it.
    - Qt's 'Connection &QMetaObject::Connection::operator=(const Connection
      &other)': assignment: Python binds a name and has no operator for it.
    - Qt's 'QMetaObject::Connection::Connection(Connection &&other)': takes a
      type Python has no way to hand over yet.
    - Qt's 'Connection &QMetaObject::Connection::operator=(Connection
      &&other)': assignment: Python binds a name and has no operator for it.

    What to expect
    --------------

    - The C++ QMetaObject::Connection is created at the first use, not by
      'QMetaObject::Connection(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaObject::Connection back gives a copy the
      ritual made for Python, in a new cute QMetaObject::Connection.
    - Qt's 'operator RestrictedBool()', which C++ calls by itself wherever
      a bool is taken, is written by hand, on a hand ritual: 'if
      connection:' and 'bool(connection)' say whether the connection is
      valid, as 'if (connection)' does in C++.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaObject::Connection'

    #  Qt's '~QMetaObject::Connection()'. Naming it makes this a value class:
    #  Python owns every C++ QMetaObject::Connection behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QMetaObject10ConnectionD1Ev'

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

    def __copy__(self) -> Connection:
      """
      Gives a new QMetaObject::Connection made by Qt's copy constructor: a
      C++ QMetaObject::Connection of its own, which Python owns, holding what
      this one holds.
      """
      return QMetaObject.Connection(self)

    def __deepcopy__(self, memo: dict) -> Connection:
      """As '__copy__': C++ copies a QMetaObject::Connection whole."""
      return QMetaObject.Connection(self)

    def __bool__(self) -> bool:
      """
      Calls Qt's 'RestrictedBool QMetaObject::Connection::operator
      RestrictedBool() const', which C++ calls by itself wherever a bool is
      taken: True while the connection is valid, False for one Qt refused
      to make, one made empty and one disconnected. Written by hand, on the
      hand ritual 'ritual_cute_connection_is_connected', where C++ makes
      the bool of what the operator gives: a pointer to a member, no
      address.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-connection.html#operator bool
      """
      #  RestrictedBool QMetaObject::Connection::operator void
      #      *QMetaObject::Connection::*() const
      return self.uglySide.call('ritual_cute_connection_is_connected')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMetaObject::Connection::Connection()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-connection.html#Connection
      """
      #  QMetaObject::Connection::Connection()
      self._noteCreation(QMetaObject.Connection, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject10ConnectionC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMetaObject.Connection) -> None:
      """
      Calls Qt's 'QMetaObject::Connection::Connection(const Connection
      &other)' at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-connection.html#Connection

      Parameters
      ----------

      other : QMetaObject.Connection
        Passed on as a value: Qt reads the C++ QMetaObject::Connection, which
        stays Python's own.
      """
      #  QMetaObject::Connection::Connection(const Connection &other)
      self._noteCreation(QMetaObject.Connection, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject10ConnectionC1ERKS0_',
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

    @overload(THIS)
    def swap(self, other: QMetaObject.Connection) -> None:
      """
      Calls Qt's 'void QMetaObject::Connection::swap(Connection &other)'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaobject-connection.html#swap

      Parameters
      ----------

      other : QMetaObject.Connection
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QMetaObject::Connection::swap(Connection &other)
      self.uglySide.call(
          'ritual_ZN11QMetaObject10Connection4swapERS0_',
          self._valueOf(other),
      )

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaObject::Data: a plain Python object standing
    in front of one C++ QMetaObject::Data.

    C++ hands a QMetaObject::Data around as a copy, so every C++
    QMetaObject::Data behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetaObject::Data yet. It can be made from Python, in
    2 ways; see '__init__'. The data members of Qt's QMetaObject::Data that
    Python can read are attributes, 4 in all: 'stringdata', 'data',
    'static_metacall', 'extradata'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaObject::Data::~Data()': the destructor: Python removes its
      C++ QMetaObject::Data by it, and has no other use for it.
    - Qt's 'reads the data member SuperData QMetaObject::Data::superdata':
      names 'QMetaObject::SuperData', which stands beside this class inside
      'QMetaObject' and cannot be named from here.
    - Qt's 'writes the data member const uint *
      QMetaObject::Data::stringdata': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member const uint * QMetaObject::Data::data': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member StaticMetacallFunction
      QMetaObject::Data::static_metacall': a data member of a type Python has
      no way to hand over yet.
    - Qt's 'reads the data member const SuperData *
      QMetaObject::Data::relatedMetaObjects': gives 'QMetaObject::SuperData',
      which stands beside this class inside 'QMetaObject' and cannot be named
      from here.
    - Qt's 'writes the data member void * QMetaObject::Data::extradata': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMetaObject::Data is created by 'QMetaObject::Data(...)' at
      once where it is handed a cute object, a list, a map or memory, which
      Qt reads as it is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaObject::Data back gives a copy the ritual made
      for Python, in a new cute QMetaObject::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaObject::Data'

    #  Qt's '~QMetaObject::Data()'. Naming it makes this a value class:
    #  Python owns every C++ QMetaObject::Data behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QMetaObject4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaObject::Data, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    stringdata = Field()
    data = Field()
    static_metacall = Field()
    extradata = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stringdata.GET
    def _getStringdata(self) -> Optional[int]:
      """
      Reads Qt's data member 'const uint * QMetaObject::Data::stringdata'.
      """
      #  reads the data member const uint * QMetaObject::Data::stringdata
      return self.uglySide.call('ritual_get_11QMetaObject4Data10stringdata')

    @data.GET
    def _getData(self) -> Optional[int]:
      """
      Reads Qt's data member 'const uint * QMetaObject::Data::data'.
      """
      #  reads the data member const uint * QMetaObject::Data::data
      return self.uglySide.call('ritual_get_11QMetaObject4Data4data')

    @static_metacall.GET
    def _getStatic_metacall(self) -> Optional[int]:
      """
      Reads Qt's data member 'QMetaObject::Data::StaticMetacallFunction
      QMetaObject::Data::static_metacall'.
      """
      #  reads the data member StaticMetacallFunction
      #      QMetaObject::Data::static_metacall
      return self.uglySide.call(
          'ritual_get_11QMetaObject4Data15static_metacall',
      )

    @extradata.GET
    def _getExtradata(self) -> Optional[int]:
      """
      Reads Qt's data member 'void * QMetaObject::Data::extradata'.
      """
      #  reads the data member void * QMetaObject::Data::extradata
      return self.uglySide.call('ritual_get_11QMetaObject4Data9extradata')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new QMetaObject::Data made by Qt's copy constructor: a C++
      QMetaObject::Data of its own, which Python owns, holding what this one
      holds.
      """
      return QMetaObject.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QMetaObject::Data whole."""
      return QMetaObject.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMetaObject::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetaobject-data.html#Data
      """
      #  QMetaObject::Data::Data()
      self._noteCreation(QMetaObject.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMetaObject.Data) -> None:
      """
      Calls Qt's 'QMetaObject::Data::Data(const QMetaObject::Data &other)' at
      once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words: https://doc.qt.io/qt-6/qmetaobject-data.html#Data

      Parameters
      ----------

      other : QMetaObject.Data
        Passed on as a value: Qt reads the C++ QMetaObject::Data, which stays
        Python's own.
      """
      #  QMetaObject::Data::Data(const QMetaObject::Data &other)
      self._noteCreation(QMetaObject.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject4DataC1ERKS0_',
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

  class SuperData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaObject::SuperData: a plain Python object
    standing in front of one C++ QMetaObject::SuperData.

    C++ hands a QMetaObject::SuperData around as a copy, so every C++
    QMetaObject::SuperData behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QMetaObject::SuperData that Python can call so
    far, 1 name in all: 'link', written by hand. It can be made from
    Python, in 4 ways; see '__init__'. The data members of Qt's
    QMetaObject::SuperData that Python can read are attributes, 1 in all:
    'direct'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaObject::SuperData::SuperData(std::nullptr_t a0)': takes in
      Python what 'QMetaObject::SuperData::SuperData()' takes.
    - Qt's 'const QMetaObject *QMetaObject::SuperData::operator->() const':
      an operator Python has no name for.
    - Qt's 'QMetaObject::SuperData::~SuperData()': the destructor: Python
      removes its C++ QMetaObject::SuperData by it, and has no other use for
      it.

    What has no ritual
    ------------------

    1 of the 9 functions Qt declares: 1 a template, 'link', written by
    hand on the ritual of a constructor; see there.

    What to expect
    --------------

    - The C++ QMetaObject::SuperData is created at the first use, not by
      'QMetaObject::SuperData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaObject::SuperData back gives a copy the ritual
      made for Python, in a new cute QMetaObject::SuperData.
    - Qt's template 'link<MO>()', which takes the meta-object in angle
      brackets, is written by hand: the meta-object is the argument, as
      'QMetaObject.SuperData.link(QTimer)' is
      'SuperData::link<QTimer::staticMetaObject>()', on the ritual of Qt's
      constructor 'SuperData(const QMetaObject *mo)', which makes what
      each specialization of the template makes.
    - Qt's 'operator const QMetaObject *()', which C++ calls by itself
      wherever a 'const QMetaObject *' is taken, is written by hand, on a
      hand ritual, in the class it gives: a call taking a QMetaObject takes
      a SuperData in its place, and is handed the very meta object the
      SuperData stands for, no copy, as 'metaObject.inherits(superData)'.
      A SuperData standing for none is refused there: give None. See
      'QMetaObject.__cast_as__'.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QMetaObject = WAIT['QMetaObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaObject::SuperData'

    #  What C++ makes a QMetaObject::SuperData of, unasked, where a
    #  QMetaObject::SuperData is taken: the one argument of each constructor
    #  Qt does not declare 'explicit'. A call given one of these where a
    #  QMetaObject::SuperData is taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QMetaObject',)

    #  Qt's '~QMetaObject::SuperData()'. Naming it makes this a value class:
    #  Python owns every C++ QMetaObject::SuperData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QMetaObject9SuperDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaObject::SuperData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    direct = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @direct.GET
    def _getDirect(self) -> Optional[QMetaObject]:
      """
      Reads Qt's data member 'const QMetaObject *
      QMetaObject::SuperData::direct'.
      """
      #  reads the data member const QMetaObject *
      #      QMetaObject::SuperData::direct
      address = self.uglySide.call(
          'ritual_get_11QMetaObject9SuperData6direct',
      )
      return QMetaObject._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @direct.SET
    def _setDirect(self, value: QMetaObject) -> None:
      """
      Writes Qt's data member 'const QMetaObject *
      QMetaObject::SuperData::direct'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, (QMetaObject, NoneType)):
        raise TypeException('direct', value, QMetaObject, NoneType)
      #  writes the data member const QMetaObject *
      #      QMetaObject::SuperData::direct
      self.uglySide.call(
          'ritual_set_11QMetaObject9SuperData6direct',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SuperData:
      """
      Gives a new QMetaObject::SuperData made by Qt's copy constructor: a C++
      QMetaObject::SuperData of its own, which Python owns, holding what this
      one holds.
      """
      return QMetaObject.SuperData(self)

    def __deepcopy__(self, memo: dict) -> SuperData:
      """As '__copy__': C++ copies a QMetaObject::SuperData whole."""
      return QMetaObject.SuperData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMetaObject::SuperData::SuperData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-superdata.html#SuperData
      """
      #  QMetaObject::SuperData::SuperData()
      self._noteCreation(QMetaObject.SuperData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject9SuperDataC1Ev',
      ))

    @overload(QMetaObject)
    @overload(NoneType)
    def __init__(self, mo: Optional[QMetaObject]) -> None:
      """
      Calls Qt's 'QMetaObject::SuperData::SuperData(const QMetaObject *mo)'
      at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-superdata.html#SuperData

      Parameters
      ----------

      mo : Optional[QMetaObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QMetaObject::SuperData::SuperData(const QMetaObject *mo)
      self._noteCreation(QMetaObject.SuperData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject9SuperDataC1EPKS_',
          self._addressOf(mo),
      ))
      self._getUglySide()

    @overload(THIS)
    def __init__(self, other: QMetaObject.SuperData) -> None:
      """
      Calls Qt's 'QMetaObject::SuperData::SuperData(const
      QMetaObject::SuperData &other)' at once, as C++ does: Qt reads what it
      is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-superdata.html#SuperData

      Parameters
      ----------

      other : QMetaObject.SuperData
        Passed on as a value: Qt reads the C++ QMetaObject::SuperData, which
        stays Python's own.
      """
      #  QMetaObject::SuperData::SuperData(const QMetaObject::SuperData
      #      &other)
      self._noteCreation(QMetaObject.SuperData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject9SuperDataC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()

    @overload(int)
    def __init__(self, g: int) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObject::SuperData::SuperData(Getter g)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-superdata.html#SuperData

      Parameters
      ----------

      g : int
        The address of a 'const QMetaObject *(*)()', which no cute class
        stands for, as a number: an int, passed on as it is.
      """
      #  QMetaObject::SuperData::SuperData(Getter g), which calls it
      g = self._anAddress(g, True)
      self._noteCreation(QMetaObject.SuperData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject9SuperDataC1EPFPKS_vE', g,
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

    @staticmethod
    @overload(type)
    @overload(ModuleType)
    @overload(QMetaObject)
    def link(mo: Any) -> QMetaObject.SuperData:
      """
      Gives a SuperData standing for a meta-object, as Qt's template
      'template <const QMetaObject &MO> static constexpr SuperData
      QMetaObject::SuperData::link()' gives one for 'MO':
      'SuperData::link<QTimer::staticMetaObject>()' is
      'QMetaObject.SuperData.link(QTimer)'. Written by hand: the
      meta-object C++ writes in angle brackets is the argument, as in
      'QMetaObject.staticMetaObject'.

      What it stands on
      -----------------

      What each specialization of the template gives,
      'SuperData(QMetaObject::staticMetaObject<MO>())', is the SuperData
      Qt's public constructor 'QMetaObject::SuperData::SuperData(const
      QMetaObject *mo)' makes of '&MO': its ritual makes it here, at once.
      Where Qt is built with QT_NO_DATA_RELOCATION, as on Windows, Qt's
      own holds a function giving '&MO' instead, and 'direct' is None in
      it; the meta-object it stands for is the same, and so is what every
      call taking a SuperData reads of it.

      Parameters
      ----------

      mo : Any
        The meta-object: a class, or the package of a namespace, as
        'QMetaObject.staticMetaObject' takes it, or a QMetaObject itself,
        which is handed on as it is. The meta-object of a class lives as
        long as the program.

      Returns
      -------

      QMetaObject.SuperData
        A new cute SuperData around the C++ one the ritual made. Python
        owns it.

      Raises
      ------

      TypeError
        Qt has no meta-object of the class; see
        'QMetaObject.staticMetaObject'.
      """
      if not isinstance(mo, QMetaObject):
        mo = QMetaObject.staticMetaObject(mo)
      #  QMetaObject::SuperData::SuperData(const QMetaObject *mo), what
      #      SuperData::link<MO>() is for 'MO'
      address = Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject9SuperDataC1EPKS_',
          CuteMixin._addressOf(mo),
      )
      return QMetaObject.SuperData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def checkConnectArgs(signal: Optional[str], method: Optional[str]) -> bool:
    """
    Calls Qt's 'bool QMetaObject::checkConnectArgs(const char *signal, const
    char *method)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#checkConnectArgs

    Parameters
    ----------

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    method : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Raises
    ------

    ValueError
      One of them has no '(', which Qt goes on looking for in the memory
      behind the text. By hand on 2026-12-25 (the ledger's P313).
    """
    for text in (signal, method):
      if '(' not in (text or ''):
        infoSpec = """Qt compares the arguments of a signal and a function
        written as 'clicked(bool)', and %r has no brackets."""
        raise ValueError(' '.join((infoSpec % (text,)).split()))
    #  bool QMetaObject::checkConnectArgs(const char *signal, const char
    #      *method)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject16checkConnectArgsEPKcS1_',
        CuteMixin._bytesOf(signal), CuteMixin._bytesOf(method),
    )

  @staticmethod
  @overload(QMetaMethod, QMetaMethod)
  def checkConnectArgs(signal: QMetaMethod, method: QMetaMethod) -> bool:
    """
    Calls Qt's 'bool QMetaObject::checkConnectArgs(const QMetaMethod &signal,
    const QMetaMethod &method)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#checkConnectArgs

    Parameters
    ----------

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    method : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  bool QMetaObject::checkConnectArgs(const QMetaMethod &signal, const
    #      QMetaMethod &method)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject16checkConnectArgsERK11QMetaMethodS2_',
        CuteMixin._valueOf(signal), CuteMixin._valueOf(method),
    )

  @staticmethod
  @overload(str)
  @overload(NoneType)
  def normalizedSignature(method: Optional[str]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMetaObject::normalizedSignature(const char
    *method)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobject.html#normalizedSignature

    Parameters
    ----------

    method : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMetaObject::normalizedSignature(const char *method)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject19normalizedSignatureEPKc',
        CuteMixin._bytesOf(method),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(NoneType)
  def normalizedType(type: Optional[str]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMetaObject::normalizedType(const char *type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#normalizedType

    Parameters
    ----------

    type : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMetaObject::normalizedType(const char *type)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject14normalizedTypeEPKc',
        CuteMixin._bytesOf(type),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QObject, int, QObject, int)
  @overload(QObject, int, NoneType, int)
  @overload(NoneType, int, QObject, int)
  @overload(NoneType, int, NoneType, int)
  @overload(QObject, int, QObject, int, int)
  @overload(QObject, int, NoneType, int, int)
  @overload(NoneType, int, QObject, int, int)
  @overload(NoneType, int, NoneType, int, int)
  @overload(QObject, int, QObject, int, int, object)
  @overload(QObject, int, NoneType, int, int, object)
  @overload(NoneType, int, QObject, int, int, object)
  @overload(NoneType, int, NoneType, int, int, object)
  def connect(
      sender: Optional[QObject],
      signal_index: int,
      receiver: Optional[QObject],
      method_index: int,
      type: int = 0,
      types: object = None,
  ) -> Connection:
    """
    Calls Qt's 'Connection QMetaObject::connect(const QObject *sender, int
    signal_index, const QObject *receiver, int method_index, int type, int
    *types)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#connect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method_index : int
      Passed on as it is.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    types : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    Returns
    -------

    Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  Connection QMetaObject::connect(const QObject *sender, int
    #      signal_index, const QObject *receiver, int method_index, int type,
    #      int *types)
    types = CuteMixin._memoryOf(types, ctypes.c_int, True)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject7connectEPK7QObjectiS2_iiPi',
        CuteMixin._lentAddressOf(sender), signal_index,
        CuteMixin._lentAddressOf(receiver), method_index, type, types[0],
    )
    from . import QObject
    return QObject._noteLink(
        sender, QMetaObject.Connection._cuteOwning(address), signal_index,
        receiver, method_index)

  @staticmethod
  @overload(QObject, int, QObject, int)
  @overload(QObject, int, NoneType, int)
  @overload(NoneType, int, QObject, int)
  @overload(NoneType, int, NoneType, int)
  def disconnect(
      sender: Optional[QObject],
      signal_index: int,
      receiver: Optional[QObject],
      method_index: int,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::disconnect(const QObject *sender, int
    signal_index, const QObject *receiver, int method_index)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#disconnect

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method_index : int
      Passed on as it is.
    """
    if sender is not None:
      ended = sender._endLinks(signal_index, receiver, method_index)
      if ended is not None:
        return ended
    #  bool QMetaObject::disconnect(const QObject *sender, int signal_index,
    #      const QObject *receiver, int method_index)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject10disconnectEPK7QObjectiS2_i',
        CuteMixin._lentAddressOf(sender), signal_index,
        CuteMixin._lentAddressOf(receiver), method_index,
    )

  @staticmethod
  @overload(QObject, int, QObject, int)
  @overload(QObject, int, NoneType, int)
  @overload(NoneType, int, QObject, int)
  @overload(NoneType, int, NoneType, int)
  def disconnectOne(
      sender: Optional[QObject],
      signal_index: int,
      receiver: Optional[QObject],
      method_index: int,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::disconnectOne(const QObject *sender, int
    signal_index, const QObject *receiver, int method_index)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#disconnectOne

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method_index : int
      Passed on as it is.
    """
    if sender is not None:
      ended = sender._endLinks(
          signal_index, receiver, method_index, isOne=True)
      if ended is not None:
        return ended
    #  bool QMetaObject::disconnectOne(const QObject *sender, int
    #      signal_index, const QObject *receiver, int method_index)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject13disconnectOneEPK7QObjectiS2_i',
        CuteMixin._lentAddressOf(sender), signal_index,
        CuteMixin._lentAddressOf(receiver), method_index,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def connectSlotsByName(o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QMetaObject::connectSlotsByName(QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobject.html#connectSlotsByName

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. The slots of a class of a program, '@Slot(int) def
      on_box_valueChanged', are looked for by 'Signal.connectByName', which
      compares the types as Python has them.
    """
    from ..cute import Signal
    if o is not None and '__qt_class__' not in vars(type(o)) and (
        Signal.connectByName(o)):
      return
    #  void QMetaObject::connectSlotsByName(QObject *o)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject18connectSlotsByNameEP7QObject',
        CuteMixin._lentAddressOf(o),
    )

  @staticmethod
  @overload(QObject, int, object)
  @overload(NoneType, int, object)
  def activate(
      sender: Optional[QObject],
      signal_index: int,
      argv: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaObject::activate(QObject *sender, int signal_index,
    void **argv)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#activate

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_index : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaObject::activate(QObject *sender, int signal_index, void
    #      **argv)
    argv = CuteMixin._memoryOf(argv, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject8activateEP7QObjectiPPv',
        CuteMixin._lentAddressOf(sender), signal_index, argv[0],
    )

  @staticmethod
  @overload(QObject, THIS, int, object)
  @overload(QObject, NoneType, int, object)
  @overload(NoneType, THIS, int, object)
  @overload(NoneType, NoneType, int, object)
  def activate(
      sender: Optional[QObject],
      a1: Optional[QMetaObject],
      local_signal_index: int,
      argv: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaObject::activate(QObject *sender, const QMetaObject
    *a1, int local_signal_index, void **argv)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#activate

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    local_signal_index : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaObject::activate(QObject *sender, const QMetaObject *a1, int
    #      local_signal_index, void **argv)
    argv = CuteMixin._memoryOf(argv, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject8activateEP7QObjectPKS_iPPv',
        CuteMixin._lentAddressOf(sender), CuteMixin._addressOf(a1),
        local_signal_index, argv[0],
    )

  @staticmethod
  @overload(QObject, int, int, object)
  @overload(NoneType, int, int, object)
  def activate(
      sender: Optional[QObject],
      signal_offset: int,
      local_signal_index: int,
      argv: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaObject::activate(QObject *sender, int
    signal_offset, int local_signal_index, void **argv)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#activate

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal_offset : int
      Passed on as it is.

    local_signal_index : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaObject::activate(QObject *sender, int signal_offset, int
    #      local_signal_index, void **argv)
    argv = CuteMixin._memoryOf(argv, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject8activateEP7QObjectiiPPv',
        CuteMixin._lentAddressOf(sender), signal_offset, local_signal_index,
        argv[0],
    )

  @staticmethod
  @overload(
      QObject, str, Qt.ConnectionType, QGenericReturnArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument,
  )
  @overload(
      QObject, NoneType, Qt.ConnectionType, QGenericReturnArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, str, Qt.ConnectionType, QGenericReturnArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, NoneType, Qt.ConnectionType, QGenericReturnArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument,
  )
  def invokeMethod(
      obj: Optional[QObject],
      member: Optional[str],
      type: Qt.ConnectionType,
      ret: QGenericReturnArgument,
      val0: QGenericArgument,
      val1: QGenericArgument,
      val2: QGenericArgument,
      val3: QGenericArgument,
      val4: QGenericArgument,
      val5: QGenericArgument,
      val6: QGenericArgument,
      val7: QGenericArgument,
      val8: QGenericArgument,
      val9: QGenericArgument,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::invokeMethod(QObject *obj, const char
    *member, Qt::ConnectionType a2, QGenericReturnArgument ret,
    QGenericArgument val0, QGenericArgument val1, QGenericArgument val2,
    QGenericArgument val3, QGenericArgument val4, QGenericArgument val5,
    QGenericArgument val6, QGenericArgument val7, QGenericArgument val8,
    QGenericArgument val9)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#invokeMethod

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    type : Qt.ConnectionType
      Passed on as its number.

    ret : QGenericReturnArgument
      Passed on as a value: Qt reads the C++ QGenericReturnArgument, which
      stays Python's own.

    val0 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val1 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val2 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val3 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val4 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val5 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val6 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val7 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val8 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val9 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.
    """
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      Qt::ConnectionType a2, QGenericReturnArgument ret,
    #      QGenericArgument val0, QGenericArgument val1, QGenericArgument
    #      val2, QGenericArgument val3, QGenericArgument val4,
    #      QGenericArgument val5, QGenericArgument val6, QGenericArgument
    #      val7, QGenericArgument val8, QGenericArgument val9)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKcN2Qt14ConnectionT'
        'ypeE22QGenericReturnArgument16QGenericArgumentS7_S7_S7_S7_S7_S7_S7'
        '_S7_S7_',
        CuteMixin._lentAddressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
        type.value, CuteMixin._valueOf(ret), CuteMixin._valueOf(val0),
        CuteMixin._valueOf(val1), CuteMixin._valueOf(val2),
        CuteMixin._valueOf(val3), CuteMixin._valueOf(val4),
        CuteMixin._valueOf(val5), CuteMixin._valueOf(val6),
        CuteMixin._valueOf(val7), CuteMixin._valueOf(val8),
        CuteMixin._valueOf(val9),
    )

  @staticmethod
  @overload(
      QObject, str, QGenericReturnArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  @overload(
      QObject, NoneType, QGenericReturnArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  @overload(
      NoneType, str, QGenericReturnArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  @overload(
      NoneType, NoneType, QGenericReturnArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  def invokeMethod(
      obj: Optional[QObject],
      member: Optional[str],
      ret: QGenericReturnArgument,
      val0: QGenericArgument,
      val1: QGenericArgument,
      val2: QGenericArgument,
      val3: QGenericArgument,
      val4: QGenericArgument,
      val5: QGenericArgument,
      val6: QGenericArgument,
      val7: QGenericArgument,
      val8: QGenericArgument,
      val9: QGenericArgument,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::invokeMethod(QObject *obj, const char
    *member, QGenericReturnArgument ret, QGenericArgument val0,
    QGenericArgument val1, QGenericArgument val2, QGenericArgument val3,
    QGenericArgument val4, QGenericArgument val5, QGenericArgument val6,
    QGenericArgument val7, QGenericArgument val8, QGenericArgument val9)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#invokeMethod

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    ret : QGenericReturnArgument
      Passed on as a value: Qt reads the C++ QGenericReturnArgument, which
      stays Python's own.

    val0 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val1 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val2 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val3 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val4 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val5 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val6 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val7 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val8 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val9 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.
    """
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      QGenericReturnArgument ret, QGenericArgument val0,
    #      QGenericArgument val1, QGenericArgument val2, QGenericArgument
    #      val3, QGenericArgument val4, QGenericArgument val5,
    #      QGenericArgument val6, QGenericArgument val7, QGenericArgument
    #      val8, QGenericArgument val9)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKc22QGenericReturnA'
        'rgument16QGenericArgumentS5_S5_S5_S5_S5_S5_S5_S5_S5_',
        CuteMixin._lentAddressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
        CuteMixin._valueOf(ret), CuteMixin._valueOf(val0),
        CuteMixin._valueOf(val1), CuteMixin._valueOf(val2),
        CuteMixin._valueOf(val3), CuteMixin._valueOf(val4),
        CuteMixin._valueOf(val5), CuteMixin._valueOf(val6),
        CuteMixin._valueOf(val7), CuteMixin._valueOf(val8),
        CuteMixin._valueOf(val9),
    )

  @staticmethod
  @overload(
      QObject, str, Qt.ConnectionType, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      QObject, NoneType, Qt.ConnectionType, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  @overload(
      NoneType, str, Qt.ConnectionType, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, NoneType, Qt.ConnectionType, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  def invokeMethod(
      obj: Optional[QObject],
      member: Optional[str],
      type: Qt.ConnectionType,
      val0: QGenericArgument,
      val1: QGenericArgument,
      val2: QGenericArgument,
      val3: QGenericArgument,
      val4: QGenericArgument,
      val5: QGenericArgument,
      val6: QGenericArgument,
      val7: QGenericArgument,
      val8: QGenericArgument,
      val9: QGenericArgument,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::invokeMethod(QObject *obj, const char
    *member, Qt::ConnectionType type, QGenericArgument val0, QGenericArgument
    val1, QGenericArgument val2, QGenericArgument val3, QGenericArgument
    val4, QGenericArgument val5, QGenericArgument val6, QGenericArgument
    val7, QGenericArgument val8, QGenericArgument val9)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#invokeMethod

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    type : Qt.ConnectionType
      Passed on as its number.

    val0 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val1 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val2 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val3 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val4 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val5 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val6 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val7 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val8 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val9 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.
    """
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      Qt::ConnectionType type, QGenericArgument val0, QGenericArgument
    #      val1, QGenericArgument val2, QGenericArgument val3,
    #      QGenericArgument val4, QGenericArgument val5, QGenericArgument
    #      val6, QGenericArgument val7, QGenericArgument val8,
    #      QGenericArgument val9)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKcN2Qt14ConnectionT'
        'ypeE16QGenericArgumentS6_S6_S6_S6_S6_S6_S6_S6_S6_',
        CuteMixin._lentAddressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
        type.value, CuteMixin._valueOf(val0), CuteMixin._valueOf(val1),
        CuteMixin._valueOf(val2), CuteMixin._valueOf(val3),
        CuteMixin._valueOf(val4), CuteMixin._valueOf(val5),
        CuteMixin._valueOf(val6), CuteMixin._valueOf(val7),
        CuteMixin._valueOf(val8), CuteMixin._valueOf(val9),
    )

  @staticmethod
  @overload(
      QObject, str, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      QObject, NoneType, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, str, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, NoneType, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  def invokeMethod(
      obj: Optional[QObject],
      member: Optional[str],
      val0: QGenericArgument,
      val1: QGenericArgument,
      val2: QGenericArgument,
      val3: QGenericArgument,
      val4: QGenericArgument,
      val5: QGenericArgument,
      val6: QGenericArgument,
      val7: QGenericArgument,
      val8: QGenericArgument,
      val9: QGenericArgument,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::invokeMethod(QObject *obj, const char
    *member, QGenericArgument val0, QGenericArgument val1, QGenericArgument
    val2, QGenericArgument val3, QGenericArgument val4, QGenericArgument
    val5, QGenericArgument val6, QGenericArgument val7, QGenericArgument
    val8, QGenericArgument val9)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#invokeMethod

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    val0 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val1 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val2 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val3 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val4 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val5 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val6 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val7 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val8 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val9 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.
    """
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      QGenericArgument val0, QGenericArgument val1, QGenericArgument
    #      val2, QGenericArgument val3, QGenericArgument val4,
    #      QGenericArgument val5, QGenericArgument val6, QGenericArgument
    #      val7, QGenericArgument val8, QGenericArgument val9)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKc16QGenericArgumen'
        'tS4_S4_S4_S4_S4_S4_S4_S4_S4_',
        CuteMixin._lentAddressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
        CuteMixin._valueOf(val0), CuteMixin._valueOf(val1),
        CuteMixin._valueOf(val2), CuteMixin._valueOf(val3),
        CuteMixin._valueOf(val4), CuteMixin._valueOf(val5),
        CuteMixin._valueOf(val6), CuteMixin._valueOf(val7),
        CuteMixin._valueOf(val8), CuteMixin._valueOf(val9),
    )

  @staticmethod
  @overload(QObject, object, ARGS)
  @overload(NoneType, object, ARGS)
  def invokeMethod(context: Optional[QObject], function: Any,
                   *rest: Any) -> bool:
    """
    Has Qt call a function of Python for an object, in the thread the
    object lives in, as Qt's public templates 'bool
    QMetaObject::invokeMethod(QObject *context, Functor &&function, ...)'
    do with a function of C++. As in C++, what follows the function is
    read in order: a Qt.ConnectionType first, if one is given (else
    'AutoConnection'); then a QMetaMethodReturnArgument, if one is given,
    where Qt puts what the function gives (C++'s 'qReturnArg'); then the
    arguments the function is called with:

      QMetaObject.invokeMethod(worker, compute)
      QMetaObject.invokeMethod(worker, compute, Qt.ConnectionType.
          QueuedConnection, 7, 'seven')

    Written by hand on 2026-12-08 (his decision of the day: Qt's public
    API alone), on the hand ritual 'ritual_cute_invoke_function', which
    hands Qt's public template a functor of C++ around two functions of
    C. It holds all it needs itself: the two functions of C, made at the
    first call, and the functions of Python Qt may still call, kept in
    its own dictionary.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobject.html#invokeMethod-4

    When Qt calls it
    ----------------

    By the type, as 'invokeMethod' says: at once, before this returns
    ('DirectConnection'); later, from the loop of events of the thread of
    the object ('QueuedConnection'); the same, with this thread waiting
    until it has run ('BlockingQueuedConnection'); or at once from the
    thread of the object and later from any other ('AutoConnection').

    Python holds the function for exactly as long as Qt may call it: Qt
    lets go of the functor after the call, or when the call will never be
    made, as when the object is removed first. What the function raises
    is raised where Python was, by 'Rituals.keepException': here for a
    call made at once, and where the loop of events runs for a later one.

    What the function is handed
    ---------------------------

    Each argument is copied now as a value of the type of C++ its class
    stands for, as 'QVariant.fromValue' makes one of it, as Qt copies
    the arguments of a functor of C++: an int as C++'s 'int', or as
    'qlonglong' where it is too large for one, a float as 'double', text
    as 'QString', one of cutienator's sized numbers as the number of that
    width, a value of a class of Qt as a copy, a QObject as its address;
    a QVariant goes as a QVariant. The function is handed them back as
    Python has them: a value of a class of Qt as a new cute object, a
    QObject as its cute object.

    Parameters
    ----------

    context : Optional[QObject]
      The object the call is made for. For None Qt makes no call and
      gives False.

    function : Callable
      Any function of Python taking the arguments given.

    *rest : Any
      A Qt.ConnectionType, a QMetaMethodReturnArgument and the
      arguments, as above. The QMetaMethodReturnArgument is what
      'qReturnArg' gives, as 'qReturnArg(int)': it names the place
      ('data') and its type, by name ('name'), as 'qReturnArg' does; what
      the function gives is made that type, by 'QVariant.fromValue' and
      Qt's conversion, and copied there: a number given for a number of
      C++ is written as C has it, and 'OverflowError' is raised where it
      does not fit, 'TypeError' for a float given for a whole number. One
      that names no place, as 'QMetaMethodReturnArgument()', has it let
      go.

    Returns
    -------

    bool or Tuple[bool, Any]
      True where Qt made the call or will make it. False, as Qt gives it,
      for no object and for a type Qt does not call by; and False, as
      Qt's template gives it, for a call made later that names a place
      for what the function gives. Where 'qReturnArg' was handed a type, a
      tuple of that and of what the function gave, None where no call was
      made.

    Raises
    ------

    TypeException
      'function' cannot be called.

    TypeError
      The function does not take the arguments given, which the C++
      compiler refuses too ("Too many arguments", "Incompatible
      arguments"); Qt has no QVariant of an argument; or the
      QMetaMethodReturnArgument names a place and no type Qt knows.

    RuntimeError
      The type is 'BlockingQueuedConnection' and the object lives in
      this thread: Qt would wait forever for a call only this thread
      makes.
    """
    import inspect
    import itertools
    import math
    from collections.abc import Callable
    from ..cute import CuteNumber, NamedCall
    from ..cute._signal import NUMBERS
    from . import QMetaMethodReturnArgument, QMetaType, QObject, QThread
    from . import QVariant
    #  What follows the function, read as C++ picks the template.
    rest = [*rest]
    connection = Qt.ConnectionType.AutoConnection
    if rest and isinstance(rest[0], Qt.ConnectionType):
      connection = rest.pop(0)
    ret = None
    if rest and isinstance(rest[0], QMetaMethodReturnArgument):
      ret = rest.pop(0)
    args = (*rest,)
    if not callable(function):
      raise TypeException('function', function, Callable)
    #  What the C++ compiler asks of 'Functor': it takes these arguments.
    #  A function Python cannot read the parameters of is taken as it is.
    try:
      signature = inspect.signature(function)
    except (TypeError, ValueError):
      signature = None
    if signature is not None:
      try:
        signature.bind(*args)
      except TypeError as typeError:
        infoSpec = """Qt's 'QMetaObject::invokeMethod' calls the function
        with the %d arguments given, which it does not take: %s."""
        info = infoSpec % (len(args), typeError)
        raise TypeError(' '.join(info.split())) from typeError
    blocking = Qt.ConnectionType.BlockingQueuedConnection
    if context is not None and connection.value == blocking.value:
      here = CuteMixin._addressOf(QThread.currentThread(), 'QObject')
      lives = CuteMixin._lentAddressOf(QObject.thread(context), 'QObject')
      if here is not None and here == lives:
        infoSpec = """Qt's 'QMetaObject::invokeMethod' would wait forever:
        'BlockingQueuedConnection' waits for a call that only this thread,
        where the object lives, makes."""
        raise RuntimeError(' '.join(infoSpec.split()))
    variantId = QMetaType.fromType(QVariant).id()
    returnId, place, given = 0, None, None
    asked = None if ret is None else ret.__asked_type__
    if asked is not None:
      if connection.value == Qt.ConnectionType.QueuedConnection.value:
        #  As below: Qt makes no later call that names a place.
        return False, None
      returnId, _, place, given = NamedCall.makePlace(asked)
    elif ret is not None and ret.data:
      #  The type of the place, by its name, as 'qReturnArg' writes it.
      named = QMetaType.type(ret.name or '')
      if not named:
        infoSpec = """The QMetaMethodReturnArgument names a place for what
        the function gives ('data') and no type Qt knows ('name': %r)."""
        raise TypeError(' '.join((infoSpec % ret.name).split()))
      returnId, place = named, ret.data
      queued = Qt.ConnectionType.QueuedConnection
      if connection.value == queued.value:
        #  Qt's template gives False for a call made later that names a
        #  place for what the function gives: the place may be gone then.
        return False
    #  Each argument copied now into a QVariant, which holds a value of
    #  its type of C++, and what it is handed back as: None for what the
    #  QVariant gives as it is, else the class.
    boxes = []
    for arg in args:
      cls = None
      if isinstance(arg, QVariant):
        #  A QVariant goes as a QVariant: a box holding a copy of it.
        cls = QVariant
        box = QVariant._cuteOwning(Rituals.callFrom(
            'QtCore', 'ritual_cute_variant_of', variantId,
            CuteMixin._valueOf(arg)))
      else:
        box = QVariant._ofQt(arg)
        if isinstance(arg, CuteNumber):
          cls = arg.__class__
        elif not isinstance(arg, QObject) and isinstance(
            getattr(arg.__class__, '__qt_class__', None), str):
          cls = QMetaType._findCuteHolder(arg.__class__)
      boxes.append((box, cls))
    #  What is held for the functors handed to Qt, made at the first call
    #  and kept by the module as long as the program runs, as C++ keeps
    #  only the addresses of the first two: the function of C a functor
    #  calls, the one it calls when its last copy goes, the functions of
    #  Python Qt may still call, by key, and the counter the keys come
    #  from.
    state = globals().get('__invoke_functions__', None)
    if state is None:
      links = dict()

      def callForQt(key: int) -> None:
        """Calls for Qt the function held under a key, with copies of the
        arguments as Python has them, and puts what the function gives
        in the place named, made the type named. Whatever is raised is
        kept by 'Rituals.keepException'."""
        try:
          link = links.get(key, None)
          if link is None:
            return
          called, held, givenId, at, wanted = link
          values = []
          for box, kind in held:
            if kind is None:
              values.append(box.value())
            elif issubclass(kind, CuteNumber):
              values.append(kind(box.value()))
            else:
              values.append(box.value(kind))
          given = called(*values)
          if not givenId or not at:
            return
          #  The place, as a slot of Qt is handed it: 'handed[0]'.
          handed = (ctypes.c_void_p * 1)(at)
          #  A number of Python given for a number of C++ is written as
          #  C has it: a whole number has to fit the place, a float goes
          #  to no place of a whole number, and a number too large for
          #  a float of C is refused, not made infinite.
          number = NUMBERS.get(givenId, None)
          if number is not None and isinstance(given, (int, float)):
            name = QMetaType(givenId).name()
            if number in (ctypes.c_double, ctypes.c_float):
              written = number(given)
              if math.isinf(written.value) and not math.isinf(given):
                infoSpec = """The function gave %r, which the '%s' asked
                for cannot hold."""
                info = infoSpec % (given, name)
                raise OverflowError(' '.join(info.split()))
            elif isinstance(given, float):
              infoSpec = """The function gave the float %r, and the '%s'
              asked for takes no float."""
              raise TypeError(' '.join((infoSpec % (given, name)).split()))
            else:
              written = number(given)
              if written.value != given:
                infoSpec = """The function gave %d, which the '%s' asked
                for cannot hold."""
                info = infoSpec % (given, name)
                raise OverflowError(' '.join(info.split()))
            Rituals.callFrom(
                'QtCore', 'ritual_cute_slot_give', ctypes.addressof(handed),
                givenId, ctypes.addressof(written))
            return
          made = QVariant._ofQt(given)
          if givenId == variantId:
            made = QVariant._cuteOwning(Rituals.callFrom(
                'QtCore', 'ritual_cute_variant_of', variantId,
                CuteMixin._valueOf(made)))
          elif made.typeId() != givenId:
            if not made.convert(QMetaType(givenId)):
              made = NamedCall.listAsAsked(given, wanted)
            if made.typeId() != givenId:
              infoSpec = """The function gave a '%s', which Qt cannot make
              the '%s' asked for."""
              info = infoSpec % (
                  given.__class__.__name__, QMetaType(givenId).name())
              raise TypeError(' '.join(info.split()))
          Rituals.callFrom(
              'QtCore', 'ritual_cute_slot_give', ctypes.addressof(handed),
              givenId, made.constData())
        except BaseException as exception:
          Rituals.keepException(exception)

      def dropForQt(key: int) -> None:
        """Lets go of the function held under a key, when the last copy
        of Qt's functor goes: after the call, or when the call will never
        be made."""
        links.pop(key, None)

      callType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      #  Of two threads asking at once, the second takes what the first
      #  made: no function of C goes while Qt may hold its address.
      state = globals().setdefault('__invoke_functions__', (
          links, callType(callForQt), callType(dropForQt),
          itertools.count(1)))
    links, callForQt, dropForQt, keys = state
    key = next(keys)
    links[key] = (function, (*boxes,), returnId, place, asked)
    try:
      done = Rituals.callFrom(
          'QtCore', 'ritual_cute_invoke_function',
          CuteMixin._lentAddressOf(context, 'QObject'),
          ctypes.cast(callForQt, ctypes.c_void_p).value,
          ctypes.cast(dropForQt, ctypes.c_void_p).value,
          key, connection.value)
    except NotImplementedError:
      #  The target file here has no such ritual: Qt never took the
      #  function, and will not say when to let go of it.
      links.pop(key, None)
      raise
    if asked is None:
      return done
    return done, NamedCall.giveAsAsked(given, asked) if done else None

  @staticmethod
  @overload(QObject, str, ARGS)
  @overload(NoneType, str, ARGS)
  def invokeMethod(obj: Optional[QObject], member: str, *rest: Any) -> Any:
    """
    Calls a function of an object by its name, as Qt's public templates
    'bool QMetaObject::invokeMethod(QObject *obj, const char *member, ...)'
    of Qt 6.5 do: one written in QML, a slot or a signal of Qt, a function
    Qt marks 'Q_INVOKABLE', or a method of a program under '@Slot'. As in
    C++, what follows the name is read in order: a Qt.ConnectionType first,
    if one is given (else 'AutoConnection'); then a place for what the
    function gives, if 'qReturnArg' names one; then the arguments:

      QMetaObject.invokeMethod(item, 'start')
      QMetaObject.invokeMethod(item, 'move', 3, 'left')
      QMetaObject.invokeMethod(
          item, 'start', Qt.ConnectionType.QueuedConnection)
      done, total = QMetaObject.invokeMethod(
          item, 'add', qReturnArg(int), 3, 4)

    Written by hand on 2026-12-17 (the ledger's P120), on the hand ritual
    'ritual_cute_invoke_by_name', which runs Qt's template.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#invokeMethod

    What the function is handed
    ---------------------------

    Each argument is made what the function asks for, as a cute function
    naming that type would take it: an int goes to an 'int', a 'qlonglong'
    or a 'double'; a member to its enumerating class; a QObject to a
    pointer to its class or to one it is built on; None to any pointer; a
    list or a dict to a list or a map; and anything to a QVariant, which is
    what a function written in QML takes. Of two functions of one name the
    one that fits best is called; see 'NamedCall'. A QObject goes by its
    address: for a call made later the program holds it until then.

    When Qt calls it
    ----------------

    By the type: at once, before this returns ('DirectConnection'); later,
    from the loop of events of the thread of the object
    ('QueuedConnection'); the same, with this thread waiting until it has
    run ('BlockingQueuedConnection'); or at once from the thread of the
    object and later from any other ('AutoConnection'). What a function of
    Python raises is raised here for a call made at once, and where the
    loop of events runs for a later one.

    Parameters
    ----------

    obj : Optional[QObject]
      The object. For None Qt makes no call and gives False.

    member : str
      The name of the function alone, as 'start'.

    *rest : Any
      A Qt.ConnectionType, what 'qReturnArg' gives, and the arguments, as
      above; 20 arguments at most. Where a QGenericArgument is among them,
      Qt's older function is called, and C++'s empty ones are filled in.

    Returns
    -------

    bool or Tuple[bool, Any]
      True where Qt made the call or will make it. False, as Qt gives it,
      where the object has no function of that name taking the arguments:
      Qt writes a warning then, which names those there are. Where
      'qReturnArg' was handed a type, a tuple of that and of what the
      function gave, None where no call was made.

    Raises
    ------

    TypeError
      Qt has no type of C++ for an argument, as for an object of a class of
      Python alone; or the function was called and gave something else than
      the type asked for, as one written in QML may.

    OverflowError
      The function was called and gave a number the sized number asked for
      cannot hold.
    """
    from ..cute import NamedCall
    older = NamedCall.fillUp(rest)
    if older is not None:
      return QMetaObject.invokeMethod(obj, member, *older)
    connection, place, args = NamedCall.readRest(rest)
    methods = []
    if obj is not None:
      methods = NamedCall.findMethods(obj.metaObject(), member, len(args))
    call = NamedCall.choose(methods, args)
    call.takePlace(place)
    #  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
    #      Qt::ConnectionType c, QTemplatedMetaMethodReturnArgument r,
    #      Args &&...arguments)
    return call.finish(call.run(
        'ritual_cute_invoke_by_name',
        CuteMixin._lentAddressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
        connection))

  @staticmethod
  @overload(QObject, Call, int, object)
  @overload(NoneType, Call, int, object)
  def metacall(
      object: Optional[QObject],
      cl: Call,
      idx: int,
      argv: object,
  ) -> int:
    """
    Calls Qt's 'int QMetaObject::metacall(QObject *a0, Call a1, int a2, void
    **a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#metacall

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cl : Call
      Passed on as its number.

    idx : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QMetaObject::metacall(QObject *a0, Call a1, int a2, void **a3)
    argv = CuteMixin._memoryOf(argv, ctypes.c_void_p, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject8metacallEP7QObjectNS_4CallEiPPv',
        CuteMixin._lentAddressOf(object), cl.value, idx, argv[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaObject'

  #  Whether it was made by 'QMetaObject()', which holds no class and is
  #  never given one; see '_getUglySide'. By hand on 2026-12-22 (the ledger's
  #  P192).
  __holds_no_class__ = False

  #  Whether 'staticMetaObject' gave it: Qt keeps it as long as the program
  #  runs. One an object gives may go with the QML engine that made it, so
  #  what Qt is to keep has to be such a one, as for
  #  'qmlRegisterUncreatableMetaObject'. By hand on 2026-12-22 (the ledger's
  #  P210).
  __kept_for_good__ = False

  #  Qt's '~QMetaObject()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaObject behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QMetaObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def className(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaObject::className() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#className

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaObject::className() const
    chars = self.uglySide.call('ritual_ZNK11QMetaObject9classNameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def superClass(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaObject::superClass() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#superClass

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaObject::superClass() const
    address = self.uglySide.call('ritual_ZNK11QMetaObject10superClassEv')
    return QMetaObject._cuteAt(address)

  @overload(THIS)
  @overload(NoneType)
  def inherits(self, metaObject: Optional[QMetaObject]) -> bool:
    """
    Calls Qt's 'bool QMetaObject::inherits(const QMetaObject *metaObject)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#inherits

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaObject::inherits(const QMetaObject *metaObject) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject8inheritsEPKS_', self._addressOf(metaObject),
    )

  @overload(QObject)
  @overload(NoneType)
  def cast(self, obj: Optional[QObject]) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QMetaObject::cast(QObject *obj) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#cast

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QMetaObject::cast(QObject *obj) const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaObject4castEP7QObject', self._addressOf(obj),
    )
    from . import QObject
    return QObject._cuteAt(address)

  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(self, s: Optional[str], c: Optional[str], n: int = -1) -> str:
    """
    Calls Qt's 'QString QMetaObject::tr(const char *s, const char *c, int n)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMetaObject::tr(const char *s, const char *c, int n) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject2trEPKcS1_i',
        self._bytesOf(s), self._bytesOf(c), n,
    )

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaObject::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaObject::metaType() const
    address = self.uglySide.call('ritual_ZNK11QMetaObject8metaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def methodOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::methodOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#methodOffset
    """
    #  int QMetaObject::methodOffset() const
    return self.uglySide.call('ritual_ZNK11QMetaObject12methodOffsetEv')

  def enumeratorOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::enumeratorOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#enumeratorOffset
    """
    #  int QMetaObject::enumeratorOffset() const
    return self.uglySide.call('ritual_ZNK11QMetaObject16enumeratorOffsetEv')

  def propertyOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::propertyOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#propertyOffset
    """
    #  int QMetaObject::propertyOffset() const
    return self.uglySide.call('ritual_ZNK11QMetaObject14propertyOffsetEv')

  def classInfoOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::classInfoOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#classInfoOffset
    """
    #  int QMetaObject::classInfoOffset() const
    return self.uglySide.call('ritual_ZNK11QMetaObject15classInfoOffsetEv')

  def constructorCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::constructorCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#constructorCount
    """
    #  int QMetaObject::constructorCount() const
    return self.uglySide.call('ritual_ZNK11QMetaObject16constructorCountEv')

  def methodCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::methodCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#methodCount
    """
    #  int QMetaObject::methodCount() const
    return self.uglySide.call('ritual_ZNK11QMetaObject11methodCountEv')

  def enumeratorCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::enumeratorCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#enumeratorCount
    """
    #  int QMetaObject::enumeratorCount() const
    return self.uglySide.call('ritual_ZNK11QMetaObject15enumeratorCountEv')

  def propertyCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::propertyCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#propertyCount
    """
    #  int QMetaObject::propertyCount() const
    return self.uglySide.call('ritual_ZNK11QMetaObject13propertyCountEv')

  def classInfoCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::classInfoCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#classInfoCount
    """
    #  int QMetaObject::classInfoCount() const
    return self.uglySide.call('ritual_ZNK11QMetaObject14classInfoCountEv')

  @overload(str)
  @overload(NoneType)
  def indexOfConstructor(self, constructor: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaObject::indexOfConstructor(const char *constructor)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobject.html#indexOfConstructor

    Parameters
    ----------

    constructor : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaObject::indexOfConstructor(const char *constructor) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject18indexOfConstructorEPKc',
        self._bytesOf(constructor),
    )

  @overload(str)
  @overload(NoneType)
  def indexOfMethod(self, method: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaObject::indexOfMethod(const char *method) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#indexOfMethod

    Parameters
    ----------

    method : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaObject::indexOfMethod(const char *method) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject13indexOfMethodEPKc', self._bytesOf(method),
    )

  @overload(str)
  @overload(NoneType)
  def indexOfSignal(self, signal: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaObject::indexOfSignal(const char *signal) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#indexOfSignal

    Parameters
    ----------

    signal : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaObject::indexOfSignal(const char *signal) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject13indexOfSignalEPKc', self._bytesOf(signal),
    )

  @overload(str)
  @overload(NoneType)
  def indexOfSlot(self, slot: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaObject::indexOfSlot(const char *slot) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#indexOfSlot

    Parameters
    ----------

    slot : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaObject::indexOfSlot(const char *slot) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject11indexOfSlotEPKc', self._bytesOf(slot),
    )

  @overload(str)
  @overload(NoneType)
  def indexOfEnumerator(self, name: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaObject::indexOfEnumerator(const char *name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#indexOfEnumerator

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaObject::indexOfEnumerator(const char *name) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject17indexOfEnumeratorEPKc',
        self._bytesOf(name),
    )

  @overload(str)
  @overload(NoneType)
  def indexOfProperty(self, name: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaObject::indexOfProperty(const char *name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#indexOfProperty

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaObject::indexOfProperty(const char *name) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject15indexOfPropertyEPKc', self._bytesOf(name),
    )

  @overload(str)
  @overload(NoneType)
  def indexOfClassInfo(self, name: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaObject::indexOfClassInfo(const char *name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#indexOfClassInfo

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaObject::indexOfClassInfo(const char *name) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject16indexOfClassInfoEPKc', self._bytesOf(name),
    )

  @overload(int)
  def constructor(self, index: int) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QMetaObject::constructor(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#constructor

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QMetaObject::constructor(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaObject11constructorEi', index,
    )
    from . import QMetaMethod
    return QMetaMethod._cuteOwning(address)

  @overload(int)
  def method(self, index: int) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QMetaObject::method(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#method

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QMetaObject::method(int index) const
    address = self.uglySide.call('ritual_ZNK11QMetaObject6methodEi', index)
    from . import QMetaMethod
    return QMetaMethod._cuteOwning(address)

  @overload(int)
  def enumerator(self, index: int) -> QMetaEnum:
    """
    Calls Qt's 'QMetaEnum QMetaObject::enumerator(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#enumerator

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaEnum
      A new cute QMetaEnum around the copy Qt gave back. Python owns it.
    """
    #  QMetaEnum QMetaObject::enumerator(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaObject10enumeratorEi', index,
    )
    from . import QMetaEnum
    return QMetaEnum._cuteOwning(address)

  @overload(int)
  def property(self, index: int) -> QMetaProperty:
    """
    Calls Qt's 'QMetaProperty QMetaObject::property(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#property

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaProperty
      A new cute QMetaProperty around the copy Qt gave back. Python owns it.
    """
    #  QMetaProperty QMetaObject::property(int index) const
    address = self.uglySide.call('ritual_ZNK11QMetaObject8propertyEi', index)
    from . import QMetaProperty
    return QMetaProperty._cuteOwning(address)

  @overload(int)
  def classInfo(self, index: int) -> QMetaClassInfo:
    """
    Calls Qt's 'QMetaClassInfo QMetaObject::classInfo(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#classInfo

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaClassInfo
      A new cute QMetaClassInfo around the copy Qt gave back. Python owns it.
    """
    #  QMetaClassInfo QMetaObject::classInfo(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaObject9classInfoEi', index,
    )
    from . import QMetaClassInfo
    return QMetaClassInfo._cuteOwning(address)

  def userProperty(self) -> QMetaProperty:
    """
    Calls Qt's 'QMetaProperty QMetaObject::userProperty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#userProperty

    Returns
    -------

    QMetaProperty
      A new cute QMetaProperty around the copy Qt gave back. Python owns it.
    """
    #  QMetaProperty QMetaObject::userProperty() const
    address = self.uglySide.call('ritual_ZNK11QMetaObject12userPropertyEv')
    from . import QMetaProperty
    return QMetaProperty._cuteOwning(address)

  @overload(
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument,
  )
  def newInstance(
      self,
      val0: QGenericArgument,
      val1: QGenericArgument,
      val2: QGenericArgument,
      val3: QGenericArgument,
      val4: QGenericArgument,
      val5: QGenericArgument,
      val6: QGenericArgument,
      val7: QGenericArgument,
      val8: QGenericArgument,
      val9: QGenericArgument,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QMetaObject::newInstance(QGenericArgument val0,
    QGenericArgument val1, QGenericArgument val2, QGenericArgument val3,
    QGenericArgument val4, QGenericArgument val5, QGenericArgument val6,
    QGenericArgument val7, QGenericArgument val8, QGenericArgument val9)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#newInstance

    Parameters
    ----------

    val0 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val1 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val2 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val3 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val4 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val5 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val6 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val7 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val8 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    val9 : QGenericArgument
      Passed on as a value: Qt reads the C++ QGenericArgument, which stays
      Python's own.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QMetaObject::newInstance(QGenericArgument val0,
    #      QGenericArgument val1, QGenericArgument val2, QGenericArgument
    #      val3, QGenericArgument val4, QGenericArgument val5,
    #      QGenericArgument val6, QGenericArgument val7, QGenericArgument
    #      val8, QGenericArgument val9) const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaObject11newInstanceE16QGenericArgumentS0_S0_S0_S0'
        '_S0_S0_S0_S0_S0_',
        self._valueOf(val0), self._valueOf(val1), self._valueOf(val2),
        self._valueOf(val3), self._valueOf(val4), self._valueOf(val5),
        self._valueOf(val6), self._valueOf(val7), self._valueOf(val8),
        self._valueOf(val9),
    )
    from . import QObject
    return QObject._cuteAt(address)

  @overload(ARGS)
  def newInstance(self, *args: Any) -> Optional[QObject]:
    """
    Makes a new object of the class, as Qt's public template 'QObject
    *QMetaObject::newInstance<Args...>(Args &&...arguments) const' of Qt 6.5
    does, by one of the constructors Qt marks 'Q_INVOKABLE':

      QMetaObject.staticMetaObject(QObject).newInstance(parent)

    Written by hand on 2026-12-17 (the ledger's P120), on the hand ritual
    'ritual_cute_new_instance', which runs Qt's template.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#newInstance-1

    Parameters
    ----------

    *args : Any
      What the constructor takes, each made what it asks for, as
      'invokeMethod' says; 20 at most. Where a QGenericArgument is among
      them, Qt's older function is called.

    Returns
    -------

    Optional[QObject]
      The cute object of the new one; None, as Qt gives it, where the class
      has no such constructor or is no QObject. Qt made it, so a parent
      removes it, or 'deleteLater()'.

    Raises
    ------

    TypeError
      Qt has no type of C++ for an argument.
    """
    from ..cute import NamedCall
    older = NamedCall.fillUp(args)
    if older is not None:
      return self.newInstance(*older)
    makers = [self.constructor(at) for at in range(self.constructorCount())]
    makers = [each for each in makers if each.parameterCount() == len(args)]
    call = NamedCall.choose(makers, args)
    #  QObject *QMetaObject::newInstance(Args &&...arguments) const
    address = call.run('ritual_cute_new_instance', self._valueOf(self))
    from . import QObject
    return QObject._cuteAt(address)

  @overload(Call, int, object)
  def static_metacall(self, cl: Call, idx: int, argv: object) -> int:
    """
    Calls Qt's 'int QMetaObject::static_metacall(Call a0, int a1, void **a2)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#static_metacall

    Parameters
    ----------

    cl : Call
      Passed on as its number.

    idx : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QMetaObject::static_metacall(Call a0, int a1, void **a2) const
    argv = self._memoryOf(argv, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZNK11QMetaObject15static_metacallENS_4CallEiPPv',
        cl.value, idx, argv[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getUglySide(self, **kwargs) -> object:
    """
    Gives what stands between this object and the C++ one, as for every cute
    object.

    Raises
    ------

    ValueError
      It was made by 'QMetaObject()' and holds no class. Asked for the name
      of its class, its methods or its properties, Qt read through nothing,
      which ended the program.
    """
    if self.__holds_no_class__:
      raise ValueError(
          "This QMetaObject was made by 'QMetaObject()' and holds no class. "
          "Ask an object for its 'metaObject()', or "
          "'QMetaObject.staticMetaObject' for that of a class.")
    return CuteMixin._getUglySide(self, **kwargs)

  def __copy__(self) -> QMetaObject:
    """
    Gives a new QMetaObject made by Qt's copy constructor: a C++ QMetaObject
    of its own, which Python owns, holding what this one holds.
    """
    return QMetaObject(self)

  def __deepcopy__(self, memo: dict) -> QMetaObject:
    """As '__copy__': C++ copies a QMetaObject whole."""
    return QMetaObject(self)

  @classmethod
  def __cast_as__(cls, value: Any) -> Any:
    """
    Gives the meta object a QMetaObject.SuperData stands for, where it is
    given in the place of a QMetaObject, as C++ converts a SuperData by
    Qt's 'const QMetaObject *QMetaObject::SuperData::operator const
    QMetaObject *() const' wherever a 'const QMetaObject *' is taken.
    worktoy asks this when a call gives something else than a QMetaObject
    where one is taken. Written by hand, on the hand ritual
    'ritual_cute_super_data_meta_object': the cute QMetaObject at the
    address Qt gives, the very meta object and no copy, as Qt's
    'inherits' compares addresses.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobject-superdata.html#operator const
    QMetaObject *

    Returns
    -------

    Any
      The QMetaObject, or 'NotImplemented' for anything but a SuperData,
      and for a SuperData standing for no meta object, where Qt is handed
      nothing: None is to be given there, where Qt takes it. A meta
      object of a class built on this one, as a QDBusMetaObject, which
      worktoy asks this of too, is given as it is.
    """
    if isinstance(value, cls):
      return value
    if not isinstance(value, QMetaObject.SuperData):
      return NotImplemented
    #  const QMetaObject *QMetaObject::SuperData::operator const QMetaObject
    #      *() const
    address = value.uglySide.call('ritual_cute_super_data_meta_object')
    found = cls._cuteAt(address)
    return NotImplemented if found is None else found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Makes one that holds no class, as Qt's 'QMetaObject::QMetaObject()'
    does. Qt reads the class of one without looking whether there is any, so
    every use of this one raises 'ValueError'; see '_getUglySide'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#QMetaObject
    """
    #  QMetaObject::QMetaObject()
    self.__holds_no_class__ = True

  @overload(THIS)
  def __init__(self, other: QMetaObject) -> None:
    """
    Calls Qt's 'QMetaObject::QMetaObject(const QMetaObject &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#QMetaObject

    Parameters
    ----------

    other : QMetaObject
      Passed on as a value: Qt reads the C++ QMetaObject, which stays
      Python's own.
    """
    #  QMetaObject::QMetaObject(const QMetaObject &other)
    self._noteCreation(QMetaObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObjectC1ERKS_', self._valueOf(other),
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

  @staticmethod
  @overload(type)
  def staticMetaObject(cls: type) -> QMetaObject:
    """
    Gives the meta-object moc wrote for a class or namespace, as Qt's
    template 'const QMetaObject *QMetaObject::staticMetaObject<const
    QMetaObject &MO>()' gives 'MO': 'staticMetaObject<
    QTimer::staticMetaObject>()' is 'staticMetaObject(QTimer)'. Written
    by hand: a template is no single function the generator can call.

    What it stands on
    -----------------

    - A QObject of Qt: the ritual of its method list
      ('ritual_method_list_QTimer'). A class of Python built on one, with
      signals, slots or class infos of its own: the extra method list
      made for it, as moc's of a class of C++; else that of the nearest
      cute class.
    - A class Qt marks 'Q_GADGET', as QLocale: the ritual of its
      meta-object; see MetaTypeExpert. A namespace Qt marks
      'Q_NAMESPACE', as 'Qt', is a package and no class: it is taken by
      the 'staticMetaObject' below this one.

    Parameters
    ----------

    cls : type
      The class.

    Returns
    -------

    QMetaObject
      The cute QMetaObject in front of Qt's, which lives as long as the
      program; Python owns nothing.

    Raises
    ------

    TypeError
      Qt has no meta-object of the class: it marks it neither 'Q_OBJECT'
      nor 'Q_GADGET' nor 'Q_NAMESPACE', or it is no class of Qt.
    """
    from ..cute import Signal
    from . import QObject
    if issubclass(cls, QObject):
      if '__qt_class__' not in vars(cls):
        return QMetaObject._keptForGood(Signal._findClassList(cls)[0])
      return QMetaObject._keptForGood(Signal._findQtMethodList(cls))
    qtName = vars(cls).get('__qt_class__', None)
    if isinstance(qtName, str):
      partName = cls._getPartName()
    else:
      infoSpec = """'%s' has no meta-object: it is no class of Qt."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    ritualName = 'ritual_method_list_%s' % qtName.replace('::', '_')
    if ritualName not in Rituals.getSigils(partName):
      infoSpec = """Qt has no meta-object of '%s': it marks it neither
      Q_OBJECT nor Q_GADGET nor Q_NAMESPACE."""
      raise TypeError(' '.join((infoSpec % qtName).split()))
    return QMetaObject._keptForGood(Rituals.callFrom(partName, ritualName))

  @staticmethod
  @overload(ModuleType)
  def staticMetaObject(namespace: ModuleType) -> QMetaObject:
    """
    Gives the meta-object moc wrote for a namespace Qt marks
    'Q_NAMESPACE', which cutienator makes a package, as 'Qt' of QtCore:
    'staticMetaObject(Qt)'. The package says the namespace it stands
    for in its '__qt_space__'; the package of a part stands for the
    namespace of its own name, as 'cutienator.QtRemoteObjects' for
    'QtRemoteObjects'. Written by hand, as the one taking a class.

    Raises
    ------

    TypeError
      The package is no namespace of Qt with a meta-object.
    """
    pieces = namespace.__name__.split('.')
    qtName = vars(namespace).get('__qt_space__', None)
    if len(pieces) < 2 or pieces[0] != 'cutienator' or not qtName:
      infoSpec = """'%s' is no namespace of Qt."""
      raise TypeError(' '.join((infoSpec % namespace.__name__).split()))
    partName = pieces[1]
    ritualName = 'ritual_method_list_%s' % qtName.replace('::', '_')
    if ritualName not in Rituals.getSigils(partName):
      infoSpec = """Qt has no meta-object of '%s': it marks it no
      Q_NAMESPACE."""
      raise TypeError(' '.join((infoSpec % qtName).split()))
    return QMetaObject._keptForGood(Rituals.callFrom(partName, ritualName))

  @classmethod
  def _keptForGood(cls, address: int) -> QMetaObject:
    """Gives the cute object standing for the meta-object of a class or
    namespace, which is there as long as the program runs, noted as such;
    see '__kept_for_good__'."""
    found = cls._cuteAt(address)
    found.__kept_for_good__ = True
    return found


#  Qt's 'QList<QMetaObject>': the list of QMetaObject, which
#  'QList[QMetaObject]' gives. It is made here, so that there is one as soon
#  as there can be a QMetaObject.
QList.createSpecialization(
    QMetaObject, 'value',
    make='ritual_list_make_QMetaObject',
    add='ritual_list_add_QMetaObject',
    size='ritual_list_size_QMetaObject',
    at='ritual_list_at_QMetaObject',
    drop='ritual_list_drop_QMetaObject',
)
