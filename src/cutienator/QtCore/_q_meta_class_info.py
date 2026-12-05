"""
QMetaClassInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaClassInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaClassInfo: a plain Python object standing in
  front of one C++ QMetaClassInfo.

  C++ hands a QMetaClassInfo around as a copy, so every C++ QMetaClassInfo
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaClassInfo that has a ritual and that Python can
  call so far, 3 names in all: 'name', 'value', 'enclosingMetaObject'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QMetaClassInfo that Python can read are attributes, 2 in all: 'mobj',
  'data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaClassInfo::~QMetaClassInfo()': the destructor: Python removes
    its C++ QMetaClassInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMetaClassInfo is created at the first use, not by
    'QMetaClassInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaClassInfo back gives a copy the ritual made for
    Python, in a new cute QMetaClassInfo.
  """

  #  The classes Qt writes inside QMetaClassInfo, each a class in here as in
  #  C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaClassInfo::Data: a plain Python object
    standing in front of one C++ QMetaClassInfo::Data.

    C++ hands a QMetaClassInfo::Data around as a copy, so every C++
    QMetaClassInfo::Data behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QMetaClassInfo::Data that has a ritual and that
    Python can call so far, 2 names in all: 'name', 'value'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QMetaClassInfo::Data that Python can read are attributes, 1 in all: 'd';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaClassInfo::Data::~Data()': the destructor: Python removes
      its C++ QMetaClassInfo::Data by it, and has no other use for it.
    - Qt's 'writes the data member const uint * QMetaClassInfo::Data::d': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMetaClassInfo::Data is created at the first use, not by
      'QMetaClassInfo::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaClassInfo::Data back gives a copy the ritual
      made for Python, in a new cute QMetaClassInfo::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaClassInfo::Data'

    #  Qt's '~QMetaClassInfo::Data()'. Naming it makes this a value class:
    #  Python owns every C++ QMetaClassInfo::Data behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QMetaClassInfo4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaClassInfo::Data, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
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
      Reads Qt's data member 'const uint * QMetaClassInfo::Data::d'.
      """
      #  reads the data member const uint * QMetaClassInfo::Data::d
      return self.uglySide.call('ritual_get_14QMetaClassInfo4Data1d')

    def name(self) -> int:
      """
      Calls Qt's 'uint QMetaClassInfo::Data::name() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo-data.html#name
      """
      #  uint QMetaClassInfo::Data::name() const
      return self.uglySide.call('ritual_ZNK14QMetaClassInfo4Data4nameEv')

    def value(self) -> int:
      """
      Calls Qt's 'uint QMetaClassInfo::Data::value() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo-data.html#value
      """
      #  uint QMetaClassInfo::Data::value() const
      return self.uglySide.call('ritual_ZNK14QMetaClassInfo4Data5valueEv')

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
      Gives a new QMetaClassInfo::Data made by Qt's copy constructor: a C++
      QMetaClassInfo::Data of its own, which Python owns, holding what this
      one holds.
      """
      return QMetaClassInfo.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QMetaClassInfo::Data whole."""
      return QMetaClassInfo.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMetaClassInfo::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo-data.html#Data
      """
      #  QMetaClassInfo::Data::Data()
      self._noteCreation(QMetaClassInfo.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QMetaClassInfo4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMetaClassInfo.Data) -> None:
      """
      Notes what was given, for Qt's 'QMetaClassInfo::Data::Data(const
      QMetaClassInfo::Data &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo-data.html#Data

      Parameters
      ----------

      other : QMetaClassInfo.Data
        Passed on as a value: Qt reads the C++ QMetaClassInfo::Data, which
        stays Python's own.
      """
      #  QMetaClassInfo::Data::Data(const QMetaClassInfo::Data &other)
      self._noteCreation(QMetaClassInfo.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QMetaClassInfo4DataC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaClassInfo'

  #  Qt's '~QMetaClassInfo()'. Naming it makes this a value class: Python
  #  owns every C++ QMetaClassInfo behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QMetaClassInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaClassInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mobj = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.GET
  def _getMobj(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject * QMetaClassInfo::mobj'.
    """
    #  reads the data member const QMetaObject * QMetaClassInfo::mobj
    address = self.uglySide.call('ritual_get_14QMetaClassInfo4mobj')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @data.GET
  def _getData(self) -> Data:
    """
    Reads Qt's data member 'QMetaClassInfo::Data QMetaClassInfo::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMetaClassInfo. It keeps this object alive while
    it is held.
    """
    #  reads the data member Data QMetaClassInfo::data
    address = self.uglySide.call('ritual_get_14QMetaClassInfo4data')
    return QMetaClassInfo.Data._cuteInside(address, self)

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaClassInfo::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaClassInfo::name() const
    chars = self.uglySide.call('ritual_ZNK14QMetaClassInfo4nameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def value(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaClassInfo::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo.html#value

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaClassInfo::value() const
    chars = self.uglySide.call('ritual_ZNK14QMetaClassInfo5valueEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def enclosingMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaClassInfo::enclosingMetaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaclassinfo.html#enclosingMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaClassInfo::enclosingMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK14QMetaClassInfo19enclosingMetaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.SET
  def _setMobj(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject * QMetaClassInfo::mobj'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('mobj', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject * QMetaClassInfo::mobj
    self.uglySide.call(
        'ritual_set_14QMetaClassInfo4mobj',
        self._addressOf(value, 'QMetaObject'),
    )

  @data.SET
  def _setData(self, value: Data) -> None:
    """
    Writes Qt's data member 'QMetaClassInfo::Data QMetaClassInfo::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaClassInfo.Data):
      raise TypeException('data', value, QMetaClassInfo.Data)
    #  writes the data member Data QMetaClassInfo::data
    self.uglySide.call(
        'ritual_set_14QMetaClassInfo4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaClassInfo:
    """
    Gives a new QMetaClassInfo made by Qt's copy constructor: a C++
    QMetaClassInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QMetaClassInfo(self)

  def __deepcopy__(self, memo: dict) -> QMetaClassInfo:
    """As '__copy__': C++ copies a QMetaClassInfo whole."""
    return QMetaClassInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaClassInfo::QMetaClassInfo()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo.html#QMetaClassInfo
    """
    #  QMetaClassInfo::QMetaClassInfo()
    self._noteCreation(QMetaClassInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMetaClassInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaClassInfo) -> None:
    """
    Notes what was given, for Qt's 'QMetaClassInfo::QMetaClassInfo(const
    QMetaClassInfo &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaclassinfo.html#QMetaClassInfo

    Parameters
    ----------

    other : QMetaClassInfo
      Passed on as a value: Qt reads the C++ QMetaClassInfo, which stays
      Python's own.
    """
    #  QMetaClassInfo::QMetaClassInfo(const QMetaClassInfo &other)
    self._noteCreation(QMetaClassInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMetaClassInfoC1ERKS_', self._valueOf(other),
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
