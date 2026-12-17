"""
QDBusArgument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/qdbusargument.h, Qt 6.12.0. Changes made here are lost, save
#  '__lshift__', '__doc__', written by hand on 2026-12-16, and '__rshift__',
#  '_getReadings', '_readBy', '_signatureHere', '_refuseReading', '__init__',
#  'swap', 'beginStructure', 'endStructure', 'beginArray', 'endArray',
#  'beginMap', 'endMap', 'beginMapEntry', 'endMapEntry', '_beginPart',
#  '_endPart', written by hand on 2026-12-17, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Never, Optional, Tuple

  from ..QtCore import QByteArray, QMetaType, QVariant
  from . import QDBusObjectPath, QDBusSignature, QDBusUnixFileDescriptor
  from . import QDBusVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDBusObjectPath = WAIT['QDBusObjectPath']
  QDBusSignature = WAIT['QDBusSignature']
  QDBusUnixFileDescriptor = WAIT['QDBusUnixFileDescriptor']
  QDBusVariant = WAIT['QDBusVariant']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class QDBusArgument(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusArgument: a plain Python object standing in
  front of one C++ QDBusArgument.

  C++ hands a QDBusArgument around as a copy, so every C++ QDBusArgument
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusArgument that has a ritual and that Python can
  call so far, 16 names in all: 'swap', '__lshift__', 'beginStructure',
  'endStructure', 'beginArray', 'endArray', 'beginMap', 'endMap',
  'beginMapEntry', 'endMapEntry', 'appendVariant', 'currentSignature',
  'currentType', '__rshift__', 'atEnd', 'asVariant'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusArgument::QDBusArgument(QDBusArgument &&other)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QDBusArgument &QDBusArgument::operator=(QDBusArgument &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDBusArgument &QDBusArgument::operator=(const QDBusArgument
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QDBusArgument::~QDBusArgument()': the destructor: Python removes
    its C++ QDBusArgument by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 63 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QDBusArgument is created by 'QDBusArgument(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusArgument back gives a copy the ritual made for
    Python, in a new cute QDBusArgument.
  """

  #  The enums Qt writes inside QDBusArgument, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ElementType(CuteNum):
    """
    The enum 'QDBusArgument::ElementType' of Qt, with the 7 names Qt gives in
    it.
    """

    BasicType = Kee[int](0)
    VariantType = Kee[int](1)
    ArrayType = Kee[int](2)
    StructureType = Kee[int](3)
    MapType = Kee[int](4)
    MapEntryType = Kee[int](5)
    UnknownType = Kee[int](-1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusArgument'

  #  Qt's '~QDBusArgument()'. Naming it makes this a value class: Python owns
  #  every C++ QDBusArgument behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QDBusArgumentD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  How many structures, arrays, maps and entries of one are begun and not
  #  ended in an argument being read; see '_beginPart'.
  __read_inside__ = 0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def currentSignature(self) -> str:
    """
    Calls Qt's 'QString QDBusArgument::currentSignature() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusargument.html#currentSignature

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusArgument::currentSignature() const
    return self.uglySide.call(
        'ritual_ZNK13QDBusArgument16currentSignatureEv',
    )

  def currentType(self) -> ElementType:
    """
    Calls Qt's 'ElementType QDBusArgument::currentType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#currentType

    Returns
    -------

    ElementType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ElementType(number)'
      gives.
    """
    #  ElementType QDBusArgument::currentType() const
    return QDBusArgument.ElementType(self.uglySide.call(
        'ritual_ZNK13QDBusArgument11currentTypeEv',
    ))

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QDBusArgument::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#atEnd
    """
    #  bool QDBusArgument::atEnd() const
    return self.uglySide.call('ritual_ZNK13QDBusArgument5atEndEv')

  def asVariant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QDBusArgument::asVariant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#asVariant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QDBusArgument::asVariant() const
    address = self.uglySide.call('ritual_ZNK13QDBusArgument9asVariantEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusArgument:
    """
    Gives a new QDBusArgument made by Qt's copy constructor: a C++
    QDBusArgument of its own, which Python owns, holding what this one holds.
    """
    return QDBusArgument(self)

  def __deepcopy__(self, memo: dict) -> QDBusArgument:
    """As '__copy__': C++ copies a QDBusArgument whole."""
    return QDBusArgument(self)

  @overload(int)
  def __lshift__(self, arg: int) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(qlonglong arg)': an
    int of Python is an 'int64' of D-Bus ('x'), as everywhere else in QtDBus.
    Another size is said by the number, as 'argument << quint32(5)' for a
    'uint32' ('u'), with the sized numbers of 'cutienator.cute': quint8
    ('y'), qint16 ('n'), quint16 ('q'), qint32 ('i'), quint32 ('u'), qint64
    ('x') and quint64 ('t'). Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : int
      From -2 ** 63 to 2 ** 63 - 1, or a sized number.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.

    Raises
    ------

    OverflowError
      An int of Python is out of that range.
    """
    #  QDBusArgument &QDBusArgument::operator<<(qlonglong arg)
    #  and the forms for the other sizes
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(arg, {
        'uchar': 'ritual_ZN13QDBusArgumentlsEh',
        'short': 'ritual_ZN13QDBusArgumentlsEs',
        'ushort': 'ritual_ZN13QDBusArgumentlsEt',
        'int': 'ritual_ZN13QDBusArgumentlsEi',
        'uint': 'ritual_ZN13QDBusArgumentlsEj',
        'qlonglong': 'ritual_ZN13QDBusArgumentlsEx',
        'qulonglong': 'ritual_ZN13QDBusArgumentlsEy',
    }, plain='qlonglong')
    address = self.uglySide.call(ritual, arg)
    return QDBusArgument._cuteAt(address)

  @overload(bool)
  def __lshift__(self, arg: bool) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(bool arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : bool
      Passed on as it is.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(bool arg)
    address = self.uglySide.call('ritual_ZN13QDBusArgumentlsEb', arg)
    return QDBusArgument._cuteAt(address)

  @overload(float)
  def __lshift__(self, arg: float) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(double arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : float
      Passed on as it is.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(double arg)
    address = self.uglySide.call('ritual_ZN13QDBusArgumentlsEd', arg)
    return QDBusArgument._cuteAt(address)

  @overload(str)
  def __lshift__(self, arg: str) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(const QString
    &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(const QString &arg)
    address = self.uglySide.call(
        'ritual_ZN13QDBusArgumentlsERK7QString', arg,
    )
    return QDBusArgument._cuteAt(address)

  @overload(QDBusVariant)
  def __lshift__(self, arg: QDBusVariant) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(const QDBusVariant
    &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : QDBusVariant
      Passed on as a value: Qt reads the C++ QDBusVariant, which stays
      Python's own.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusVariant &arg)
    address = self.uglySide.call(
        'ritual_ZN13QDBusArgumentlsERK12QDBusVariant', self._valueOf(arg),
    )
    return QDBusArgument._cuteAt(address)

  @overload(QDBusObjectPath)
  def __lshift__(self, arg: QDBusObjectPath) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(const
    QDBusObjectPath &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : QDBusObjectPath
      Passed on as a value: Qt reads the C++ QDBusObjectPath, which stays
      Python's own.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusObjectPath &arg)
    address = self.uglySide.call(
        'ritual_ZN13QDBusArgumentlsERK15QDBusObjectPath', self._valueOf(arg),
    )
    return QDBusArgument._cuteAt(address)

  @overload(QDBusSignature)
  def __lshift__(self, arg: QDBusSignature) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(const QDBusSignature
    &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : QDBusSignature
      Passed on as a value: Qt reads the C++ QDBusSignature, which stays
      Python's own.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusSignature &arg)
    address = self.uglySide.call(
        'ritual_ZN13QDBusArgumentlsERK14QDBusSignature', self._valueOf(arg),
    )
    return QDBusArgument._cuteAt(address)

  @overload(QDBusUnixFileDescriptor)
  def __lshift__(
      self,
      arg: QDBusUnixFileDescriptor,
  ) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(const
    QDBusUnixFileDescriptor &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : QDBusUnixFileDescriptor
      Passed on as a value: Qt reads the C++ QDBusUnixFileDescriptor, which
      stays Python's own.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusUnixFileDescriptor
    #      &arg)
    address = self.uglySide.call(
        'ritual_ZN13QDBusArgumentlsERK23QDBusUnixFileDescriptor',
        self._valueOf(arg),
    )
    return QDBusArgument._cuteAt(address)

  @overload(QStringList)
  def __lshift__(self, arg: QStringList) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(const QStringList
    &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(const QStringList &arg)
    address = self.uglySide.call(
        'ritual_ZN13QDBusArgumentlsERK5QListI7QStringE', self._valueOf(arg),
    )
    return QDBusArgument._cuteAt(address)

  @overload(QByteArray)
  def __lshift__(self, arg: QByteArray) -> Optional[QDBusArgument]:
    """
    Calls Qt's 'QDBusArgument &QDBusArgument::operator<<(const QByteArray
    &arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator<<

    Parameters
    ----------

    arg : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QDBusArgument]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDBusArgument &QDBusArgument::operator<<(const QByteArray &arg)
    address = self.uglySide.call(
        'ritual_ZN13QDBusArgumentlsERK10QByteArray', self._valueOf(arg),
    )
    return QDBusArgument._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(type)
  def __rshift__(self, cls: type) -> Any:
    """
    Reads a new value of a type and gives it, as 'number = argument >> int'.
    C++ fills a variable, 'int x; argument >> x;', and picks by its type
    which of Qt's 'operator>>' reads; a number of Python cannot be filled, so
    its type is named. Written by hand on 2026-12-17.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator>>

    Parameters
    ----------

    cls : type
      int or a sized number of 'cutienator.cute', as quint16, for a whole
      number of any size; bool; float; str for a text, an object path or a
      signature; bytes for an array of bytes; or QString, QByteArray,
      QStringList, QDBusVariant, QDBusObjectPath, QDBusSignature and
      QDBusUnixFileDescriptor, of which a new object comes back.

    Returns
    -------

    Any
      The value.

    Raises
    ------

    TypeError
      What stands there is not of the type, as 'currentSignature' tells, or
      nothing is left to read; C++ gives any number then. Nothing is read.

    OverflowError
      The number read does not fit the sized number named.
    """
    from ..cute import CuteNumber
    here = self._signatureHere()
    name = {
        'y': 'uchar', 'n': 'short', 'q': 'ushort', 'i': 'int', 'u': 'uint',
        'x': 'qlonglong', 't': 'qulonglong', 'b': 'bool', 'd': 'double',
    }.get(here, None)
    if name is not None:
      #  const QDBusArgument &QDBusArgument::operator>>(uint &arg) const
      #  and the forms for the other numbers
      number = CuteNumber.readForm(cls, {name: {
          'uchar': 'ritual_ZNK13QDBusArgumentrsERh',
          'short': 'ritual_ZNK13QDBusArgumentrsERs',
          'ushort': 'ritual_ZNK13QDBusArgumentrsERt',
          'int': 'ritual_ZNK13QDBusArgumentrsERi',
          'uint': 'ritual_ZNK13QDBusArgumentrsERj',
          'qlonglong': 'ritual_ZNK13QDBusArgumentrsERx',
          'qulonglong': 'ritual_ZNK13QDBusArgumentrsERy',
          'bool': 'ritual_ZNK13QDBusArgumentrsERb',
          'double': 'ritual_ZNK13QDBusArgumentrsERd',
      }[name]}, '' if name in ('bool', 'double') else name, self._readBy)
      if number is not NotImplemented:
        return number
    from ..QtCore import QByteArray, QString
    if issubclass(cls, str) and here in ('s', 'o', 'g'):
      text = QString()
      self >> text
      return cls(text)
    if issubclass(cls, bytes) and here == 'ay':
      array = QByteArray()
      self >> array
      return cls(bytes(array))
    for known, (signatures, _) in self._getReadings().items():
      if issubclass(cls, known) and here in signatures:
        made = cls()
        self >> made
        return made
    self._refuseReading(cls, here)

  @overload(object)
  def __rshift__(self, target: object) -> QDBusArgument:
    """
    Fills an object with what is read, and gives the argument back, as C++'s
    'argument >> path': Qt's 'const QDBusArgument &QDBusArgument::operator>>(
    QDBusObjectPath &arg) const' and its likes. A type in its place gives a
    new value, as 'path = argument >> QDBusObjectPath'; see the other form.
    Written by hand on 2026-12-17; before it a copy of the argument came
    back, and the second of 'argument >> first >> second' was read from it
    alone.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#operator>>

    Parameters
    ----------

    target : object
      A QString, QByteArray, QStringList, QDBusVariant, QDBusObjectPath,
      QDBusSignature or QDBusUnixFileDescriptor. The change is seen in it.

    Returns
    -------

    QDBusArgument
      This argument.

    Raises
    ------

    TypeError
      What stands there does not go into the object, nothing is left to read,
      or the object is a value of Python, as a number, which cannot be
      filled.
    """
    here = self._signatureHere()
    for known, (signatures, ritual) in self._getReadings().items():
      if not isinstance(target, known):
        continue
      if here not in signatures:
        self._refuseReading(type(target), here)
      self._readBy(ritual, self._valueOf(target))
      return self
    infoSpec = """A QDBusArgument cannot fill a '%s': name the type for a new
    value, as 'number = argument >> int', or give one of %s."""
    names = ', '.join(known.__name__ for known in self._getReadings())
    info = infoSpec % (type(target).__name__, names)
    raise TypeError(' '.join(info.split()))

  @overload.fallback
  def __rshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @staticmethod
  def _getReadings() -> Dict[type, Tuple[Tuple[str, ...], str]]:
    """Gives each class an argument is read into, with the signatures that go
    into it and the ritual that reads it. Written by hand, for '>>'."""
    from ..QtCore import QByteArray, QString, QStringList
    from . import QDBusObjectPath, QDBusSignature, QDBusUnixFileDescriptor
    from . import QDBusVariant
    texts = ('s', 'o', 'g')
    return {
        QString: (texts, 'ritual_ZNK13QDBusArgumentrsER7QString'),
        QDBusObjectPath: (
            texts, 'ritual_ZNK13QDBusArgumentrsER15QDBusObjectPath'),
        QDBusSignature: (
            texts, 'ritual_ZNK13QDBusArgumentrsER14QDBusSignature'),
        QDBusVariant: (
            ('v',), 'ritual_ZNK13QDBusArgumentrsER12QDBusVariant'),
        QDBusUnixFileDescriptor: (
            ('h',),
            'ritual_ZNK13QDBusArgumentrsER23QDBusUnixFileDescriptor'),
        QByteArray: (
            ('ay',), 'ritual_ZNK13QDBusArgumentrsER10QByteArray'),
        QStringList: (
            ('as',), 'ritual_ZNK13QDBusArgumentrsER5QListI7QStringE'),
    }

  def _readBy(self, ritual: str, address: int) -> None:
    """Has Qt read a value to an address. Each of these rituals gives a copy
    of the argument, which is removed at once: while there are two, Qt reads
    on in a new one that does not know what it is inside of, and the end of
    an array would be the end of all. Written by hand, for '>>'."""
    copied = self.uglySide.call(ritual, address)
    Rituals.callFrom('QtDBus', QDBusArgument.__delete_ritual__, copied)

  def _signatureHere(self) -> str:
    """Gives the signature of what is read next, or '' where nothing is left
    or the argument is one being written. Written by hand, for '>>'."""
    if self.currentType() is QDBusArgument.ElementType.UnknownType:
      return ''
    return self.currentSignature()

  @staticmethod
  def _refuseReading(cls: type, here: str) -> Never:
    """Says that a value of a class cannot be read where the argument stands.
    Written by hand, for '>>'."""
    if not here:
      infoSpec = """Nothing is left to read in this QDBusArgument as a '%s',
      or it is one being written."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    infoSpec = """What is read next in this QDBusArgument is '%s' in the
    letters of D-Bus, which is no '%s'."""
    raise TypeError(' '.join((infoSpec % (here, cls.__name__)).split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusArgument::QDBusArgument()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#QDBusArgument
    """
    #  QDBusArgument::QDBusArgument()
    self._noteCreation(QDBusArgument, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN13QDBusArgumentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusArgument) -> None:
    """
    Calls Qt's 'QDBusArgument::QDBusArgument(const QDBusArgument &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#QDBusArgument

    Parameters
    ----------

    other : QDBusArgument
      Passed on as a value: Qt reads the C++ QDBusArgument, which stays
      Python's own.
    """
    #  QDBusArgument::QDBusArgument(const QDBusArgument &other)
    self._noteCreation(QDBusArgument, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN13QDBusArgumentC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()
    self.__read_inside__ = other.__read_inside__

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

  @overload(THIS)
  def swap(self, other: QDBusArgument) -> None:
    """
    Calls Qt's 'void QDBusArgument::swap(QDBusArgument &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#swap

    Parameters
    ----------

    other : QDBusArgument
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDBusArgument::swap(QDBusArgument &other)
    self.uglySide.call(
        'ritual_ZN13QDBusArgument4swapERS_', self._addressOf(other),
    )
    inside = self.__read_inside__
    self.__read_inside__ = other.__read_inside__
    other.__read_inside__ = inside

  def _beginPart(self, first: str, reading: str, writing: str) -> None:
    """
    Begins a structure, an array, a map or an entry of one: by Qt's form for
    an argument being read, 'beginStructure() const' and its likes, where
    something is there to read, and by its form for one being written
    otherwise. C++ picks by the 'const' of the argument, which Python has
    not. Written by hand on 2026-12-17.

    Parameters
    ----------

    first : str
      What the signature of such a thing begins with, as '(' .

    reading : str
      The name of the ritual for an argument being read.

    writing : str
      The name of the ritual for one being written.

    Raises
    ------

    TypeError
      The argument is being read, and no such thing stands there, which would
      end the program in the library of D-Bus.
    """
    here = self._signatureHere()
    if not here and not self.__read_inside__:
      self.uglySide.call(writing)
      return
    if not here.startswith(first):
      infoSpec = """What is read next in this QDBusArgument is '%s' in the
      letters of D-Bus, which does not begin with '%s'."""
      raise TypeError(' '.join((infoSpec % (here, first)).split()))
    self.uglySide.call(reading)
    self.__read_inside__ += 1

  def _endPart(self, reading: str, writing: str) -> None:
    """Ends what '_beginPart' began, by Qt's form for an argument being read
    where that one was. What is left unread in it is passed over. Written by
    hand on 2026-12-17."""
    if self.__read_inside__:
      self.uglySide.call(reading)
      self.__read_inside__ -= 1
      return
    self.uglySide.call(writing)

  def beginStructure(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginStructure()', or its 'const' form
    for an argument being read; see '_beginPart'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginStructure
    """
    #  void QDBusArgument::beginStructure()
    #  void QDBusArgument::beginStructure() const
    self._beginPart(
        '(', 'ritual_ZNK13QDBusArgument14beginStructureEv',
        'ritual_ZN13QDBusArgument14beginStructureEv',
    )

  def endStructure(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::endStructure()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#endStructure
    """
    #  void QDBusArgument::endStructure()
    #  void QDBusArgument::endStructure() const
    self._endPart(
        'ritual_ZNK13QDBusArgument12endStructureEv',
        'ritual_ZN13QDBusArgument12endStructureEv',
    )

  @overload(int)
  def beginArray(self, elementMetaTypeId: int) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginArray(int elementMetaTypeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginArray

    Parameters
    ----------

    elementMetaTypeId : int
      Passed on as it is.
    """
    #  void QDBusArgument::beginArray(int elementMetaTypeId)
    self.uglySide.call(
        'ritual_ZN13QDBusArgument10beginArrayEi', elementMetaTypeId,
    )

  @overload(QMetaType)
  def beginArray(self, elementMetaType: QMetaType) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginArray(QMetaType elementMetaType)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginArray

    Parameters
    ----------

    elementMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QDBusArgument::beginArray(QMetaType elementMetaType)
    self.uglySide.call(
        'ritual_ZN13QDBusArgument10beginArrayE9QMetaType',
        self._valueOf(elementMetaType),
    )

  @overload()
  def beginArray(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginArray
    """
    #  void QDBusArgument::beginArray() const
    self._beginPart(
        'a', 'ritual_ZNK13QDBusArgument10beginArrayEv',
        'ritual_ZNK13QDBusArgument10beginArrayEv',
    )

  def endArray(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::endArray()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#endArray
    """
    #  void QDBusArgument::endArray()
    #  void QDBusArgument::endArray() const
    self._endPart(
        'ritual_ZNK13QDBusArgument8endArrayEv',
        'ritual_ZN13QDBusArgument8endArrayEv',
    )

  @overload(int, int)
  def beginMap(self, keyMetaTypeId: int, valueMetaTypeId: int) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginMap(int keyMetaTypeId, int
    valueMetaTypeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginMap

    Parameters
    ----------

    keyMetaTypeId : int
      Passed on as it is.

    valueMetaTypeId : int
      Passed on as it is.
    """
    #  void QDBusArgument::beginMap(int keyMetaTypeId, int valueMetaTypeId)
    self.uglySide.call(
        'ritual_ZN13QDBusArgument8beginMapEii',
        keyMetaTypeId, valueMetaTypeId,
    )

  @overload(QMetaType, QMetaType)
  def beginMap(
      self,
      keyMetaType: QMetaType,
      valueMetaType: QMetaType,
  ) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginMap(QMetaType keyMetaType, QMetaType
    valueMetaType)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginMap

    Parameters
    ----------

    keyMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    valueMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QDBusArgument::beginMap(QMetaType keyMetaType, QMetaType
    #      valueMetaType)
    self.uglySide.call(
        'ritual_ZN13QDBusArgument8beginMapE9QMetaTypeS0_',
        self._valueOf(keyMetaType), self._valueOf(valueMetaType),
    )

  @overload()
  def beginMap(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginMap
    """
    #  void QDBusArgument::beginMap() const
    self._beginPart(
        'a{', 'ritual_ZNK13QDBusArgument8beginMapEv',
        'ritual_ZNK13QDBusArgument8beginMapEv',
    )

  def endMap(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::endMap()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#endMap
    """
    #  void QDBusArgument::endMap()
    #  void QDBusArgument::endMap() const
    self._endPart(
        'ritual_ZNK13QDBusArgument6endMapEv',
        'ritual_ZN13QDBusArgument6endMapEv',
    )

  def beginMapEntry(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::beginMapEntry()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#beginMapEntry
    """
    #  void QDBusArgument::beginMapEntry()
    #  void QDBusArgument::beginMapEntry() const
    self._beginPart(
        '{', 'ritual_ZNK13QDBusArgument13beginMapEntryEv',
        'ritual_ZN13QDBusArgument13beginMapEntryEv',
    )

  def endMapEntry(self) -> None:
    """
    Calls Qt's 'void QDBusArgument::endMapEntry()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#endMapEntry
    """
    #  void QDBusArgument::endMapEntry()
    #  void QDBusArgument::endMapEntry() const
    self._endPart(
        'ritual_ZNK13QDBusArgument11endMapEntryEv',
        'ritual_ZN13QDBusArgument11endMapEntryEv',
    )

  @overload(QVariant)
  def appendVariant(self, v: QVariant) -> None:
    """
    Calls Qt's 'void QDBusArgument::appendVariant(const QVariant &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusargument.html#appendVariant

    Parameters
    ----------

    v : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDBusArgument::appendVariant(const QVariant &v)
    self.uglySide.call(
        'ritual_ZN13QDBusArgument13appendVariantERK8QVariant',
        self._valueOf(v),
    )
