"""
QtProtobufPrivate::QProtobufPropertyOrdering binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufpropertyordering.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtProtobufPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QProtobufPropertyOrdering(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtProtobufPrivate::QProtobufPropertyOrdering: a plain
  Python object standing in front of one C++
  QtProtobufPrivate::QProtobufPropertyOrdering.

  C++ hands a QtProtobufPrivate::QProtobufPropertyOrdering around as a copy,
  so every C++ QtProtobufPrivate::QProtobufPropertyOrdering behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtProtobufPrivate::QProtobufPropertyOrdering that
  has a ritual and that Python can call so far, 8 names in all:
  'fieldNumber', 'propertyIndex', 'fieldFlags', 'indexOfFieldNumber',
  'fieldCount', 'char_data', 'uint_data', 'uint_dataForIndex'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QtProtobufPrivate::QProtobufPropertyOrdering that Python can read are
  attributes, 1 in all: 'data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUtf8StringView
    QtProtobufPrivate::QProtobufPropertyOrdering::messageFullName() const':
    gives a type Python has no way to take yet.
  - Qt's 'QUtf8StringView
    QtProtobufPrivate::QProtobufPropertyOrdering::jsonName(int index) const':
    gives a type Python has no way to take yet.
  - Qt's 'QtProtobufPrivate::QProtobufPropertyOrdering::
    ~QProtobufPropertyOrdering()': the destructor: Python removes its C++
    QtProtobufPrivate::QProtobufPropertyOrdering by it, and has no other use
    for it.
  - Qt's 'writes the data member const struct Data *
    QtProtobufPrivate::QProtobufPropertyOrdering::data': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 15 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QtProtobufPrivate::QProtobufPropertyOrdering is created at the
    first use, not by 'QtProtobufPrivate::QProtobufPropertyOrdering(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtProtobufPrivate::QProtobufPropertyOrdering back
    gives a copy the ritual made for Python, in a new cute
    QtProtobufPrivate::QProtobufPropertyOrdering.
  - Each name of Qt's QtProtobufPrivate::QProtobufPropertyOrdering that has
    no cute function yet, 'jsonName', 'messageFullName', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside
  #  QtProtobufPrivate::QProtobufPropertyOrdering, each a class in here as in
  #  C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtProtobufPrivate::QProtobufPropertyOrdering::Data:
    a plain Python object standing in front of one C++
    QtProtobufPrivate::QProtobufPropertyOrdering::Data.

    C++ hands a QtProtobufPrivate::QProtobufPropertyOrdering::Data around as
    a copy, so every C++ QtProtobufPrivate::QProtobufPropertyOrdering::Data
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QtProtobufPrivate::QProtobufPropertyOrdering::Data
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QtProtobufPrivate::QProtobufPropertyOrdering::Data that
    Python can read are attributes, 6 in all: 'version', 'numFields',
    'fieldNumberOffset', 'propertyIndexOffset', 'flagsOffset',
    'fullPackageNameSize'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtProtobufPrivate::QProtobufPropertyOrdering::Data::~Data()': the
      destructor: Python removes its C++
      QtProtobufPrivate::QProtobufPropertyOrdering::Data by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QtProtobufPrivate::QProtobufPropertyOrdering::Data is created
      at the first use, not by
      'QtProtobufPrivate::QProtobufPropertyOrdering::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtProtobufPrivate::QProtobufPropertyOrdering::Data
      back gives a copy the ritual made for Python, in a new cute
      QtProtobufPrivate::QProtobufPropertyOrdering::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtProtobufPrivate::QProtobufPropertyOrdering::Data'

    #  Qt's '~QtProtobufPrivate::QProtobufPropertyOrdering::Data()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QtProtobufPrivate::QProtobufPropertyOrdering::Data behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering4DataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QtProtobufPrivate::QProtobufPropertyOrdering::Data, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    version = Field()
    numFields = Field()
    fieldNumberOffset = Field()
    propertyIndexOffset = Field()
    flagsOffset = Field()
    fullPackageNameSize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @version.GET
    def _getVersion(self) -> int:
      """
      Reads Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::version'.
      """
      #  reads the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::version
      return self.uglySide.call(
          'ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data7v'
          'ersion',
      )

    @numFields.GET
    def _getNumFields(self) -> int:
      """
      Reads Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::numFields'.
      """
      #  reads the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::numFields
      return self.uglySide.call(
          'ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data9n'
          'umFields',
      )

    @fieldNumberOffset.GET
    def _getFieldNumberOffset(self) -> int:
      """
      Reads Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fieldNumberOffset'.
      """
      #  reads the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::
      #      fieldNumberOffset
      return self.uglySide.call(
          'ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data17'
          'fieldNumberOffset',
      )

    @propertyIndexOffset.GET
    def _getPropertyIndexOffset(self) -> int:
      """
      Reads Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::propertyIndexOffset'.
      """
      #  reads the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::
      #      propertyIndexOffset
      return self.uglySide.call(
          'ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19'
          'propertyIndexOffset',
      )

    @flagsOffset.GET
    def _getFlagsOffset(self) -> int:
      """
      Reads Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::flagsOffset'.
      """
      #  reads the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::flagsOffset
      return self.uglySide.call(
          'ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data11'
          'flagsOffset',
      )

    @fullPackageNameSize.GET
    def _getFullPackageNameSize(self) -> int:
      """
      Reads Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fullPackageNameSize'.
      """
      #  reads the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::
      #      fullPackageNameSize
      return self.uglySide.call(
          'ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19'
          'fullPackageNameSize',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @version.SET
    def _setVersion(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::version'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('version', value, int)
      #  writes the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::version
      self.uglySide.call(
          'ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data7v'
          'ersion',
          value,
      )

    @numFields.SET
    def _setNumFields(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::numFields'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('numFields', value, int)
      #  writes the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::numFields
      self.uglySide.call(
          'ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data9n'
          'umFields',
          value,
      )

    @fieldNumberOffset.SET
    def _setFieldNumberOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fieldNumberOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fieldNumberOffset', value, int)
      #  writes the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::
      #      fieldNumberOffset
      self.uglySide.call(
          'ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data17'
          'fieldNumberOffset',
          value,
      )

    @propertyIndexOffset.SET
    def _setPropertyIndexOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::propertyIndexOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('propertyIndexOffset', value, int)
      #  writes the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::
      #      propertyIndexOffset
      self.uglySide.call(
          'ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19'
          'propertyIndexOffset',
          value,
      )

    @flagsOffset.SET
    def _setFlagsOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::flagsOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flagsOffset', value, int)
      #  writes the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::flagsOffset
      self.uglySide.call(
          'ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data11'
          'flagsOffset',
          value,
      )

    @fullPackageNameSize.SET
    def _setFullPackageNameSize(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QtProtobufPrivate::QProtobufPropertyOrdering::Data::fullPackageNameSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fullPackageNameSize', value, int)
      #  writes the data member uint
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data::
      #      fullPackageNameSize
      self.uglySide.call(
          'ritual_set_17QtProtobufPrivate25QProtobufPropertyOrdering4Data19'
          'fullPackageNameSize',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new QtProtobufPrivate::QProtobufPropertyOrdering::Data made by
      Qt's copy constructor: a C++
      QtProtobufPrivate::QProtobufPropertyOrdering::Data of its own, which
      Python owns, holding what this one holds.
      """
      return QProtobufPropertyOrdering.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QtProtobufPrivate::QProtobufPropertyOrdering::Data whole."""
      return QProtobufPropertyOrdering.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtProtobufPrivate::QProtobufPropertyOrdering::Data::Data()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering-data.html
      """
      #  QtProtobufPrivate::QProtobufPropertyOrdering::Data::Data()
      self._noteCreation(
          QProtobufPropertyOrdering.Data, lambda: Rituals.callFrom(
              'QtProtobuf',
              'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering4Data'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QProtobufPropertyOrdering.Data) -> None:
      """
      Notes what was given, for Qt's
      'QtProtobufPrivate::QProtobufPropertyOrdering::Data::Data(const
      QtProtobufPrivate::QProtobufPropertyOrdering::Data &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering-data.html

      Parameters
      ----------

      other : QProtobufPropertyOrdering.Data
        Passed on as a value: Qt reads the C++
        QtProtobufPrivate::QProtobufPropertyOrdering::Data, which stays
        Python's own.
      """
      #  QtProtobufPrivate::QProtobufPropertyOrdering::Data::Data(const
      #      QtProtobufPrivate::QProtobufPropertyOrdering::Data &other)
      self._noteCreation(
          QProtobufPropertyOrdering.Data, lambda: Rituals.callFrom(
              'QtProtobuf',
              'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering4Data'
              'C1ERKS1_',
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

  class NonConstTag(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag: a plain Python
    object standing in front of one C++
    QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag.

    C++ hands a QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag
    around as a copy, so every C++
    QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag::
      ~NonConstTag()': the destructor: Python removes its C++
      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag is
      created at the first use, not by
      'QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag back gives a
      copy the ritual made for Python, in a new cute
      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag'

    #  Qt's '~QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering11NonConstTagD1Ev')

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

    def __copy__(self) -> NonConstTag:
      """
      Gives a new QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag
      made by Qt's copy constructor: a C++
      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag of its own,
      which Python owns, holding what this one holds.
      """
      return QProtobufPropertyOrdering.NonConstTag(self)

    def __deepcopy__(self, memo: dict) -> NonConstTag:
      """As '__copy__': C++ copies a QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag whole."""
      return QProtobufPropertyOrdering.NonConstTag(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag::
      NonConstTag()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering-nonconsttag.html
      """
      #  QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag::
      #      NonConstTag()
      self._noteCreation(
          QProtobufPropertyOrdering.NonConstTag, lambda: Rituals.callFrom(
              'QtProtobuf',
              'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering11Non'
              'ConstTagC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QProtobufPropertyOrdering.NonConstTag) -> None:
      """
      Notes what was given, for Qt's
      'QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag::
      NonConstTag(const
      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering-nonconsttag.html

      Parameters
      ----------

      other : QProtobufPropertyOrdering.NonConstTag
        Passed on as a value: Qt reads the C++
        QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag, which
        stays Python's own.
      """
      #  QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag::
      #      NonConstTag(const
      #      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag
      #      &other)
      self._noteCreation(
          QProtobufPropertyOrdering.NonConstTag, lambda: Rituals.callFrom(
              'QtProtobuf',
              'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrdering11Non'
              'ConstTagC1ERKS1_',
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
  __qt_class__ = 'QtProtobufPrivate::QProtobufPropertyOrdering'

  #  Qt's '~QtProtobufPrivate::QProtobufPropertyOrdering()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtProtobufPrivate::QProtobufPropertyOrdering behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrderingD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtProtobufPrivate::QProtobufPropertyOrdering,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const struct
    QtProtobufPrivate::QProtobufPropertyOrdering::Data *
    QtProtobufPrivate::QProtobufPropertyOrdering::data'.
    """
    #  reads the data member const struct Data *
    #      QtProtobufPrivate::QProtobufPropertyOrdering::data
    return self.uglySide.call(
        'ritual_get_17QtProtobufPrivate25QProtobufPropertyOrdering4data',
    )

  @overload(int)
  def fieldNumber(self, index: int) -> int:
    """
    Calls Qt's 'int
    QtProtobufPrivate::QProtobufPropertyOrdering::fieldNumber(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QtProtobufPrivate::QProtobufPropertyOrdering::fieldNumber(int
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering11fieldNum'
        'berEi',
        index,
    )

  @overload(int)
  def propertyIndex(self, index: int) -> int:
    """
    Calls Qt's 'int
    QtProtobufPrivate::QProtobufPropertyOrdering::propertyIndex(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QtProtobufPrivate::QProtobufPropertyOrdering::propertyIndex(int
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering13property'
        'IndexEi',
        index,
    )

  @overload(int)
  def fieldFlags(self, index: int) -> QtProtobufPrivate.FieldFlags:
    """
    Calls Qt's 'FieldFlags
    QtProtobufPrivate::QProtobufPropertyOrdering::fieldFlags(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QtProtobufPrivate.FieldFlags
      The value standing for the combination Qt gave back.
    """
    #  FieldFlags
    #      QtProtobufPrivate::QProtobufPropertyOrdering::fieldFlags(int
    #      index) const
    return QtProtobufPrivate.FieldFlags(self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering10fieldFla'
        'gsEi',
        index,
    ))

  @overload(int)
  def indexOfFieldNumber(self, fieldNumber: int) -> int:
    """
    Calls Qt's 'int
    QtProtobufPrivate::QProtobufPropertyOrdering::indexOfFieldNumber(int
    fieldNumber) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Parameters
    ----------

    fieldNumber : int
      Passed on as it is.
    """
    #  int QtProtobufPrivate::QProtobufPropertyOrdering::indexOfFieldNumber(
    #      int fieldNumber) const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering18indexOfF'
        'ieldNumberEi',
        fieldNumber,
    )

  def fieldCount(self) -> int:
    """
    Calls Qt's 'int
    QtProtobufPrivate::QProtobufPropertyOrdering::fieldCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html
    """
    #  int QtProtobufPrivate::QProtobufPropertyOrdering::fieldCount() const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering10fieldCou'
        'ntEv',
    )

  @overload()
  def char_data(self) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QtProtobufPrivate::QProtobufPropertyOrdering::char_data() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QtProtobufPrivate::QProtobufPropertyOrdering::char_data()
    #      const
    chars = self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering9char_data'
        'Ev',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(NonConstTag)
  def char_data(self, a0: NonConstTag) -> Optional[int]:
    """
    Calls Qt's 'char
    *QtProtobufPrivate::QProtobufPropertyOrdering::char_data(NonConstTag a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Parameters
    ----------

    a0 : NonConstTag
      Passed on as a value: Qt reads the C++
      QtProtobufPrivate::QProtobufPropertyOrdering::NonConstTag, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QtProtobufPrivate::QProtobufPropertyOrdering::char_data(
    #      NonConstTag a0) const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering9char_data'
        'ENS0_11NonConstTagE',
        self._valueOf(a0),
    )

  def uint_data(self) -> Optional[int]:
    """
    Calls Qt's 'const uint
    *QtProtobufPrivate::QProtobufPropertyOrdering::uint_data() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const uint *', as a number; None when Qt
      gave back no address.
    """
    #  const uint *QtProtobufPrivate::QProtobufPropertyOrdering::uint_data()
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering9uint_data'
        'Ev',
    )

  @overload(int, int)
  def uint_dataForIndex(self, index: int, offset: int) -> int:
    """
    Calls Qt's 'const uint
    &QtProtobufPrivate::QProtobufPropertyOrdering::uint_dataForIndex(int
    index, uint offset) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  const uint
    #      &QtProtobufPrivate::QProtobufPropertyOrdering::uint_dataForIndex(
    #      int index, uint offset) const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate25QProtobufPropertyOrdering17uint_dat'
        'aForIndexEij',
        index, offset,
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

  def __copy__(self) -> QProtobufPropertyOrdering:
    """
    Gives a new QtProtobufPrivate::QProtobufPropertyOrdering made by Qt's
    copy constructor: a C++ QtProtobufPrivate::QProtobufPropertyOrdering of
    its own, which Python owns, holding what this one holds.
    """
    return QProtobufPropertyOrdering(self)

  def __deepcopy__(self, memo: dict) -> QProtobufPropertyOrdering:
    """As '__copy__': C++ copies a QtProtobufPrivate::QProtobufPropertyOrdering whole."""
    return QProtobufPropertyOrdering(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtProtobufPrivate::QProtobufPropertyOrdering::QProtobufPropertyOrdering(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html
    """
    #  QtProtobufPrivate::QProtobufPropertyOrdering::
    #      QProtobufPropertyOrdering()
    self._noteCreation(QProtobufPropertyOrdering, lambda: Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrderingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QProtobufPropertyOrdering) -> None:
    """
    Notes what was given, for Qt's
    'QtProtobufPrivate::QProtobufPropertyOrdering::QProtobufPropertyOrdering(
    const QtProtobufPrivate::QProtobufPropertyOrdering &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufpropertyordering.html

    Parameters
    ----------

    other : QProtobufPropertyOrdering
      Passed on as a value: Qt reads the C++
      QtProtobufPrivate::QProtobufPropertyOrdering, which stays Python's own.
    """
    #  QtProtobufPrivate::QProtobufPropertyOrdering::
    #      QProtobufPropertyOrdering(const
    #      QtProtobufPrivate::QProtobufPropertyOrdering &other)
    self._noteCreation(QProtobufPropertyOrdering, lambda: Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN17QtProtobufPrivate25QProtobufPropertyOrderingC1ERKS0_',
        self._valueOf(other),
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
  def jsonName(*__, **_) -> Never:
    """
    Qt's 'QUtf8StringView
    QtProtobufPrivate::QProtobufPropertyOrdering::jsonName(int index) const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QtProtobufPrivate.QProtobufPropertyOrdering.jsonName' has no cute "
        "function yet. Qt's 'QUtf8StringView "
        "QtProtobufPrivate::QProtobufPropertyOrdering::jsonName(int index) "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def messageFullName(*__, **_) -> Never:
    """
    Qt's 'QUtf8StringView
    QtProtobufPrivate::QProtobufPropertyOrdering::messageFullName() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QtProtobufPrivate.QProtobufPropertyOrdering.messageFullName' has "
        "no cute function yet. Qt's 'QUtf8StringView "
        "QtProtobufPrivate::QProtobufPropertyOrdering::messageFullName() "
        "const': gives a type Python has no way to take yet.")
