"""
QQsbCollection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qqsbcollection_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQsbCollection to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QDataStream, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDataStream = WAIT['QDataStream']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQsbCollection(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQsbCollection: a plain Python object standing in
  front of one C++ QQsbCollection.

  What exists
  -----------

  Every function of Qt's QQsbCollection that has a ritual and that Python can
  call so far, 5 names in all: 'availableEntries', 'addEntry',
  'extractEntry', 'readEndHeader', 'writeEndHeader'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQsbCollection::~QQsbCollection()': the destructor: Python never
    removes a C++ QQsbCollection.

  What has no ritual
  ------------------

  1 of the 10 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQsbCollection is created at the first use, not by
    'QQsbCollection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQsbCollection.
  - Each name of Qt's QQsbCollection that has no cute function yet,
    'toFeatureSet', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QQsbCollection, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Version(CuteNum):
    """
    The enum 'QQsbCollection::Version' of Qt, with the 3 names Qt gives in
    it.
    """

    Unknown = Kee[int](0)
    One = Kee[int](16)
    Two = Kee[int](32)

  #  The classes Qt writes inside QQsbCollection, each a class in here as in
  #  C++.

  class Entry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQsbCollection::Entry: a plain Python object
    standing in front of one C++ QQsbCollection::Entry.

    C++ hands a QQsbCollection::Entry around as a copy, so every C++
    QQsbCollection::Entry behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQsbCollection::Entry that has a ritual and that
    Python can call so far, 1 name in all: 'isValid'. It can be made from
    Python, in 4 ways; see '__init__'. The data members of Qt's
    QQsbCollection::Entry that Python can read are attributes, 3 in all:
    'key', 'value', 'hashKey'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQsbCollection::Entry::~Entry()': the destructor: Python removes
      its C++ QQsbCollection::Entry by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQsbCollection::Entry is created at the first use, not by
      'QQsbCollection::Entry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQsbCollection::Entry back gives a copy the ritual
      made for Python, in a new cute QQsbCollection::Entry.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQsbCollection::Entry'

    #  Qt's '~QQsbCollection::Entry()'. Naming it makes this a value class:
    #  Python owns every C++ QQsbCollection::Entry behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQsbCollection5EntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQsbCollection::Entry, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    key = Field()
    value = Field()
    hashKey = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @key.GET
    def _getKey(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QQsbCollection::Entry::key' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQsbCollection::Entry. It keeps this object
      alive while it is held.
      """
      #  reads the data member QByteArray QQsbCollection::Entry::key
      address = self.uglySide.call('ritual_get_14QQsbCollection5Entry3key')
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @value.GET
    def _getValue(self) -> int:
      """
      Reads Qt's data member 'qint64 QQsbCollection::Entry::value'.
      """
      #  reads the data member qint64 QQsbCollection::Entry::value
      return self.uglySide.call('ritual_get_14QQsbCollection5Entry5value')

    @hashKey.GET
    def _getHashKey(self) -> int:
      """
      Reads Qt's data member 'size_t QQsbCollection::Entry::hashKey'.
      """
      #  reads the data member size_t QQsbCollection::Entry::hashKey
      return self.uglySide.call('ritual_get_14QQsbCollection5Entry7hashKey')

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QQsbCollection::Entry::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqsbcollection-entry.html#isValid
      """
      #  bool QQsbCollection::Entry::isValid() const
      return self.uglySide.call('ritual_ZNK14QQsbCollection5Entry7isValidEv')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @key.SET
    def _setKey(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QQsbCollection::Entry::key'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('key', value, QByteArray)
      #  writes the data member QByteArray QQsbCollection::Entry::key
      self.uglySide.call(
          'ritual_set_14QQsbCollection5Entry3key', self._valueOf(value),
      )

    @value.SET
    def _setValue(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64 QQsbCollection::Entry::value'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('value', value, int)
      #  writes the data member qint64 QQsbCollection::Entry::value
      self.uglySide.call('ritual_set_14QQsbCollection5Entry5value', value)

    @hashKey.SET
    def _setHashKey(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t QQsbCollection::Entry::hashKey'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hashKey', value, int)
      #  writes the data member size_t QQsbCollection::Entry::hashKey
      self.uglySide.call('ritual_set_14QQsbCollection5Entry7hashKey', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Entry:
      """
      Gives a new QQsbCollection::Entry made by Qt's copy constructor: a C++
      QQsbCollection::Entry of its own, which Python owns, holding what this
      one holds.
      """
      return QQsbCollection.Entry(self)

    def __deepcopy__(self, memo: dict) -> Entry:
      """As '__copy__': C++ copies a QQsbCollection::Entry whole."""
      return QQsbCollection.Entry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQsbCollection::Entry::Entry()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqsbcollection-entry.html#Entry
      """
      #  QQsbCollection::Entry::Entry()
      self._noteCreation(QQsbCollection.Entry, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN14QQsbCollection5EntryC1Ev',
      ))

    @overload(QByteArray)
    def __init__(self, key: QByteArray) -> None:
      """
      Notes what was given, for Qt's 'QQsbCollection::Entry::Entry(const
      QByteArray &key)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqsbcollection-entry.html#Entry

      Parameters
      ----------

      key : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.
      """
      #  QQsbCollection::Entry::Entry(const QByteArray &key)
      self._noteCreation(QQsbCollection.Entry, lambda: Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN14QQsbCollection5EntryC1ERK10QByteArray',
          self._valueOf(key),
      ))

    @overload(QByteArray, int)
    def __init__(self, key: QByteArray, value: int) -> None:
      """
      Notes what was given, for Qt's 'QQsbCollection::Entry::Entry(const
      QByteArray &key, qint64 value)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqsbcollection-entry.html#Entry

      Parameters
      ----------

      key : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      value : int
        Passed on as it is.
      """
      #  QQsbCollection::Entry::Entry(const QByteArray &key, qint64 value)
      self._noteCreation(QQsbCollection.Entry, lambda: Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN14QQsbCollection5EntryC1ERK10QByteArrayx',
          self._valueOf(key), value,
      ))

    @overload(THIS)
    def __init__(self, other: QQsbCollection.Entry) -> None:
      """
      Notes what was given, for Qt's 'QQsbCollection::Entry::Entry(const
      QQsbCollection::Entry &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqsbcollection-entry.html#Entry

      Parameters
      ----------

      other : QQsbCollection.Entry
        Passed on as a value: Qt reads the C++ QQsbCollection::Entry, which
        stays Python's own.
      """
      #  QQsbCollection::Entry::Entry(const QQsbCollection::Entry &other)
      self._noteCreation(QQsbCollection.Entry, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN14QQsbCollection5EntryC1ERKS0_',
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

  #  Qt's 'QSet<QQsbCollection::Entry>': the set of QQsbCollection::Entry,
  #  which 'QSet[Entry]' gives. It is made here, so that there is one as soon
  #  as there can be a QQsbCollection::Entry.
  QSet.createSpecialization(
      Entry, 'value',
      make='ritual_qset_make_QQsbCollection__Entry',
      add='ritual_qset_add_QQsbCollection__Entry',
      size='ritual_qset_size_QQsbCollection__Entry',
      at='ritual_qset_at_QQsbCollection__Entry',
      drop='ritual_qset_drop_QQsbCollection__Entry',
  )

  class EntryDesc(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQsbCollection::EntryDesc: a plain Python object
    standing in front of one C++ QQsbCollection::EntryDesc.

    C++ hands a QQsbCollection::EntryDesc around as a copy, so every C++
    QQsbCollection::EntryDesc behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQsbCollection::EntryDesc that has a ritual and
    that Python can call so far, 1 name in all: 'generateSha'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQsbCollection::EntryDesc that Python can read are attributes, 3 in all:
    'materialKey', 'vertShader', 'fragShader'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QByteArray QQsbCollection::EntryDesc::generateSha(const
      QByteArray &materialKey, const FeatureSet &featureSet)': names a map of
      'QMap<QByteArray, bool>', whose class has no rituals of that map, so
      its cute class makes no kind of map of it.
    - Qt's 'QQsbCollection::EntryDesc::~EntryDesc()': the destructor: Python
      removes its C++ QQsbCollection::EntryDesc by it, and has no other use
      for it.
    - Qt's 'reads the data member FeatureSet
      QQsbCollection::EntryDesc::featureSet': a map of 'QMap<QByteArray,
      bool>', whose class has no rituals of that map, so its cute class makes
      no kind of map of it.

    What to expect
    --------------

    - The C++ QQsbCollection::EntryDesc is created at the first use, not by
      'QQsbCollection::EntryDesc(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQsbCollection::EntryDesc back gives a copy the
      ritual made for Python, in a new cute QQsbCollection::EntryDesc.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQsbCollection::EntryDesc'

    #  Qt's '~QQsbCollection::EntryDesc()'. Naming it makes this a value
    #  class: Python owns every C++ QQsbCollection::EntryDesc behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQsbCollection9EntryDescD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQsbCollection::EntryDesc, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    materialKey = Field()
    vertShader = Field()
    fragShader = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @materialKey.GET
    def _getMaterialKey(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QQsbCollection::EntryDesc::materialKey' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQsbCollection::EntryDesc. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QQsbCollection::EntryDesc::materialKey
      address = self.uglySide.call(
          'ritual_get_14QQsbCollection9EntryDesc11materialKey',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @vertShader.GET
    def _getVertShader(self) -> QShader:
      """
      Reads Qt's data member 'QShader QQsbCollection::EntryDesc::vertShader'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQsbCollection::EntryDesc. It keeps this object
      alive while it is held.
      """
      #  reads the data member QShader QQsbCollection::EntryDesc::vertShader
      address = self.uglySide.call(
          'ritual_get_14QQsbCollection9EntryDesc10vertShader',
      )
      from ..QtGui import QShader
      return QShader._cuteInside(address, self)

    @fragShader.GET
    def _getFragShader(self) -> QShader:
      """
      Reads Qt's data member 'QShader QQsbCollection::EntryDesc::fragShader'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQsbCollection::EntryDesc. It keeps this object
      alive while it is held.
      """
      #  reads the data member QShader QQsbCollection::EntryDesc::fragShader
      address = self.uglySide.call(
          'ritual_get_14QQsbCollection9EntryDesc10fragShader',
      )
      from ..QtGui import QShader
      return QShader._cuteInside(address, self)

    def generateSha(self) -> QByteArray:
      """
      Calls Qt's 'QByteArray QQsbCollection::EntryDesc::generateSha() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqsbcollection-entrydesc.html#generateSha

      Returns
      -------

      QByteArray
        A new cute QByteArray around the copy Qt gave back. Python owns it.
      """
      #  QByteArray QQsbCollection::EntryDesc::generateSha() const
      address = self.uglySide.call(
          'ritual_ZNK14QQsbCollection9EntryDesc11generateShaEv',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @materialKey.SET
    def _setMaterialKey(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QQsbCollection::EntryDesc::materialKey'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('materialKey', value, QByteArray)
      #  writes the data member QByteArray
      #      QQsbCollection::EntryDesc::materialKey
      self.uglySide.call(
          'ritual_set_14QQsbCollection9EntryDesc11materialKey',
          self._valueOf(value),
      )

    @vertShader.SET
    def _setVertShader(self, value: QShader) -> None:
      """
      Writes Qt's data member 'QShader
      QQsbCollection::EntryDesc::vertShader'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QShader
      if not isinstance(value, QShader):
        raise TypeException('vertShader', value, QShader)
      #  writes the data member QShader QQsbCollection::EntryDesc::vertShader
      self.uglySide.call(
          'ritual_set_14QQsbCollection9EntryDesc10vertShader',
          self._valueOf(value),
      )

    @fragShader.SET
    def _setFragShader(self, value: QShader) -> None:
      """
      Writes Qt's data member 'QShader
      QQsbCollection::EntryDesc::fragShader'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QShader
      if not isinstance(value, QShader):
        raise TypeException('fragShader', value, QShader)
      #  writes the data member QShader QQsbCollection::EntryDesc::fragShader
      self.uglySide.call(
          'ritual_set_14QQsbCollection9EntryDesc10fragShader',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> EntryDesc:
      """
      Gives a new QQsbCollection::EntryDesc made by Qt's copy constructor: a
      C++ QQsbCollection::EntryDesc of its own, which Python owns, holding
      what this one holds.
      """
      return QQsbCollection.EntryDesc(self)

    def __deepcopy__(self, memo: dict) -> EntryDesc:
      """As '__copy__': C++ copies a QQsbCollection::EntryDesc whole."""
      return QQsbCollection.EntryDesc(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQsbCollection::EntryDesc::EntryDesc()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqsbcollection-entrydesc.html#EntryDesc
      """
      #  QQsbCollection::EntryDesc::EntryDesc()
      self._noteCreation(QQsbCollection.EntryDesc, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN14QQsbCollection9EntryDescC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQsbCollection.EntryDesc) -> None:
      """
      Notes what was given, for Qt's
      'QQsbCollection::EntryDesc::EntryDesc(const QQsbCollection::EntryDesc
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqsbcollection-entrydesc.html#EntryDesc

      Parameters
      ----------

      other : QQsbCollection.EntryDesc
        Passed on as a value: Qt reads the C++ QQsbCollection::EntryDesc,
        which stays Python's own.
      """
      #  QQsbCollection::EntryDesc::EntryDesc(const QQsbCollection::EntryDesc
      #      &other)
      self._noteCreation(QQsbCollection.EntryDesc, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN14QQsbCollection9EntryDescC1ERKS0_',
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
  __qt_class__ = 'QQsbCollection'

  #  A C++ QQsbCollection Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQsbCollection'

  #  The functions Qt calls itself that QQsbCollection is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'availableEntries': (
          ('_ZNK14QQsbCollection16availableEntriesEv',
           ('address', 'list', 'QSet|QtQuick3DUtils:QQsbCollection.Entry'),
           ()),
      ),
      'addEntry': (
          ('_ZN14QQsbCollection8addEntryERK10QByteArrayRKNS_9EntryDescE',
           ('address', 'value', 'QtQuick3DUtils:QQsbCollection.Entry'),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value',
                'QtQuick3DUtils:QQsbCollection.EntryDesc'),
           )),
      ),
      'extractEntry': (
          ('_ZN14QQsbCollection12extractEntryENS_5EntryERNS_9EntryDescE',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtQuick3DUtils:QQsbCollection.Entry'),
               ('address', 'address',
                'QtQuick3DUtils:QQsbCollection.EntryDesc'),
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

  @abstract
  def availableEntries(self) -> QSet[Entry]:
    """
    Qt's 'EntryMap QQsbCollection::availableEntries() const', an abstract
    method: a class built on QQsbCollection writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqsbcollection.html#availableEntries

    Returns
    -------

    QSet[Entry]
      A new cute set around the copy Qt gave back. Python owns it.
    """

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
    Notes what was given, for Qt's 'QQsbCollection::QQsbCollection()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqsbcollection.html#QQsbCollection
    """
    #  QQsbCollection::QQsbCollection()
    self._noteCreation(QQsbCollection, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN14QQsbCollectionC1Ev',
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

  @overload(QByteArray, EntryDesc)
  @abstract
  def addEntry(self, key: QByteArray, entryDesc: EntryDesc) -> Entry:
    """
    Qt's 'Entry QQsbCollection::addEntry(const QByteArray &key, const
    EntryDesc &entryDesc)', an abstract method: a class built on
    QQsbCollection writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqsbcollection.html#addEntry

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    entryDesc : EntryDesc
      Passed on as a value: Qt reads the C++ QQsbCollection::EntryDesc, which
      stays Python's own.

    Returns
    -------

    Entry
      A new cute QQsbCollection::Entry around the copy Qt gave back. Python
      owns it.
    """

  @overload(Entry, EntryDesc)
  @abstract
  def extractEntry(self, entry: Entry, entryDesc: EntryDesc) -> bool:
    """
    Qt's 'bool QQsbCollection::extractEntry(Entry entry, EntryDesc
    &entryDesc)', an abstract method: a class built on QQsbCollection writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqsbcollection.html#extractEntry

    Parameters
    ----------

    entry : Entry
      Passed on as a value: Qt reads the C++ QQsbCollection::Entry, which
      stays Python's own.

    entryDesc : EntryDesc
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(QDataStream)
  def readEndHeader(self, ds: QDataStream) -> Tuple[bool, int, int]:
    """
    Calls Qt's 'bool QQsbCollection::readEndHeader(QDataStream &ds, qint64
    *startPos, quint8 *version)'.

    Qt's own words: https://doc.qt.io/qt-6/qqsbcollection.html#readEndHeader

    Parameters
    ----------

    ds : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Tuple[bool, int, int]
      What Qt gave back. Then what Qt left in 'startPos' and 'version'.
    """
    #  bool QQsbCollection::readEndHeader(QDataStream &ds, qint64 *startPos,
    #      quint8 *version)
    startPos = ctypes.c_longlong()
    version = ctypes.c_ubyte()
    given = self.uglySide.call(
        'ritual_ZN14QQsbCollection13readEndHeaderER11QDataStreamPxPh',
        self._addressOf(ds), ctypes.addressof(startPos),
        ctypes.addressof(version),
    )
    return given, startPos.value, version.value

  @overload(QIODevice, int)
  @overload(QIODevice, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def readEndHeader(
      self,
      device: Optional[QIODevice],
      entries: Optional[int],
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QQsbCollection::readEndHeader(QIODevice *device,
    EntryMap *entries, quint8 *version)'.

    Qt's own words: https://doc.qt.io/qt-6/qqsbcollection.html#readEndHeader

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    entries : Optional[int]
      The address of a 'QQsbCollection::EntryMap', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'version'.
    """
    #  bool QQsbCollection::readEndHeader(QIODevice *device, EntryMap
    #      *entries, quint8 *version)
    version = ctypes.c_ubyte()
    given = self.uglySide.call(
        'ritual_ZN14QQsbCollection13readEndHeaderEP9QIODeviceP4QSetINS_5Ent'
        'ryEEPh',
        self._addressOf(device), entries, ctypes.addressof(version),
    )
    return given, version.value

  @overload(QDataStream, int, int, int)
  def writeEndHeader(
      self,
      ds: QDataStream,
      startPos: int,
      version: int,
      magic: int,
  ) -> None:
    """
    Calls Qt's 'void QQsbCollection::writeEndHeader(QDataStream &ds, qint64
    startPos, quint8 version, quint64 magic)'.

    Qt's own words: https://doc.qt.io/qt-6/qqsbcollection.html#writeEndHeader

    Parameters
    ----------

    ds : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    startPos : int
      Passed on as it is.

    version : int
      Passed on as it is.

    magic : int
      Passed on as it is.
    """
    #  void QQsbCollection::writeEndHeader(QDataStream &ds, qint64 startPos,
    #      quint8 version, quint64 magic)
    self.uglySide.call(
        'ritual_ZN14QQsbCollection14writeEndHeaderER11QDataStreamxhy',
        self._addressOf(ds), startPos, version, magic,
    )

  @overload(QIODevice, QSet[Entry])
  @overload(NoneType, QSet[Entry])
  def writeEndHeader(
      self,
      device: Optional[QIODevice],
      entries: QSet[Entry],
  ) -> None:
    """
    Calls Qt's 'void QQsbCollection::writeEndHeader(QIODevice *device, const
    EntryMap &entries)'.

    Qt's own words: https://doc.qt.io/qt-6/qqsbcollection.html#writeEndHeader

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    entries : QSet[Entry]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QQsbCollection::writeEndHeader(QIODevice *device, const EntryMap
    #      &entries)
    self.uglySide.call(
        'ritual_ZN14QQsbCollection14writeEndHeaderEP9QIODeviceRK4QSetINS_5E'
        'ntryEE',
        self._addressOf(device), self._valueOf(entries),
    )

  @staticmethod
  def toFeatureSet(*__, **_) -> Never:
    """
    Qt's 'QQsbCollection::toFeatureSet': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQsbCollection.toFeatureSet' has no cute function yet. Qt's "
        "'QQsbCollection::toFeatureSet': a template: a pattern and no "
        "single function.")
