"""
QMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QHash, QList, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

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
  call so far, 43 names in all: 'className', 'superClass', 'inherits',
  'cast', 'tr', 'metaType', 'methodOffset', 'enumeratorOffset',
  'propertyOffset', 'classInfoOffset', 'constructorCount', 'methodCount',
  'enumeratorCount', 'propertyCount', 'classInfoCount', 'indexOfConstructor',
  'indexOfMethod', 'indexOfSignal', 'indexOfSlot', 'indexOfEnumerator',
  'indexOfProperty', 'indexOfClassInfo', 'constructor', 'method',
  'enumerator', 'property', 'classInfo', 'userProperty', 'checkConnectArgs',
  'normalizedSignature', 'normalizedType', 'connect', 'disconnect',
  'disconnectOne', 'connectSlotsByName', 'activate', 'invokeMethod',
  'newInstance', 'static_metacall', 'metacall', 'invokeMethodImpl',
  'newInstanceImpl', 'connectImpl'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QObject *QMetaObject::cast(const QObject *obj) const': takes
    in Python what 'QObject *QMetaObject::cast(QObject *obj) const' takes.
  - Qt's 'QMetaObject::~QMetaObject()': the destructor: Python removes its
    C++ QMetaObject by it, and has no other use for it.

  What has no ritual
  ------------------

  15 of the 69 functions Qt declares: 15 a template.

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
  - Each name of Qt's QMetaObject that has no cute function yet,
    'invokeMethodCallableHelper', 'staticMetaObject', holds a function that
    raises 'NotImplementedError', and its docstring says why.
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
    Python can call so far, 2 names in all: 'isConnected_helper', 'swap'. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's QMetaObject::Connection that Python can read are attributes, 1 in
    all: 'd_ptr'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaObject::Connection::~Connection()': the destructor: Python
      removes its C++ QMetaObject::Connection by it, and has no other use for
      it.
    - Qt's 'Connection &QMetaObject::Connection::operator=(const Connection
      &other)': assignment: Python binds a name and has no operator for it.
    - Qt's 'RestrictedBool QMetaObject::Connection::operator void
      *QMetaObject::Connection::*() const': an operator Python has no name
      for.
    - Qt's 'QMetaObject::Connection::Connection(Connection &&other)': takes a
      type Python has no way to hand over yet.
    - Qt's 'Connection &QMetaObject::Connection::operator=(Connection
      &&other)': assignment: Python binds a name and has no operator for it.
    - Qt's 'writes the data member void * QMetaObject::Connection::d_ptr': a
      data member of a type Python has no way to hand over yet.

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
    #  The data members of Qt's QMetaObject::Connection, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    d_ptr = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @d_ptr.GET
    def _getD_ptr(self) -> Optional[int]:
      """
      Reads Qt's data member 'void * QMetaObject::Connection::d_ptr'.
      """
      #  reads the data member void * QMetaObject::Connection::d_ptr
      return self.uglySide.call('ritual_get_11QMetaObject10Connection5d_ptr')

    def isConnected_helper(self) -> bool:
      """
      Calls Qt's 'bool QMetaObject::Connection::isConnected_helper() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-connection.html#isConnected_helper
      """
      #  bool QMetaObject::Connection::isConnected_helper() const
      return self.uglySide.call(
          'ritual_ZNK11QMetaObject10Connection18isConnected_helperEv',
      )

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
      Notes what was given, for Qt's
      'QMetaObject::Connection::Connection(const Connection &other)', which
      is called at the first use.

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

    @overload(object)
    def __init__(self, data: object) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObject::Connection::Connection(void *data)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-connection.html#Connection

      Parameters
      ----------

      data : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.
      """
      #  QMetaObject::Connection::Connection(void *data)
      data = self._memoryOf(data, None, True)
      self._noteCreation(QMetaObject.Connection, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaObject10ConnectionC1EPv', data[0],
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
          self._addressOf(other),
      )

  #  Qt's 'QList<QMetaObject::Connection>': the list of
  #  QMetaObject::Connection, which 'QList[Connection]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QMetaObject::Connection.
  QList.createSpecialization(
      Connection, 'value',
      make='ritual_list_make_QMetaObject__Connection',
      add='ritual_list_add_QMetaObject__Connection',
      size='ritual_list_size_QMetaObject__Connection',
      at='ritual_list_at_QMetaObject__Connection',
      drop='ritual_list_drop_QMetaObject__Connection',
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
    Python can read are attributes, 5 in all: 'stringdata', 'data',
    'static_metacall', 'metaTypes', 'extradata'; see the section 'NAMESPACE'.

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
    - Qt's 'writes the data member const QtPrivate::QMetaTypeInterface *const
      * QMetaObject::Data::metaTypes': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member void * QMetaObject::Data::extradata': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMetaObject::Data is created at the first use, not by
      'QMetaObject::Data(...)'.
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
    metaTypes = Field()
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

    @metaTypes.GET
    def _getMetaTypes(self) -> Optional[int]:
      """
      Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *const *
      QMetaObject::Data::metaTypes'.
      """
      #  reads the data member const QtPrivate::QMetaTypeInterface *const *
      #      QMetaObject::Data::metaTypes
      return self.uglySide.call('ritual_get_11QMetaObject4Data9metaTypes')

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
      Notes what was given, for Qt's 'QMetaObject::Data::Data(const
      QMetaObject::Data &other)', which is called at the first use.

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

    No function of Qt's QMetaObject::SuperData yet. It can be made from
    Python, in 4 ways; see '__init__'. The data members of Qt's
    QMetaObject::SuperData that Python can read are attributes, 1 in all:
    'direct'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaObject::SuperData::SuperData(std::nullptr_t a0)': takes in
      Python what 'QMetaObject::SuperData::SuperData()' takes.
    - Qt's 'const QMetaObject *QMetaObject::SuperData::operator->() const':
      an operator Python has no name for.
    - Qt's 'const QMetaObject *QMetaObject::SuperData::operator const
      QMetaObject *() const': an operator Python has no name for.
    - Qt's 'QMetaObject::SuperData::~SuperData()': the destructor: Python
      removes its C++ QMetaObject::SuperData by it, and has no other use for
      it.

    What has no ritual
    ------------------

    1 of the 9 functions Qt declares: 1 a template.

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
    - Each name of Qt's QMetaObject::SuperData that has no cute function yet,
      'link', holds a function that raises 'NotImplementedError', and its
      docstring says why.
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
          self._addressOf(value, 'QMetaObject'),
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
      Notes what was given, for Qt's 'QMetaObject::SuperData::SuperData(const
      QMetaObject *mo)', which is called at the first use.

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
          self._addressOf(mo, 'QMetaObject'),
      ))

    @overload(THIS)
    def __init__(self, other: QMetaObject.SuperData) -> None:
      """
      Notes what was given, for Qt's 'QMetaObject::SuperData::SuperData(const
      QMetaObject::SuperData &other)', which is called at the first use.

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

    @overload(int)
    def __init__(self, g: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObject::SuperData::SuperData(Getter g)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobject-superdata.html#SuperData

      Parameters
      ----------

      g : Optional[int]
        The address of a 'const QMetaObject *(*)()', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QMetaObject::SuperData::SuperData(Getter g)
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
    def link(*__, **_) -> Never:
      """
      Qt's 'QMetaObject::SuperData::link': a template: a pattern and no
      single function.
      """
      raise NotImplementedError(
          "'QMetaObject.SuperData.link' has no cute function yet. Qt's "
          "'QMetaObject::SuperData::link': a template: a pattern and no "
          "single function.")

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
    """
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
  def connect(
      sender: Optional[QObject],
      signal_index: int,
      receiver: Optional[QObject],
      method_index: int,
      type: int = 0,
  ) -> Tuple[Connection, int]:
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

    Returns
    -------

    Tuple[Connection, int]
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it. Then what Qt left in 'types'.
    """
    #  Connection QMetaObject::connect(const QObject *sender, int
    #      signal_index, const QObject *receiver, int method_index, int type,
    #      int *types)
    types = ctypes.c_int()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject7connectEPK7QObjectiS2_iiPi',
        CuteMixin._addressOf(sender, 'QObject'), signal_index,
        CuteMixin._addressOf(receiver, 'QObject'), method_index, type,
        ctypes.addressof(types),
    )
    given = QMetaObject.Connection._cuteOwning(address)
    return given, types.value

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
    #  bool QMetaObject::disconnect(const QObject *sender, int signal_index,
    #      const QObject *receiver, int method_index)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject10disconnectEPK7QObjectiS2_i',
        CuteMixin._addressOf(sender, 'QObject'), signal_index,
        CuteMixin._addressOf(receiver, 'QObject'), method_index,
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
    #  bool QMetaObject::disconnectOne(const QObject *sender, int
    #      signal_index, const QObject *receiver, int method_index)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject13disconnectOneEPK7QObjectiS2_i',
        CuteMixin._addressOf(sender, 'QObject'), signal_index,
        CuteMixin._addressOf(receiver, 'QObject'), method_index,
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
      object.
    """
    #  void QMetaObject::connectSlotsByName(QObject *o)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObject18connectSlotsByNameEP7QObject',
        CuteMixin._addressOf(o, 'QObject'),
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
        CuteMixin._addressOf(sender, 'QObject'), signal_index, argv[0],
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
        CuteMixin._addressOf(sender, 'QObject'), CuteMixin._addressOf(a1,
        'QMetaObject'), local_signal_index, argv[0],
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
        CuteMixin._addressOf(sender, 'QObject'), signal_offset,
        local_signal_index, argv[0],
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
        CuteMixin._addressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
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
        CuteMixin._addressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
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
        CuteMixin._addressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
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
        CuteMixin._addressOf(obj, 'QObject'), CuteMixin._bytesOf(member),
        CuteMixin._valueOf(val0), CuteMixin._valueOf(val1),
        CuteMixin._valueOf(val2), CuteMixin._valueOf(val3),
        CuteMixin._valueOf(val4), CuteMixin._valueOf(val5),
        CuteMixin._valueOf(val6), CuteMixin._valueOf(val7),
        CuteMixin._valueOf(val8), CuteMixin._valueOf(val9),
    )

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
        CuteMixin._addressOf(object, 'QObject'), cl.value, idx, argv[0],
    )

  @staticmethod
  @overload(QObject, str, Qt.ConnectionType, int, object, object, object)
  @overload(
      QObject, NoneType, Qt.ConnectionType, int, object, object, object,
  )
  @overload(NoneType, str, Qt.ConnectionType, int, object, object, object)
  @overload(
      NoneType, NoneType, Qt.ConnectionType, int, object, object, object,
  )
  def invokeMethodImpl(
      object: Optional[QObject],
      member: Optional[str],
      type: Qt.ConnectionType,
      parameterCount: int,
      parameters: object,
      names: object,
      metaTypes: object,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::invokeMethodImpl(QObject *object, const
    char *member, Qt::ConnectionType type, qsizetype parameterCount, const
    void *const *parameters, const char *const *names, const
    QtPrivate::QMetaTypeInterface *const *metaTypes)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#invokeMethodImpl

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    type : Qt.ConnectionType
      Passed on as its number.

    parameterCount : int
      Passed on as it is.

    parameters : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    names : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of texts,
      each a str or bytes, is passed on as the addresses of the texts, each
      ending in a zero byte. An int is taken as an address and passed on as
      it is, and None as no address.

    metaTypes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  bool QMetaObject::invokeMethodImpl(QObject *object, const char
    #      *member, Qt::ConnectionType type, qsizetype parameterCount, const
    #      void *const *parameters, const char *const *names, const
    #      QtPrivate::QMetaTypeInterface *const *metaTypes)
    parameters = CuteMixin._memoryOf(parameters, ctypes.c_void_p, False)
    names = CuteMixin._memoryOf(names, ctypes.c_char_p, False)
    metaTypes = CuteMixin._memoryOf(metaTypes, ctypes.c_void_p, False)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject16invokeMethodImplEP7QObjectPKcN2Qt14Connect'
        'ionTypeExPKPKvPKS3_PKPKN9QtPrivate18QMetaTypeInterfaceE',
        CuteMixin._addressOf(object, 'QObject'), CuteMixin._bytesOf(member),
        type.value, parameterCount, parameters[0], names[0], metaTypes[0],
    )

  @staticmethod
  @overload(
      QObject, WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType, int,
      object, object, object,
  )
  @overload(
      NoneType, WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType, int,
      object, object, object,
  )
  def invokeMethodImpl(
      object: Optional[QObject],
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      type: Qt.ConnectionType,
      parameterCount: int,
      params: object,
      names: object,
      metaTypes: object,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaObject::invokeMethodImpl(QObject *object,
    QtPrivate::QSlotObjectBase *slotObj, Qt::ConnectionType type, qsizetype
    parameterCount, const void *const *params, const char *const *names,
    const QtPrivate::QMetaTypeInterface *const *metaTypes)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#invokeMethodImpl

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.ConnectionType
      Passed on as its number.

    parameterCount : int
      Passed on as it is.

    params : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    names : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of texts,
      each a str or bytes, is passed on as the addresses of the texts, each
      ending in a zero byte. An int is taken as an address and passed on as
      it is, and None as no address.

    metaTypes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  bool QMetaObject::invokeMethodImpl(QObject *object,
    #      QtPrivate::QSlotObjectBase *slotObj, Qt::ConnectionType type,
    #      qsizetype parameterCount, const void *const *params, const char
    #      *const *names, const QtPrivate::QMetaTypeInterface *const
    #      *metaTypes)
    params = CuteMixin._memoryOf(params, ctypes.c_void_p, False)
    names = CuteMixin._memoryOf(names, ctypes.c_char_p, False)
    metaTypes = CuteMixin._memoryOf(metaTypes, ctypes.c_void_p, False)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject16invokeMethodImplEP7QObjectPN9QtPrivate15QS'
        'lotObjectBaseEN2Qt14ConnectionTypeExPKPKvPKPKcPKPKNS2_18QMetaTypeI'
        'nterfaceE',
        CuteMixin._addressOf(object, 'QObject'),
        CuteMixin._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
        type.value, parameterCount, params[0], names[0], metaTypes[0],
    )

  @staticmethod
  @overload(QList[WAIT['QMetaObject']], object, object, object)
  def newInstanceImpl(
      mobj: QList[QMetaObject],
      parameters: object,
      typeNames: object,
      metaTypes: object,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QMetaObject::newInstanceImpl(const
    QList<QMetaObject> &mobj, const void **parameters, const char
    **typeNames, const QtPrivate::QMetaTypeInterface **metaTypes)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#newInstanceImpl

    Parameters
    ----------

    mobj : QList[QMetaObject]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    parameters : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    typeNames : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    metaTypes : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QMetaObject::newInstanceImpl(const QList<QMetaObject> &mobj,
    #      const void **parameters, const char **typeNames, const
    #      QtPrivate::QMetaTypeInterface **metaTypes)
    parameters = CuteMixin._memoryOf(parameters, ctypes.c_void_p, True)
    typeNames = CuteMixin._memoryOf(typeNames, ctypes.c_void_p, True)
    metaTypes = CuteMixin._memoryOf(metaTypes, ctypes.c_void_p, True)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_listed_ZN11QMetaObject15newInstanceImplEPKS_xPPKvPPKcPPKN9Q'
        'tPrivate18QMetaTypeInterfaceE',
        CuteMixin._valueOf(mobj), parameters[0], typeNames[0], metaTypes[0],
    )
    from . import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(
      QObject, QMetaMethod, QObject, object,
      WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType,
  )
  @overload(
      QObject, QMetaMethod, QObject, object, NoneType, Qt.ConnectionType,
  )
  @overload(
      QObject, QMetaMethod, NoneType, object,
      WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType,
  )
  @overload(
      QObject, QMetaMethod, NoneType, object, NoneType, Qt.ConnectionType,
  )
  @overload(
      NoneType, QMetaMethod, QObject, object,
      WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType,
  )
  @overload(
      NoneType, QMetaMethod, QObject, object, NoneType, Qt.ConnectionType,
  )
  @overload(
      NoneType, QMetaMethod, NoneType, object,
      WAIT['QtPrivate.QSlotObjectBase'], Qt.ConnectionType,
  )
  @overload(
      NoneType, QMetaMethod, NoneType, object, NoneType, Qt.ConnectionType,
  )
  def connectImpl(
      sender: Optional[QObject],
      signal: QMetaMethod,
      receiver: Optional[QObject],
      slotPtr: object,
      slot: Optional[QtPrivate.QSlotObjectBase],
      type: Qt.ConnectionType,
  ) -> Connection:
    """
    Calls Qt's 'QMetaObject::Connection QMetaObject::connectImpl(const
    QObject *sender, const QMetaMethod &signal, const QObject *receiver, void
    **slotPtr, QtPrivate::QSlotObjectBase *slot, Qt::ConnectionType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#connectImpl

    Parameters
    ----------

    sender : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    slot : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Qt.ConnectionType
      Passed on as its number.

    Returns
    -------

    Connection
      A new cute QMetaObject::Connection around the copy Qt gave back. Python
      owns it.
    """
    #  QMetaObject::Connection QMetaObject::connectImpl(const QObject
    #      *sender, const QMetaMethod &signal, const QObject *receiver, void
    #      **slotPtr, QtPrivate::QSlotObjectBase *slot, Qt::ConnectionType
    #      type)
    slotPtr = CuteMixin._memoryOf(slotPtr, ctypes.c_void_p, True)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaObject11connectImplEPK7QObjectRK11QMetaMethodS2_PP'
        'vPN9QtPrivate15QSlotObjectBaseEN2Qt14ConnectionTypeE',
        CuteMixin._addressOf(sender, 'QObject'), CuteMixin._valueOf(signal),
        CuteMixin._addressOf(receiver, 'QObject'), slotPtr[0],
        CuteMixin._addressOf(slot, 'QtPrivate::QSlotObjectBase'), type.value,
    )
    return QMetaObject.Connection._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaObject'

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
    chars = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject9classNameEv',
    )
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject10superClassEv',
    )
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject8inheritsEPKS_',
        self._addressOf(metaObject, 'QMetaObject'),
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject4castEP7QObject',
        self._addressOf(obj, 'QObject'),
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject2trEPKcS1_i',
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject8metaTypeEv',
    )
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def methodOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::methodOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#methodOffset
    """
    #  int QMetaObject::methodOffset() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject12methodOffsetEv',
    )

  def enumeratorOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::enumeratorOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#enumeratorOffset
    """
    #  int QMetaObject::enumeratorOffset() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject16enumeratorOffsetEv',
    )

  def propertyOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::propertyOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#propertyOffset
    """
    #  int QMetaObject::propertyOffset() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject14propertyOffsetEv',
    )

  def classInfoOffset(self) -> int:
    """
    Calls Qt's 'int QMetaObject::classInfoOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#classInfoOffset
    """
    #  int QMetaObject::classInfoOffset() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject15classInfoOffsetEv',
    )

  def constructorCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::constructorCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#constructorCount
    """
    #  int QMetaObject::constructorCount() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject16constructorCountEv',
    )

  def methodCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::methodCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#methodCount
    """
    #  int QMetaObject::methodCount() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject11methodCountEv',
    )

  def enumeratorCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::enumeratorCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#enumeratorCount
    """
    #  int QMetaObject::enumeratorCount() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject15enumeratorCountEv',
    )

  def propertyCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::propertyCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#propertyCount
    """
    #  int QMetaObject::propertyCount() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject13propertyCountEv',
    )

  def classInfoCount(self) -> int:
    """
    Calls Qt's 'int QMetaObject::classInfoCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#classInfoCount
    """
    #  int QMetaObject::classInfoCount() const
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject14classInfoCountEv',
    )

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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject18indexOfConstructorEPKc',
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject13indexOfMethodEPKc',
        self._bytesOf(method),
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject13indexOfSignalEPKc',
        self._bytesOf(signal),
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject11indexOfSlotEPKc',
        self._bytesOf(slot),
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject17indexOfEnumeratorEPKc',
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject15indexOfPropertyEPKc',
        self._bytesOf(name),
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
    return self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject16indexOfClassInfoEPKc',
        self._bytesOf(name),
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject11constructorEi', index,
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject6methodEi', index,
    )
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject10enumeratorEi', index,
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject8propertyEi', index,
    )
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject9classInfoEi', index,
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
    address = self._callAs(
        'QMetaObject', 'ritual_ZNK11QMetaObject12userPropertyEv',
    )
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
    address = self._callAs(
        'QMetaObject',
        'ritual_ZNK11QMetaObject11newInstanceE16QGenericArgumentS0_S0_S0_S0'
        '_S0_S0_S0_S0_S0_',
        self._valueOf(val0), self._valueOf(val1), self._valueOf(val2),
        self._valueOf(val3), self._valueOf(val4), self._valueOf(val5),
        self._valueOf(val6), self._valueOf(val7), self._valueOf(val8),
        self._valueOf(val9),
    )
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
    return self._callAs(
        'QMetaObject',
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

  def __copy__(self) -> QMetaObject:
    """
    Gives a new QMetaObject made by Qt's copy constructor: a C++ QMetaObject
    of its own, which Python owns, holding what this one holds.
    """
    return QMetaObject(self)

  def __deepcopy__(self, memo: dict) -> QMetaObject:
    """As '__copy__': C++ copies a QMetaObject whole."""
    return QMetaObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaObject::QMetaObject()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#QMetaObject
    """
    #  QMetaObject::QMetaObject()
    self._noteCreation(QMetaObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaObject) -> None:
    """
    Notes what was given, for Qt's 'QMetaObject::QMetaObject(const
    QMetaObject &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobject.html#QMetaObject

    Parameters
    ----------

    other : QMetaObject
      Passed on as a value: Qt reads the C++ QMetaObject, which stays
      Python's own.
    """
    #  QMetaObject::QMetaObject(const QMetaObject &other)
    self._noteCreation(QMetaObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaObjectC1ERKS_',
        self._valueOf(other, 'QMetaObject'),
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

  @staticmethod
  def invokeMethodCallableHelper(*__, **_) -> Never:
    """
    Qt's 'QMetaObject::invokeMethodCallableHelper': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QMetaObject.invokeMethodCallableHelper' has no cute function yet. "
        "Qt's 'QMetaObject::invokeMethodCallableHelper': a template: a "
        "pattern and no single function.")

  @staticmethod
  def staticMetaObject(*__, **_) -> Never:
    """
    Qt's 'QMetaObject::staticMetaObject': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QMetaObject.staticMetaObject' has no cute function yet. Qt's "
        "'QMetaObject::staticMetaObject': a template: a pattern and no "
        "single function.")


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


#  Qt's 'QHash<QString, QMetaObject *>', which 'QHash[str, QMetaObject]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QHash.createSpecialization(
    str, QMetaObject, 'address',
    make='ritual_map_make_QHash_QString_QMetaObject_ptr',
    put='ritual_map_put_QHash_QString_QMetaObject_ptr',
    size='ritual_map_size_QHash_QString_QMetaObject_ptr',
    key='ritual_map_key_QHash_QString_QMetaObject_ptr',
    value='ritual_map_value_QHash_QString_QMetaObject_ptr',
    has='ritual_map_has_QHash_QString_QMetaObject_ptr',
    get='ritual_map_get_QHash_QString_QMetaObject_ptr',
    drop='ritual_map_drop_QHash_QString_QMetaObject_ptr',
)
