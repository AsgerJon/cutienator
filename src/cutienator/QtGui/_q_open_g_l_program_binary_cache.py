"""
QOpenGLProgramBinaryCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopenglprogrambinarycache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLProgramBinaryCache to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QOpenGLProgramBinaryCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLProgramBinaryCache: a plain Python object
  standing in front of one C++ QOpenGLProgramBinaryCache.

  What exists
  -----------

  Every function of Qt's QOpenGLProgramBinaryCache that has a ritual and that
  Python can call so far, 5 names in all: 'load', 'save', 'cacheFileName',
  'verifyHeader', 'setProgramBinary'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QOpenGLProgramBinaryCache that
  Python can read are attributes, 2 in all: 'm_cacheDir', 'm_cacheWritable';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QOpenGLProgramBinaryCache is created at the first use, not by
    'QOpenGLProgramBinaryCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLProgramBinaryCache.
  """

  #  The classes Qt writes inside QOpenGLProgramBinaryCache, each a class in
  #  here as in C++.

  class MemCacheEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLProgramBinaryCache::MemCacheEntry: a plain
    Python object standing in front of one C++
    QOpenGLProgramBinaryCache::MemCacheEntry.

    C++ hands a QOpenGLProgramBinaryCache::MemCacheEntry around as a copy, so
    every C++ QOpenGLProgramBinaryCache::MemCacheEntry behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLProgramBinaryCache::MemCacheEntry yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QOpenGLProgramBinaryCache::MemCacheEntry that Python can read are
    attributes, 2 in all: 'blob', 'format'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLProgramBinaryCache::MemCacheEntry::~MemCacheEntry()': the
      destructor: Python removes its C++
      QOpenGLProgramBinaryCache::MemCacheEntry by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QOpenGLProgramBinaryCache::MemCacheEntry is created at the
      first use, not by 'QOpenGLProgramBinaryCache::MemCacheEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLProgramBinaryCache::MemCacheEntry back gives
      a copy the ritual made for Python, in a new cute
      QOpenGLProgramBinaryCache::MemCacheEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLProgramBinaryCache::MemCacheEntry'

    #  Qt's '~QOpenGLProgramBinaryCache::MemCacheEntry()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLProgramBinaryCache::MemCacheEntry behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QOpenGLProgramBinaryCache13MemCacheEntryD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLProgramBinaryCache::MemCacheEntry,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    blob = Field()
    format = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blob.GET
    def _getBlob(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QOpenGLProgramBinaryCache::MemCacheEntry::blob' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QOpenGLProgramBinaryCache::MemCacheEntry. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray
      #      QOpenGLProgramBinaryCache::MemCacheEntry::blob
      address = self.uglySide.call(
          'ritual_get_25QOpenGLProgramBinaryCache13MemCacheEntry4blob',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @format.GET
    def _getFormat(self) -> int:
      """
      Reads Qt's data member 'uint
      QOpenGLProgramBinaryCache::MemCacheEntry::format'.
      """
      #  reads the data member uint
      #      QOpenGLProgramBinaryCache::MemCacheEntry::format
      return self.uglySide.call(
          'ritual_get_25QOpenGLProgramBinaryCache13MemCacheEntry6format',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blob.SET
    def _setBlob(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QOpenGLProgramBinaryCache::MemCacheEntry::blob'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('blob', value, QByteArray)
      #  writes the data member QByteArray
      #      QOpenGLProgramBinaryCache::MemCacheEntry::blob
      self.uglySide.call(
          'ritual_set_25QOpenGLProgramBinaryCache13MemCacheEntry4blob',
          self._valueOf(value),
      )

    @format.SET
    def _setFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QOpenGLProgramBinaryCache::MemCacheEntry::format'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('format', value, int)
      #  writes the data member uint
      #      QOpenGLProgramBinaryCache::MemCacheEntry::format
      self.uglySide.call(
          'ritual_set_25QOpenGLProgramBinaryCache13MemCacheEntry6format',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MemCacheEntry:
      """
      Gives a new QOpenGLProgramBinaryCache::MemCacheEntry made by Qt's copy
      constructor: a C++ QOpenGLProgramBinaryCache::MemCacheEntry of its own,
      which Python owns, holding what this one holds.
      """
      return QOpenGLProgramBinaryCache.MemCacheEntry(self)

    def __deepcopy__(self, memo: dict) -> MemCacheEntry:
      """As '__copy__': C++ copies a QOpenGLProgramBinaryCache::MemCacheEntry whole."""
      return QOpenGLProgramBinaryCache.MemCacheEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLProgramBinaryCache.MemCacheEntry,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLProgramBinaryCache::MemCacheEntry::MemCacheEntry(const
      QOpenGLProgramBinaryCache::MemCacheEntry &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-memcacheentry.html

      Parameters
      ----------

      other : QOpenGLProgramBinaryCache.MemCacheEntry
        Passed on as a value: Qt reads the C++
        QOpenGLProgramBinaryCache::MemCacheEntry, which stays Python's own.
      """
      #  QOpenGLProgramBinaryCache::MemCacheEntry::MemCacheEntry(const
      #      QOpenGLProgramBinaryCache::MemCacheEntry &other)
      self._noteCreation(
          QOpenGLProgramBinaryCache.MemCacheEntry, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QOpenGLProgramBinaryCache13MemCacheEntryC1ERKS0_',
              self._valueOf(other),
          ))

    @overload(object, int, int)
    def __init__(self, p: object, size: int, format: int) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLProgramBinaryCache::MemCacheEntry::MemCacheEntry(const void *p,
      qsizetype size, uint format)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-memcacheentry.html

      Parameters
      ----------

      p : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. An int is taken as
        an address and passed on as it is, and None as no address.

      size : int
        Passed on as it is.

      format : int
        Passed on as it is.
      """
      #  QOpenGLProgramBinaryCache::MemCacheEntry::MemCacheEntry(const void
      #      *p, qsizetype size, uint format)
      p = self._memoryOf(p, None, False)
      self._noteCreation(
          QOpenGLProgramBinaryCache.MemCacheEntry, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QOpenGLProgramBinaryCache13MemCacheEntryC1EPKvxj',
              p[0], size, format,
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

  class ProgramDesc(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLProgramBinaryCache::ProgramDesc: a plain
    Python object standing in front of one C++
    QOpenGLProgramBinaryCache::ProgramDesc.

    C++ hands a QOpenGLProgramBinaryCache::ProgramDesc around as a copy, so
    every C++ QOpenGLProgramBinaryCache::ProgramDesc behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QOpenGLProgramBinaryCache::ProgramDesc that has a
    ritual and that Python can call so far, 1 name in all: 'cacheKey'. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLProgramBinaryCache::ProgramDesc::~ProgramDesc()': the
      destructor: Python removes its C++
      QOpenGLProgramBinaryCache::ProgramDesc by it, and has no other use for
      it.
    - Qt's 'reads the data member QList<ShaderDesc>
      QOpenGLProgramBinaryCache::ProgramDesc::shaders': a list of
      'QOpenGLProgramBinaryCache::ShaderDesc': names
      'QOpenGLProgramBinaryCache::ShaderDesc', which stands beside this class
      inside 'QOpenGLProgramBinaryCache' and cannot be named from here.

    What to expect
    --------------

    - The C++ QOpenGLProgramBinaryCache::ProgramDesc is created at the first
      use, not by 'QOpenGLProgramBinaryCache::ProgramDesc(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLProgramBinaryCache::ProgramDesc back gives a
      copy the ritual made for Python, in a new cute
      QOpenGLProgramBinaryCache::ProgramDesc.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLProgramBinaryCache::ProgramDesc'

    #  Qt's '~QOpenGLProgramBinaryCache::ProgramDesc()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QOpenGLProgramBinaryCache::ProgramDesc behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QOpenGLProgramBinaryCache11ProgramDescD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def cacheKey(self) -> QByteArray:
      """
      Calls Qt's 'QByteArray
      QOpenGLProgramBinaryCache::ProgramDesc::cacheKey() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-programdesc.html

      Returns
      -------

      QByteArray
        A new cute QByteArray around the copy Qt gave back. Python owns it.
      """
      #  QByteArray QOpenGLProgramBinaryCache::ProgramDesc::cacheKey() const
      address = self.uglySide.call(
          'ritual_ZNK25QOpenGLProgramBinaryCache11ProgramDesc8cacheKeyEv',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ProgramDesc:
      """
      Gives a new QOpenGLProgramBinaryCache::ProgramDesc made by Qt's copy
      constructor: a C++ QOpenGLProgramBinaryCache::ProgramDesc of its own,
      which Python owns, holding what this one holds.
      """
      return QOpenGLProgramBinaryCache.ProgramDesc(self)

    def __deepcopy__(self, memo: dict) -> ProgramDesc:
      """As '__copy__': C++ copies a QOpenGLProgramBinaryCache::ProgramDesc whole."""
      return QOpenGLProgramBinaryCache.ProgramDesc(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLProgramBinaryCache::ProgramDesc::ProgramDesc()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-programdesc.html
      """
      #  QOpenGLProgramBinaryCache::ProgramDesc::ProgramDesc()
      self._noteCreation(
          QOpenGLProgramBinaryCache.ProgramDesc, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QOpenGLProgramBinaryCache11ProgramDescC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QOpenGLProgramBinaryCache.ProgramDesc) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLProgramBinaryCache::ProgramDesc::ProgramDesc(const
      QOpenGLProgramBinaryCache::ProgramDesc &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-programdesc.html

      Parameters
      ----------

      other : QOpenGLProgramBinaryCache.ProgramDesc
        Passed on as a value: Qt reads the C++
        QOpenGLProgramBinaryCache::ProgramDesc, which stays Python's own.
      """
      #  QOpenGLProgramBinaryCache::ProgramDesc::ProgramDesc(const
      #      QOpenGLProgramBinaryCache::ProgramDesc &other)
      self._noteCreation(
          QOpenGLProgramBinaryCache.ProgramDesc, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QOpenGLProgramBinaryCache11ProgramDescC1ERKS0_',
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

  class ShaderDesc(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLProgramBinaryCache::ShaderDesc: a plain
    Python object standing in front of one C++
    QOpenGLProgramBinaryCache::ShaderDesc.

    C++ hands a QOpenGLProgramBinaryCache::ShaderDesc around as a copy, so
    every C++ QOpenGLProgramBinaryCache::ShaderDesc behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLProgramBinaryCache::ShaderDesc yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QOpenGLProgramBinaryCache::ShaderDesc that Python can read are
    attributes, 2 in all: 'stage', 'source'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLProgramBinaryCache::ShaderDesc::~ShaderDesc()': the
      destructor: Python removes its C++
      QOpenGLProgramBinaryCache::ShaderDesc by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QOpenGLProgramBinaryCache::ShaderDesc is created at the first
      use, not by 'QOpenGLProgramBinaryCache::ShaderDesc(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLProgramBinaryCache::ShaderDesc back gives a
      copy the ritual made for Python, in a new cute
      QOpenGLProgramBinaryCache::ShaderDesc.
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
    __qt_class__ = 'QOpenGLProgramBinaryCache::ShaderDesc'

    #  What C++ makes a QOpenGLProgramBinaryCache::ShaderDesc of, unasked,
    #  where a QOpenGLProgramBinaryCache::ShaderDesc is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QOpenGLProgramBinaryCache::ShaderDesc is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QShader.Stage',)

    #  Qt's '~QOpenGLProgramBinaryCache::ShaderDesc()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QOpenGLProgramBinaryCache::ShaderDesc behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QOpenGLProgramBinaryCache::ShaderDesc, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    stage = Field()
    source = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stage.GET
    def _getStage(self) -> QShader.Stage:
      """
      Reads Qt's data member 'QShader::Stage
      QOpenGLProgramBinaryCache::ShaderDesc::stage'.
      """
      #  reads the data member QShader::Stage
      #      QOpenGLProgramBinaryCache::ShaderDesc::stage
      return QShader.Stage(self.uglySide.call(
          'ritual_get_25QOpenGLProgramBinaryCache10ShaderDesc5stage',
      ))

    @source.GET
    def _getSource(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QOpenGLProgramBinaryCache::ShaderDesc::source' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QOpenGLProgramBinaryCache::ShaderDesc. It keeps this object alive while
      it is held.
      """
      #  reads the data member QByteArray
      #      QOpenGLProgramBinaryCache::ShaderDesc::source
      address = self.uglySide.call(
          'ritual_get_25QOpenGLProgramBinaryCache10ShaderDesc6source',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stage.SET
    def _setStage(self, value: QShader.Stage) -> None:
      """
      Writes Qt's data member 'QShader::Stage
      QOpenGLProgramBinaryCache::ShaderDesc::stage'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QShader.Stage):
        raise TypeException('stage', value, QShader.Stage)
      #  writes the data member QShader::Stage
      #      QOpenGLProgramBinaryCache::ShaderDesc::stage
      self.uglySide.call(
          'ritual_set_25QOpenGLProgramBinaryCache10ShaderDesc5stage',
          value.value,
      )

    @source.SET
    def _setSource(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QOpenGLProgramBinaryCache::ShaderDesc::source'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('source', value, QByteArray)
      #  writes the data member QByteArray
      #      QOpenGLProgramBinaryCache::ShaderDesc::source
      self.uglySide.call(
          'ritual_set_25QOpenGLProgramBinaryCache10ShaderDesc6source',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShaderDesc:
      """
      Gives a new QOpenGLProgramBinaryCache::ShaderDesc made by Qt's copy
      constructor: a C++ QOpenGLProgramBinaryCache::ShaderDesc of its own,
      which Python owns, holding what this one holds.
      """
      return QOpenGLProgramBinaryCache.ShaderDesc(self)

    def __deepcopy__(self, memo: dict) -> ShaderDesc:
      """As '__copy__': C++ copies a QOpenGLProgramBinaryCache::ShaderDesc whole."""
      return QOpenGLProgramBinaryCache.ShaderDesc(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-shaderdesc.html
      """
      #  QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc()
      self._noteCreation(
          QOpenGLProgramBinaryCache.ShaderDesc, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescC1Ev',
          ))

    @overload(QShader.Stage)
    @overload(QShader.Stage, QByteArray)
    def __init__(
        self,
        stage: QShader.Stage,
        source: Optional[QByteArray] = None,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc(QShader::Stage
      stage, const QByteArray &source)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-shaderdesc.html

      Parameters
      ----------

      stage : QShader.Stage
        Passed on as its number.

      source : Optional[QByteArray]
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own. May be left out, as in Qt: a new 'QByteArray()' is then
        passed on.
      """
      #  QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc(QShader::Stage
      #      stage, const QByteArray &source)
      if source is None:
        from ..QtCore import QByteArray
        source = QByteArray()
      self._noteCreation(
          QOpenGLProgramBinaryCache.ShaderDesc, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescC1EN7QShader'
              '5StageERK10QByteArray',
              stage.value, self._valueOf(source),
          ))

    @overload(THIS)
    def __init__(self, other: QOpenGLProgramBinaryCache.ShaderDesc) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc(const
      QOpenGLProgramBinaryCache::ShaderDesc &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglprogrambinarycache-shaderdesc.html

      Parameters
      ----------

      other : QOpenGLProgramBinaryCache.ShaderDesc
        Passed on as a value: Qt reads the C++
        QOpenGLProgramBinaryCache::ShaderDesc, which stays Python's own.
      """
      #  QOpenGLProgramBinaryCache::ShaderDesc::ShaderDesc(const
      #      QOpenGLProgramBinaryCache::ShaderDesc &other)
      self._noteCreation(
          QOpenGLProgramBinaryCache.ShaderDesc, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QOpenGLProgramBinaryCache10ShaderDescC1ERKS0_',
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

  #  Qt's 'QList<QOpenGLProgramBinaryCache::ShaderDesc>': the list of
  #  QOpenGLProgramBinaryCache::ShaderDesc, which 'QList[ShaderDesc]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QOpenGLProgramBinaryCache::ShaderDesc.
  QList.createSpecialization(
      ShaderDesc, 'value',
      make='ritual_list_make_QOpenGLProgramBinaryCache__ShaderDesc',
      add='ritual_list_add_QOpenGLProgramBinaryCache__ShaderDesc',
      size='ritual_list_size_QOpenGLProgramBinaryCache__ShaderDesc',
      at='ritual_list_at_QOpenGLProgramBinaryCache__ShaderDesc',
      drop='ritual_list_drop_QOpenGLProgramBinaryCache__ShaderDesc',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLProgramBinaryCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLProgramBinaryCache, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_cacheDir = Field()
  m_cacheWritable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cacheDir.GET
  def _getM_cacheDir(self) -> str:
    """
    Reads Qt's data member 'QString QOpenGLProgramBinaryCache::m_cacheDir'.
    """
    #  reads the data member QString QOpenGLProgramBinaryCache::m_cacheDir
    return self.uglySide.call(
        'ritual_get_25QOpenGLProgramBinaryCache10m_cacheDir',
    )

  @m_cacheWritable.GET
  def _getM_cacheWritable(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGLProgramBinaryCache::m_cacheWritable'.
    """
    #  reads the data member bool QOpenGLProgramBinaryCache::m_cacheWritable
    return self.uglySide.call(
        'ritual_get_25QOpenGLProgramBinaryCache15m_cacheWritable',
    )

  @overload(QByteArray)
  def cacheFileName(self, cacheKey: QByteArray) -> str:
    """
    Calls Qt's 'QString QOpenGLProgramBinaryCache::cacheFileName(const
    QByteArray &cacheKey) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglprogrambinarycache.html#cacheFileName

    Parameters
    ----------

    cacheKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOpenGLProgramBinaryCache::cacheFileName(const QByteArray
    #      &cacheKey) const
    return self.uglySide.call(
        'ritual_ZNK25QOpenGLProgramBinaryCache13cacheFileNameERK10QByteArra'
        'y',
        self._valueOf(cacheKey),
    )

  @overload(QByteArray)
  def verifyHeader(self, buf: QByteArray) -> bool:
    """
    Calls Qt's 'bool QOpenGLProgramBinaryCache::verifyHeader(const QByteArray
    &buf) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglprogrambinarycache.html#verifyHeader

    Parameters
    ----------

    buf : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QOpenGLProgramBinaryCache::verifyHeader(const QByteArray &buf)
    #      const
    return self.uglySide.call(
        'ritual_ZNK25QOpenGLProgramBinaryCache12verifyHeaderERK10QByteArray',
        self._valueOf(buf),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cacheDir.SET
  def _setM_cacheDir(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QOpenGLProgramBinaryCache::m_cacheDir'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_cacheDir', value, str)
    #  writes the data member QString QOpenGLProgramBinaryCache::m_cacheDir
    self.uglySide.call(
        'ritual_set_25QOpenGLProgramBinaryCache10m_cacheDir', value,
    )

  @m_cacheWritable.SET
  def _setM_cacheWritable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLProgramBinaryCache::m_cacheWritable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cacheWritable', value, bool)
    #  writes the data member bool QOpenGLProgramBinaryCache::m_cacheWritable
    self.uglySide.call(
        'ritual_set_25QOpenGLProgramBinaryCache15m_cacheWritable', value,
    )

  @overload(int, int, object, int)
  def setProgramBinary(
      self,
      programId: int,
      blobFormat: int,
      p: object,
      blobSize: int,
  ) -> bool:
    """
    Calls Qt's 'bool QOpenGLProgramBinaryCache::setProgramBinary(uint
    programId, uint blobFormat, const void *p, uint blobSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglprogrambinarycache.html#setProgramBinary

    Parameters
    ----------

    programId : int
      Passed on as it is.

    blobFormat : int
      Passed on as it is.

    p : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    blobSize : int
      Passed on as it is.
    """
    #  bool QOpenGLProgramBinaryCache::setProgramBinary(uint programId, uint
    #      blobFormat, const void *p, uint blobSize)
    p = self._memoryOf(p, None, False)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLProgramBinaryCache16setProgramBinaryEjjPKvj',
        programId, blobFormat, p[0], blobSize,
    )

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
    Notes what was given, for Qt's
    'QOpenGLProgramBinaryCache::QOpenGLProgramBinaryCache()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglprogrambinarycache.html
    """
    #  QOpenGLProgramBinaryCache::QOpenGLProgramBinaryCache()
    self._noteCreation(QOpenGLProgramBinaryCache, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QOpenGLProgramBinaryCacheC1Ev',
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

  @overload(QByteArray, int)
  def load(self, cacheKey: QByteArray, programId: int) -> bool:
    """
    Calls Qt's 'bool QOpenGLProgramBinaryCache::load(const QByteArray
    &cacheKey, uint programId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglprogrambinarycache.html#load

    Parameters
    ----------

    cacheKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    programId : int
      Passed on as it is.
    """
    #  bool QOpenGLProgramBinaryCache::load(const QByteArray &cacheKey, uint
    #      programId)
    return self.uglySide.call(
        'ritual_ZN25QOpenGLProgramBinaryCache4loadERK10QByteArrayj',
        self._valueOf(cacheKey), programId,
    )

  @overload(QByteArray, int)
  def save(self, cacheKey: QByteArray, programId: int) -> None:
    """
    Calls Qt's 'void QOpenGLProgramBinaryCache::save(const QByteArray
    &cacheKey, uint programId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglprogrambinarycache.html#save

    Parameters
    ----------

    cacheKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    programId : int
      Passed on as it is.
    """
    #  void QOpenGLProgramBinaryCache::save(const QByteArray &cacheKey, uint
    #      programId)
    self.uglySide.call(
        'ritual_ZN25QOpenGLProgramBinaryCache4saveERK10QByteArrayj',
        self._valueOf(cacheKey), programId,
    )
