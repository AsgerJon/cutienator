"""
QV4::CompilationUnitMapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilationunitmapper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QV4::CompilationUnitMapper to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class CompilationUnitMapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompilationUnitMapper: a plain Python object
  standing in front of one C++ QV4::CompilationUnitMapper.

  C++ hands a QV4::CompilationUnitMapper around as a copy, so every C++
  QV4::CompilationUnitMapper behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::CompilationUnitMapper yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompilationUnitMapper that Python can read are attributes, 2 in all:
  'length', 'dataPtr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompilationUnitMapper::~CompilationUnitMapper()': the
    destructor: Python removes its C++ QV4::CompilationUnitMapper by it, and
    has no other use for it.
  - Qt's 'writes the data member void * QV4::CompilationUnitMapper::dataPtr':
    a data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QV4::CompilationUnitMapper is created at the first use, not by
    'QV4::CompilationUnitMapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompilationUnitMapper back gives a copy the
    ritual made for Python, in a new cute QV4::CompilationUnitMapper.
  - Each name of Qt's QV4::CompilationUnitMapper that has no cute function
    yet, 'close', 'get', 'invalidate', 'open', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompilationUnitMapper'

  #  Qt's '~QV4::CompilationUnitMapper()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::CompilationUnitMapper behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV421CompilationUnitMapperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompilationUnitMapper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  length = Field()
  dataPtr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @length.GET
  def _getLength(self) -> int:
    """
    Reads Qt's data member 'size_t QV4::CompilationUnitMapper::length'.
    """
    #  reads the data member size_t QV4::CompilationUnitMapper::length
    return self.uglySide.call(
        'ritual_get_3QV421CompilationUnitMapper6length',
    )

  @dataPtr.GET
  def _getDataPtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QV4::CompilationUnitMapper::dataPtr'.
    """
    #  reads the data member void * QV4::CompilationUnitMapper::dataPtr
    return self.uglySide.call(
        'ritual_get_3QV421CompilationUnitMapper7dataPtr',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @length.SET
  def _setLength(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QV4::CompilationUnitMapper::length'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('length', value, int)
    #  writes the data member size_t QV4::CompilationUnitMapper::length
    self.uglySide.call(
        'ritual_set_3QV421CompilationUnitMapper6length', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CompilationUnitMapper:
    """
    Gives a new QV4::CompilationUnitMapper made by Qt's copy constructor: a
    C++ QV4::CompilationUnitMapper of its own, which Python owns, holding
    what this one holds.
    """
    return CompilationUnitMapper(self)

  def __deepcopy__(self, memo: dict) -> CompilationUnitMapper:
    """As '__copy__': C++ copies a QV4::CompilationUnitMapper whole."""
    return CompilationUnitMapper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompilationUnitMapper::CompilationUnitMapper()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compilationunitmapper.html
    """
    #  QV4::CompilationUnitMapper::CompilationUnitMapper()
    self._noteCreation(CompilationUnitMapper, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV421CompilationUnitMapperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CompilationUnitMapper) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompilationUnitMapper::CompilationUnitMapper(const
    QV4::CompilationUnitMapper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compilationunitmapper.html

    Parameters
    ----------

    other : CompilationUnitMapper
      Passed on as a value: Qt reads the C++ QV4::CompilationUnitMapper,
      which stays Python's own.
    """
    #  QV4::CompilationUnitMapper::CompilationUnitMapper(const
    #      QV4::CompilationUnitMapper &other)
    self._noteCreation(CompilationUnitMapper, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV421CompilationUnitMapperC1ERKS0_',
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
  def close(*__, **_) -> Never:
    """
    Qt's 'void QV4::CompilationUnitMapper::close()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QV4.CompilationUnitMapper.close' has no cute function yet. Qt's "
        "'void QV4::CompilationUnitMapper::close()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def get(*__, **_) -> Never:
    """
    Qt's 'CompiledData::Unit *QV4::CompilationUnitMapper::get(const QString
    &cacheFilePath, const QDateTime &sourceTimeStamp, QString *errorString)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'StaticUnitCache'.
    """
    raise NotImplementedError(
        "'QV4.CompilationUnitMapper.get' has no cute function yet. Qt's "
        "'CompiledData::Unit *QV4::CompilationUnitMapper::get(const QString "
        "&cacheFilePath, const QDateTime &sourceTimeStamp, QString "
        "*errorString)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: unknown type "
        "name 'StaticUnitCache'.")

  @staticmethod
  def invalidate(*__, **_) -> Never:
    """
    Qt's 'void QV4::CompilationUnitMapper::invalidate(const QString
    &cacheFilePath)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: unknown type name
    'StaticUnitCache'.
    """
    raise NotImplementedError(
        "'QV4.CompilationUnitMapper.invalidate' has no cute function yet. "
        "Qt's 'void QV4::CompilationUnitMapper::invalidate(const QString "
        "&cacheFilePath)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: unknown type "
        "name 'StaticUnitCache'.")

  @staticmethod
  def open(*__, **_) -> Never:
    """
    Qt's 'CompiledData::Unit *QV4::CompilationUnitMapper::open(const QString
    &cacheFilePath, const QDateTime &sourceTimeStamp, QString *errorString)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QV4.CompilationUnitMapper.open' has no cute function yet. Qt's "
        "'CompiledData::Unit *QV4::CompilationUnitMapper::open(const "
        "QString &cacheFilePath, const QDateTime &sourceTimeStamp, QString "
        "*errorString)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
