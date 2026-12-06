"""
QMetaMethod binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost, save
#  'fromSignal', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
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
from . import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

  from . import QByteArray, QByteArrayView, QGenericArgument
  from . import QGenericReturnArgument, QMetaObject, QMetaType, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGenericArgument = WAIT['QGenericArgument']
  QGenericReturnArgument = WAIT['QGenericReturnArgument']
  QMetaObject = WAIT['QMetaObject']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaMethod(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaMethod: a plain Python object standing in front
  of one C++ QMetaMethod.

  C++ hands a QMetaMethod around as a copy, so every C++ QMetaMethod behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaMethod that has a ritual and that Python can
  call so far, 31 names in all: 'methodSignature', 'name', 'nameView',
  'typeName', 'returnType', 'returnMetaType', 'parameterCount',
  'parameterType', 'parameterMetaType', 'getParameterTypes',
  'parameterTypes', 'parameterTypeName', 'parameterNames', 'tag', 'access',
  'methodType', 'attributes', 'methodIndex', 'relativeMethodIndex',
  'revision', 'isConst', 'enclosingMetaObject', 'invoke', 'invokeOnGadget',
  'isValid', 'invokeImpl', 'fromSignalImpl', 'fromRelativeMethodIndex',
  'fromRelativeConstructorIndex', '__eq__', '__ne__'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QMetaMethod
  that Python can read are attributes, 2 in all: 'mobj', 'data'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaMethod::~QMetaMethod()': the destructor: Python removes its
    C++ QMetaMethod by it, and has no other use for it.

  What has no ritual
  ------------------

  7 of the 46 functions Qt declares: 7 a template.

  What to expect
  --------------

  - The C++ QMetaMethod is created at the first use, not by
    'QMetaMethod(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaMethod back gives a copy the ritual made for
    Python, in a new cute QMetaMethod.
  - Qt's template taking its type from an argument, 'fromSignal', is
    written by hand, in Python and on no ritual: the signal of C++, as
    '&QTimer::timeout', is the signal of the cute class, so
    'QMetaMethod.fromSignal(QTimer.timeout)'; it is found by its name in
    the meta-object of its class. Of a signal with several forms it gives
    the first one Qt declares. What is no signal is refused with
    'TypeException'.
  """

  #  The enums Qt writes inside QMetaMethod, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Access(CuteNum):
    """
    The enum 'QMetaMethod::Access' of Qt, with the 3 names Qt gives in it.
    """

    Private = Kee[int](0)
    Protected = Kee[int](1)
    Public = Kee[int](2)

  class Attributes(CuteNum):
    """
    The enum 'QMetaMethod::Attributes' of Qt, with the 3 names Qt gives in
    it.
    """

    Compatibility = Kee[int](1)
    Cloned = Kee[int](2)
    Scriptable = Kee[int](4)

  class MethodType(CuteNum):
    """
    The enum 'QMetaMethod::MethodType' of Qt, with the 4 names Qt gives in
    it.
    """

    Method = Kee[int](0)
    Signal = Kee[int](1)
    Slot = Kee[int](2)
    Constructor = Kee[int](3)

  #  The classes Qt writes inside QMetaMethod, each a class in here as in
  #  C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaMethod::Data: a plain Python object standing
    in front of one C++ QMetaMethod::Data.

    C++ hands a QMetaMethod::Data around as a copy, so every C++
    QMetaMethod::Data behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QMetaMethod::Data that has a ritual and that
    Python can call so far, 7 names in all: 'name', 'argc', 'parameters',
    'tag', 'flags', 'metaTypeOffset', '__eq__'. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's QMetaMethod::Data
    that Python can read are attributes, 1 in all: 'd'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaMethod::Data::~Data()': the destructor: Python removes its
      C++ QMetaMethod::Data by it, and has no other use for it.
    - Qt's 'writes the data member const uint * QMetaMethod::Data::d': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMetaMethod::Data is created at the first use, not by
      'QMetaMethod::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaMethod::Data back gives a copy the ritual made
      for Python, in a new cute QMetaMethod::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaMethod::Data'

    #  Qt's '~QMetaMethod::Data()'. Naming it makes this a value class:
    #  Python owns every C++ QMetaMethod::Data behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QMetaMethod4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaMethod::Data, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @d.GET
    def _getD(self) -> Optional[int]:
      """
      Reads Qt's data member 'const uint * QMetaMethod::Data::d'.
      """
      #  reads the data member const uint * QMetaMethod::Data::d
      return self.uglySide.call('ritual_get_11QMetaMethod4Data1d')

    def name(self) -> int:
      """
      Calls Qt's 'uint QMetaMethod::Data::name() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#name
      """
      #  uint QMetaMethod::Data::name() const
      return self.uglySide.call('ritual_ZNK11QMetaMethod4Data4nameEv')

    def argc(self) -> int:
      """
      Calls Qt's 'uint QMetaMethod::Data::argc() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#argc
      """
      #  uint QMetaMethod::Data::argc() const
      return self.uglySide.call('ritual_ZNK11QMetaMethod4Data4argcEv')

    def parameters(self) -> int:
      """
      Calls Qt's 'uint QMetaMethod::Data::parameters() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#parameters
      """
      #  uint QMetaMethod::Data::parameters() const
      return self.uglySide.call('ritual_ZNK11QMetaMethod4Data10parametersEv')

    def tag(self) -> int:
      """
      Calls Qt's 'uint QMetaMethod::Data::tag() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#tag
      """
      #  uint QMetaMethod::Data::tag() const
      return self.uglySide.call('ritual_ZNK11QMetaMethod4Data3tagEv')

    def flags(self) -> int:
      """
      Calls Qt's 'uint QMetaMethod::Data::flags() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#flags
      """
      #  uint QMetaMethod::Data::flags() const
      return self.uglySide.call('ritual_ZNK11QMetaMethod4Data5flagsEv')

    def metaTypeOffset(self) -> int:
      """
      Calls Qt's 'uint QMetaMethod::Data::metaTypeOffset() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetamethod-data.html#metaTypeOffset
      """
      #  uint QMetaMethod::Data::metaTypeOffset() const
      return self.uglySide.call(
          'ritual_ZNK11QMetaMethod4Data14metaTypeOffsetEv',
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

    def __copy__(self) -> Data:
      """
      Gives a new QMetaMethod::Data made by Qt's copy constructor: a C++
      QMetaMethod::Data of its own, which Python owns, holding what this one
      holds.
      """
      return QMetaMethod.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QMetaMethod::Data whole."""
      return QMetaMethod.Data(self)

    @overload(THIS)
    def __eq__(self, other: QMetaMethod.Data) -> bool:
      """
      Calls Qt's 'bool QMetaMethod::Data::operator==(const Data &other)
      const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#operator==

      Parameters
      ----------

      other : QMetaMethod.Data
        Passed on as a value: Qt reads the C++ QMetaMethod::Data, which stays
        Python's own.
      """
      #  bool QMetaMethod::Data::operator==(const Data &other) const
      return self.uglySide.call(
          'ritual_ZNK11QMetaMethod4DataeqERKS0_', self._valueOf(other),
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
      Notes what was given, for Qt's 'QMetaMethod::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#Data
      """
      #  QMetaMethod::Data::Data()
      self._noteCreation(QMetaMethod.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaMethod4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMetaMethod.Data) -> None:
      """
      Notes what was given, for Qt's 'QMetaMethod::Data::Data(const
      QMetaMethod::Data &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetamethod-data.html#Data

      Parameters
      ----------

      other : QMetaMethod.Data
        Passed on as a value: Qt reads the C++ QMetaMethod::Data, which stays
        Python's own.
      """
      #  QMetaMethod::Data::Data(const QMetaMethod::Data &other)
      self._noteCreation(QMetaMethod.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QMetaMethod4DataC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, object, Qt.ConnectionType, int, object, object, object)
  def invokeImpl(
      self_: QMetaMethod,
      target: object,
      connectionType: Qt.ConnectionType,
      paramCount: int,
      parameters: object,
      typeNames: object,
      metaTypes: object,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaMethod::invokeImpl(QMetaMethod self_, void *target,
    Qt::ConnectionType a2, qsizetype paramCount, const void *const
    *parameters, const char *const *typeNames, const
    QtPrivate::QMetaTypeInterface *const *metaTypes)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#invokeImpl

    Parameters
    ----------

    self_ : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    connectionType : Qt.ConnectionType
      Passed on as its number.

    paramCount : int
      Passed on as it is.

    parameters : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    typeNames : object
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
    #  bool QMetaMethod::invokeImpl(QMetaMethod self_, void *target,
    #      Qt::ConnectionType a2, qsizetype paramCount, const void *const
    #      *parameters, const char *const *typeNames, const
    #      QtPrivate::QMetaTypeInterface *const *metaTypes)
    target = CuteMixin._memoryOf(target, None, True)
    parameters = CuteMixin._memoryOf(parameters, ctypes.c_void_p, False)
    typeNames = CuteMixin._memoryOf(typeNames, ctypes.c_char_p, False)
    metaTypes = CuteMixin._memoryOf(metaTypes, ctypes.c_void_p, False)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaMethod10invokeImplES_PvN2Qt14ConnectionTypeExPKPKv'
        'PKPKcPKPKN9QtPrivate18QMetaTypeInterfaceE',
        CuteMixin._valueOf(self_), target[0], connectionType.value,
        paramCount, parameters[0], typeNames[0], metaTypes[0],
    )

  @staticmethod
  @overload(QMetaObject, object)
  @overload(NoneType, object)
  def fromSignalImpl(
      metaObject: Optional[QMetaObject],
      signal: object,
  ) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QMetaMethod::fromSignalImpl(const QMetaObject
    *a0, void **a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#fromSignalImpl

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signal : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QMetaMethod::fromSignalImpl(const QMetaObject *a0, void
    #      **a1)
    signal = CuteMixin._memoryOf(signal, ctypes.c_void_p, True)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaMethod14fromSignalImplEPK11QMetaObjectPPv',
        CuteMixin._addressOf(metaObject, 'QMetaObject'), signal[0],
    )
    return QMetaMethod._cuteOwning(address)

  @staticmethod
  @overload(QMetaObject, int)
  @overload(NoneType, int)
  def fromRelativeMethodIndex(
      mobj: Optional[QMetaObject],
      index: int,
  ) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QMetaMethod::fromRelativeMethodIndex(const
    QMetaObject *mobj, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetamethod.html#fromRelativeMethodIndex

    Parameters
    ----------

    mobj : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QMetaMethod::fromRelativeMethodIndex(const QMetaObject
    #      *mobj, int index)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaMethod23fromRelativeMethodIndexEPK11QMetaObjecti',
        CuteMixin._addressOf(mobj, 'QMetaObject'), index,
    )
    return QMetaMethod._cuteOwning(address)

  @staticmethod
  @overload(QMetaObject, int)
  @overload(NoneType, int)
  def fromRelativeConstructorIndex(
      mobj: Optional[QMetaObject],
      index: int,
  ) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QMetaMethod::fromRelativeConstructorIndex(const
    QMetaObject *mobj, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetamethod.html#fromRelativeConstructorIndex

    Parameters
    ----------

    mobj : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QMetaMethod::fromRelativeConstructorIndex(const
    #      QMetaObject *mobj, int index)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN11QMetaMethod28fromRelativeConstructorIndexEPK11QMetaObje'
        'cti',
        CuteMixin._addressOf(mobj, 'QMetaObject'), index,
    )
    return QMetaMethod._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaMethod'

  #  Qt's '~QMetaMethod()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaMethod behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QMetaMethodD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaMethod, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  mobj = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.GET
  def _getMobj(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject * QMetaMethod::mobj'.
    """
    #  reads the data member const QMetaObject * QMetaMethod::mobj
    address = self.uglySide.call('ritual_get_11QMetaMethod4mobj')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @data.GET
  def _getData(self) -> Data:
    """
    Reads Qt's data member 'QMetaMethod::Data QMetaMethod::data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMetaMethod. It keeps this object alive while it is held.
    """
    #  reads the data member Data QMetaMethod::data
    address = self.uglySide.call('ritual_get_11QMetaMethod4data')
    return QMetaMethod.Data._cuteInside(address, self)

  def methodSignature(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMetaMethod::methodSignature() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#methodSignature

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMetaMethod::methodSignature() const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaMethod15methodSignatureEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMetaMethod::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#name

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMetaMethod::name() const
    address = self.uglySide.call('ritual_ZNK11QMetaMethod4nameEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def nameView(self) -> QByteArrayView:
    """
    Calls Qt's 'QByteArrayView QMetaMethod::nameView() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#nameView

    Returns
    -------

    QByteArrayView
      A new cute QByteArrayView around the copy Qt gave back. Python owns it.
    """
    #  QByteArrayView QMetaMethod::nameView() const
    address = self.uglySide.call('ritual_ZNK11QMetaMethod8nameViewEv')
    from . import QByteArrayView
    return QByteArrayView._cuteOwning(address)

  def typeName(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaMethod::typeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#typeName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaMethod::typeName() const
    chars = self.uglySide.call('ritual_ZNK11QMetaMethod8typeNameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def returnType(self) -> int:
    """
    Calls Qt's 'int QMetaMethod::returnType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#returnType
    """
    #  int QMetaMethod::returnType() const
    return self.uglySide.call('ritual_ZNK11QMetaMethod10returnTypeEv')

  def returnMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaMethod::returnMetaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#returnMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaMethod::returnMetaType() const
    address = self.uglySide.call('ritual_ZNK11QMetaMethod14returnMetaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def parameterCount(self) -> int:
    """
    Calls Qt's 'int QMetaMethod::parameterCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#parameterCount
    """
    #  int QMetaMethod::parameterCount() const
    return self.uglySide.call('ritual_ZNK11QMetaMethod14parameterCountEv')

  @overload(int)
  def parameterType(self, index: int) -> int:
    """
    Calls Qt's 'int QMetaMethod::parameterType(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#parameterType

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QMetaMethod::parameterType(int index) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod13parameterTypeEi', index,
    )

  @overload(int)
  def parameterMetaType(self, index: int) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaMethod::parameterMetaType(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#parameterMetaType

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaMethod::parameterMetaType(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaMethod17parameterMetaTypeEi', index,
    )
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def parameterTypes(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QMetaMethod::parameterTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#parameterTypes

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QMetaMethod::parameterTypes() const
    address = self.uglySide.call('ritual_ZNK11QMetaMethod14parameterTypesEv')
    from . import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @overload(int)
  def parameterTypeName(self, index: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMetaMethod::parameterTypeName(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#parameterTypeName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMetaMethod::parameterTypeName(int index) const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaMethod17parameterTypeNameEi', index,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def parameterNames(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QMetaMethod::parameterNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#parameterNames

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QMetaMethod::parameterNames() const
    address = self.uglySide.call('ritual_ZNK11QMetaMethod14parameterNamesEv')
    from . import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def tag(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaMethod::tag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#tag

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaMethod::tag() const
    chars = self.uglySide.call('ritual_ZNK11QMetaMethod3tagEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def access(self) -> Access:
    """
    Calls Qt's 'Access QMetaMethod::access() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#access

    Returns
    -------

    Access
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Access(number)' gives.
    """
    #  Access QMetaMethod::access() const
    return QMetaMethod.Access(self.uglySide.call(
        'ritual_ZNK11QMetaMethod6accessEv',
    ))

  def methodType(self) -> MethodType:
    """
    Calls Qt's 'MethodType QMetaMethod::methodType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#methodType

    Returns
    -------

    MethodType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MethodType(number)'
      gives.
    """
    #  MethodType QMetaMethod::methodType() const
    return QMetaMethod.MethodType(self.uglySide.call(
        'ritual_ZNK11QMetaMethod10methodTypeEv',
    ))

  def attributes(self) -> int:
    """
    Calls Qt's 'int QMetaMethod::attributes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#attributes
    """
    #  int QMetaMethod::attributes() const
    return self.uglySide.call('ritual_ZNK11QMetaMethod10attributesEv')

  def methodIndex(self) -> int:
    """
    Calls Qt's 'int QMetaMethod::methodIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#methodIndex
    """
    #  int QMetaMethod::methodIndex() const
    return self.uglySide.call('ritual_ZNK11QMetaMethod11methodIndexEv')

  def relativeMethodIndex(self) -> int:
    """
    Calls Qt's 'int QMetaMethod::relativeMethodIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetamethod.html#relativeMethodIndex
    """
    #  int QMetaMethod::relativeMethodIndex() const
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod19relativeMethodIndexEv',
    )

  def revision(self) -> int:
    """
    Calls Qt's 'int QMetaMethod::revision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#revision
    """
    #  int QMetaMethod::revision() const
    return self.uglySide.call('ritual_ZNK11QMetaMethod8revisionEv')

  def isConst(self) -> bool:
    """
    Calls Qt's 'bool QMetaMethod::isConst() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#isConst
    """
    #  bool QMetaMethod::isConst() const
    return self.uglySide.call('ritual_ZNK11QMetaMethod7isConstEv')

  def enclosingMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaMethod::enclosingMetaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetamethod.html#enclosingMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaMethod::enclosingMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK11QMetaMethod19enclosingMetaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(
      QObject, Qt.ConnectionType, QGenericReturnArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  @overload(
      NoneType, Qt.ConnectionType, QGenericReturnArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument,
  )
  def invoke(
      self,
      object: Optional[QObject],
      connectionType: Qt.ConnectionType,
      returnValue: QGenericReturnArgument,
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
    Calls Qt's 'bool QMetaMethod::invoke(QObject *object, Qt::ConnectionType
    connectionType, QGenericReturnArgument returnValue, QGenericArgument
    val0, QGenericArgument val1, QGenericArgument val2, QGenericArgument
    val3, QGenericArgument val4, QGenericArgument val5, QGenericArgument
    val6, QGenericArgument val7, QGenericArgument val8, QGenericArgument
    val9) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#invoke

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    connectionType : Qt.ConnectionType
      Passed on as its number.

    returnValue : QGenericReturnArgument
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
    #  bool QMetaMethod::invoke(QObject *object, Qt::ConnectionType
    #      connectionType, QGenericReturnArgument returnValue,
    #      QGenericArgument val0, QGenericArgument val1, QGenericArgument
    #      val2, QGenericArgument val3, QGenericArgument val4,
    #      QGenericArgument val5, QGenericArgument val6, QGenericArgument
    #      val7, QGenericArgument val8, QGenericArgument val9) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod6invokeEP7QObjectN2Qt14ConnectionTypeE22QGe'
        'nericReturnArgument16QGenericArgumentS5_S5_S5_S5_S5_S5_S5_S5_S5_',
        self._addressOf(object, 'QObject'), connectionType.value,
        self._valueOf(returnValue), self._valueOf(val0), self._valueOf(val1),
        self._valueOf(val2), self._valueOf(val3), self._valueOf(val4),
        self._valueOf(val5), self._valueOf(val6), self._valueOf(val7),
        self._valueOf(val8), self._valueOf(val9),
    )

  @overload(
      QObject, QGenericReturnArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, QGenericReturnArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  def invoke(
      self,
      object: Optional[QObject],
      returnValue: QGenericReturnArgument,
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
    Calls Qt's 'bool QMetaMethod::invoke(QObject *object,
    QGenericReturnArgument returnValue, QGenericArgument val0,
    QGenericArgument val1, QGenericArgument val2, QGenericArgument val3,
    QGenericArgument val4, QGenericArgument val5, QGenericArgument val6,
    QGenericArgument val7, QGenericArgument val8, QGenericArgument val9)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#invoke

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    returnValue : QGenericReturnArgument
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
    #  bool QMetaMethod::invoke(QObject *object, QGenericReturnArgument
    #      returnValue, QGenericArgument val0, QGenericArgument val1,
    #      QGenericArgument val2, QGenericArgument val3, QGenericArgument
    #      val4, QGenericArgument val5, QGenericArgument val6,
    #      QGenericArgument val7, QGenericArgument val8, QGenericArgument
    #      val9) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod6invokeEP7QObject22QGenericReturnArgument16'
        'QGenericArgumentS3_S3_S3_S3_S3_S3_S3_S3_S3_',
        self._addressOf(object, 'QObject'), self._valueOf(returnValue),
        self._valueOf(val0), self._valueOf(val1), self._valueOf(val2),
        self._valueOf(val3), self._valueOf(val4), self._valueOf(val5),
        self._valueOf(val6), self._valueOf(val7), self._valueOf(val8),
        self._valueOf(val9),
    )

  @overload(
      QObject, Qt.ConnectionType, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, Qt.ConnectionType, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  def invoke(
      self,
      object: Optional[QObject],
      connectionType: Qt.ConnectionType,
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
    Calls Qt's 'bool QMetaMethod::invoke(QObject *object, Qt::ConnectionType
    connectionType, QGenericArgument val0, QGenericArgument val1,
    QGenericArgument val2, QGenericArgument val3, QGenericArgument val4,
    QGenericArgument val5, QGenericArgument val6, QGenericArgument val7,
    QGenericArgument val8, QGenericArgument val9) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#invoke

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    connectionType : Qt.ConnectionType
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
    #  bool QMetaMethod::invoke(QObject *object, Qt::ConnectionType
    #      connectionType, QGenericArgument val0, QGenericArgument val1,
    #      QGenericArgument val2, QGenericArgument val3, QGenericArgument
    #      val4, QGenericArgument val5, QGenericArgument val6,
    #      QGenericArgument val7, QGenericArgument val8, QGenericArgument
    #      val9) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod6invokeEP7QObjectN2Qt14ConnectionTypeE16QGe'
        'nericArgumentS4_S4_S4_S4_S4_S4_S4_S4_S4_',
        self._addressOf(object, 'QObject'), connectionType.value,
        self._valueOf(val0), self._valueOf(val1), self._valueOf(val2),
        self._valueOf(val3), self._valueOf(val4), self._valueOf(val5),
        self._valueOf(val6), self._valueOf(val7), self._valueOf(val8),
        self._valueOf(val9),
    )

  @overload(
      QObject, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument,
  )
  @overload(
      NoneType, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument,
  )
  def invoke(
      self,
      object: Optional[QObject],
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
    Calls Qt's 'bool QMetaMethod::invoke(QObject *object, QGenericArgument
    val0, QGenericArgument val1, QGenericArgument val2, QGenericArgument
    val3, QGenericArgument val4, QGenericArgument val5, QGenericArgument
    val6, QGenericArgument val7, QGenericArgument val8, QGenericArgument
    val9) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#invoke

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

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
    #  bool QMetaMethod::invoke(QObject *object, QGenericArgument val0,
    #      QGenericArgument val1, QGenericArgument val2, QGenericArgument
    #      val3, QGenericArgument val4, QGenericArgument val5,
    #      QGenericArgument val6, QGenericArgument val7, QGenericArgument
    #      val8, QGenericArgument val9) const
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod6invokeEP7QObject16QGenericArgumentS2_S2_S2'
        '_S2_S2_S2_S2_S2_S2_',
        self._addressOf(object, 'QObject'), self._valueOf(val0),
        self._valueOf(val1), self._valueOf(val2), self._valueOf(val3),
        self._valueOf(val4), self._valueOf(val5), self._valueOf(val6),
        self._valueOf(val7), self._valueOf(val8), self._valueOf(val9),
    )

  @overload(
      object, QGenericReturnArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
  )
  def invokeOnGadget(
      self,
      gadget: object,
      returnValue: QGenericReturnArgument,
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
    Calls Qt's 'bool QMetaMethod::invokeOnGadget(void *gadget,
    QGenericReturnArgument returnValue, QGenericArgument val0,
    QGenericArgument val1, QGenericArgument val2, QGenericArgument val3,
    QGenericArgument val4, QGenericArgument val5, QGenericArgument val6,
    QGenericArgument val7, QGenericArgument val8, QGenericArgument val9)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#invokeOnGadget

    Parameters
    ----------

    gadget : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    returnValue : QGenericReturnArgument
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
    #  bool QMetaMethod::invokeOnGadget(void *gadget, QGenericReturnArgument
    #      returnValue, QGenericArgument val0, QGenericArgument val1,
    #      QGenericArgument val2, QGenericArgument val3, QGenericArgument
    #      val4, QGenericArgument val5, QGenericArgument val6,
    #      QGenericArgument val7, QGenericArgument val8, QGenericArgument
    #      val9) const
    gadget = self._memoryOf(gadget, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod14invokeOnGadgetEPv22QGenericReturnArgument'
        '16QGenericArgumentS2_S2_S2_S2_S2_S2_S2_S2_S2_',
        gadget[0], self._valueOf(returnValue), self._valueOf(val0),
        self._valueOf(val1), self._valueOf(val2), self._valueOf(val3),
        self._valueOf(val4), self._valueOf(val5), self._valueOf(val6),
        self._valueOf(val7), self._valueOf(val8), self._valueOf(val9),
    )

  @overload(
      object, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument, QGenericArgument,
      QGenericArgument, QGenericArgument, QGenericArgument,
  )
  def invokeOnGadget(
      self,
      gadget: object,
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
    Calls Qt's 'bool QMetaMethod::invokeOnGadget(void *gadget,
    QGenericArgument val0, QGenericArgument val1, QGenericArgument val2,
    QGenericArgument val3, QGenericArgument val4, QGenericArgument val5,
    QGenericArgument val6, QGenericArgument val7, QGenericArgument val8,
    QGenericArgument val9) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#invokeOnGadget

    Parameters
    ----------

    gadget : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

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
    #  bool QMetaMethod::invokeOnGadget(void *gadget, QGenericArgument val0,
    #      QGenericArgument val1, QGenericArgument val2, QGenericArgument
    #      val3, QGenericArgument val4, QGenericArgument val5,
    #      QGenericArgument val6, QGenericArgument val7, QGenericArgument
    #      val8, QGenericArgument val9) const
    gadget = self._memoryOf(gadget, None, True)
    return self.uglySide.call(
        'ritual_ZNK11QMetaMethod14invokeOnGadgetEPv16QGenericArgumentS1_S1_'
        'S1_S1_S1_S1_S1_S1_S1_',
        gadget[0], self._valueOf(val0), self._valueOf(val1),
        self._valueOf(val2), self._valueOf(val3), self._valueOf(val4),
        self._valueOf(val5), self._valueOf(val6), self._valueOf(val7),
        self._valueOf(val8), self._valueOf(val9),
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMetaMethod::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#isValid
    """
    #  bool QMetaMethod::isValid() const
    return self.uglySide.call('ritual_ZNK11QMetaMethod7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.SET
  def _setMobj(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject * QMetaMethod::mobj'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('mobj', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject * QMetaMethod::mobj
    self.uglySide.call(
        'ritual_set_11QMetaMethod4mobj',
        self._addressOf(value, 'QMetaObject'),
    )

  @data.SET
  def _setData(self, value: Data) -> None:
    """
    Writes Qt's data member 'QMetaMethod::Data QMetaMethod::data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaMethod.Data):
      raise TypeException('data', value, QMetaMethod.Data)
    #  writes the data member Data QMetaMethod::data
    self.uglySide.call('ritual_set_11QMetaMethod4data', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaMethod:
    """
    Gives a new QMetaMethod made by Qt's copy constructor: a C++ QMetaMethod
    of its own, which Python owns, holding what this one holds.
    """
    return QMetaMethod(self)

  def __deepcopy__(self, memo: dict) -> QMetaMethod:
    """As '__copy__': C++ copies a QMetaMethod whole."""
    return QMetaMethod(self)

  @overload(THIS)
  def __eq__(self, rhs: QMetaMethod) -> bool:
    """
    Calls Qt's 'bool operator==(const QMetaMethod &lhs, const QMetaMethod
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#operator==

    Parameters
    ----------

    rhs : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  bool operator==(const QMetaMethod &lhs, const QMetaMethod &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK11QMetaMethodS1_',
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

  @overload(THIS)
  def __ne__(self, rhs: QMetaMethod) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMetaMethod &lhs, const QMetaMethod
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#operator!=

    Parameters
    ----------

    rhs : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  bool operator!=(const QMetaMethod &lhs, const QMetaMethod &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK11QMetaMethodS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaMethod::QMetaMethod()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#QMetaMethod
    """
    #  QMetaMethod::QMetaMethod()
    self._noteCreation(QMetaMethod, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaMethodC1Ev',
    ))

  @overload(QMetaObject, Data)
  @overload(NoneType, Data)
  def __init__(self, metaObject: Optional[QMetaObject], data_: Data) -> None:
    """
    Notes what was given, for Qt's 'QMetaMethod::QMetaMethod(const
    QMetaObject *metaObject, const Data &data_)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#QMetaMethod

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data_ : Data
      Passed on as a value: Qt reads the C++ QMetaMethod::Data, which stays
      Python's own.
    """
    #  QMetaMethod::QMetaMethod(const QMetaObject *metaObject, const Data
    #      &data_)
    self._noteCreation(QMetaMethod, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaMethodC1EPK11QMetaObjectRKNS_4DataE',
        self._addressOf(metaObject, 'QMetaObject'), self._valueOf(data_),
    ))

  @overload(THIS)
  def __init__(self, other: QMetaMethod) -> None:
    """
    Notes what was given, for Qt's 'QMetaMethod::QMetaMethod(const
    QMetaMethod &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#QMetaMethod

    Parameters
    ----------

    other : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  QMetaMethod::QMetaMethod(const QMetaMethod &other)
    self._noteCreation(QMetaMethod, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QMetaMethodC1ERKS_', self._valueOf(other),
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

  def getParameterTypes(self) -> int:
    """
    Calls Qt's 'void QMetaMethod::getParameterTypes(int *types) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#getParameterTypes

    Returns
    -------

    int
      What Qt left in 'types', in that order.
    """
    #  void QMetaMethod::getParameterTypes(int *types) const
    types = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK11QMetaMethod17getParameterTypesEPi',
        ctypes.addressof(types),
    )
    return types.value

  @staticmethod
  def fromSignal(signal: Any) -> QMetaMethod:
    """
    Gives the QMetaMethod of a signal, as Qt's template 'QMetaMethod
    QMetaMethod::fromSignal<PointerToMemberFunction>(
    PointerToMemberFunction signal)' does: C++'s '&QTimer::timeout' is
    the signal of the cute class, so 'fromSignal(QTimer.timeout)'.
    Written by hand, in Python: C++ finds the signal by the address of
    its function, which Python has none of. Python finds it by its name,
    among the signals of the meta-object of the class that declares it
    ('QMetaObject.staticMetaObject'), then of the classes that one is
    built on, the way Qt's 'fromSignalImpl' goes through them.

    The signal read through its class, through a class built on it, or
    through an object, as 'timer.timeout', is the signal of the class
    that declares it each time, as in C++. A signal a class of a program
    declares, as 'Counter.changed', is found the same way, in the
    meta-object made for that class.

    Of a signal with several forms, as 'QCompleter.activated', this gives
    the first form Qt declares, the one 'connect' of the signal connects:
    C++ names a form by the types of its function, and a cute signal
    names none yet. A form Qt makes of a default argument, as 'clicked()'
    of 'clicked(bool)', is never given, in C++ neither.

    Qt's own words: https://doc.qt.io/qt-6/qmetamethod.html#fromSignal

    Parameters
    ----------

    signal : Signal
      The signal, of 'cutienator.cute'.

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod. Python owns it. One that is not valid
      ('isValid') where the meta-object has no signal of that name, as Qt
      gives.

    Raises
    ------

    TypeException
      'signal' is no signal.

    TypeError
      The signal is in no class, or in one Qt has no meta-object of. C++
      refuses it when compiling: "No Q_OBJECT in the class with the
      signal".
    """
    from ..cute import Signal
    from . import QMetaObject
    if not isinstance(signal, Signal):
      raise TypeException('signal', signal, Signal)
    owner = signal.getFieldOwner()
    if owner is None:
      infoSpec = """No Q_OBJECT in the class with the signal: %r is in
      no class. Qt's 'QMetaMethod::fromSignal' takes a signal of a
      QObject class, as 'QTimer.timeout'."""
      raise TypeError(' '.join((infoSpec % (signal,)).split()))
    wanted = signal.getFieldName().encode()
    kind = QMetaMethod.MethodType.Signal
    cloned = QMetaMethod.Attributes.Cloned.value
    meta = QMetaObject.staticMetaObject(owner)
    while meta is not None:
      #  The methods this class adds, in the order Qt declares them.
      for index in range(meta.methodOffset(), meta.methodCount()):
        method = meta.method(index)
        if method.methodType() != kind or method.attributes() & cloned:
          continue
        if bytes(method.name()) == wanted:
          return method
      meta = meta.superClass()
    return QMetaMethod()
