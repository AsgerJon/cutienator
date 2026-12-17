"""
QPluginMetaData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost, save 'copy',
#  written by hand on 2026-12-06, and 'CurrentMetaDataVersion', written by
#  hand on 2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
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


class QPluginMetaData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPluginMetaData: a plain Python object standing in
  front of one C++ QPluginMetaData.

  C++ hands a QPluginMetaData around as a copy, so every C++ QPluginMetaData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPluginMetaData that has a ritual and that Python
  can call so far, 1 name in all: 'archRequirements'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QPluginMetaData
  that Python can read are attributes, 2 in all: 'data', 'size'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPluginMetaData::~QPluginMetaData()': the destructor: Python
    removes its C++ QPluginMetaData by it, and has no other use for it.
  - Qt's 'writes the data member const void * QPluginMetaData::data': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QPluginMetaData is created at the first use, not by
    'QPluginMetaData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPluginMetaData back gives a copy the ritual made for
    Python, in a new cute QPluginMetaData.
  - Qt's template over two arrays of a size fixed when C++ compiles, 'copy',
    is written by hand, in Python as Qt's lines and on no ritual: the size
    of an array is the length of the Python value, as 'copy(out, in_)' with
    a bytearray and bytes. An 'out' longer than 'in_', which the C++
    compiler refuses, is refused with 'TypeError'.
  """

  #  The classes Qt writes inside QPluginMetaData, each a class in here as in
  #  C++.

  class ElfNoteHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPluginMetaData::ElfNoteHeader: a plain Python
    object standing in front of one C++ QPluginMetaData::ElfNoteHeader.

    C++ hands a QPluginMetaData::ElfNoteHeader around as a copy, so every C++
    QPluginMetaData::ElfNoteHeader behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QPluginMetaData::ElfNoteHeader yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QPluginMetaData::ElfNoteHeader that Python can read are attributes, 3 in
    all: 'n_namesz', 'n_descsz', 'n_type'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPluginMetaData::ElfNoteHeader::~ElfNoteHeader()': the
      destructor: Python removes its C++ QPluginMetaData::ElfNoteHeader by
      it, and has no other use for it.
    - Qt's 'reads the data member Header
      QPluginMetaData::ElfNoteHeader::header': names
      'QPluginMetaData::Header', which stands beside this class inside
      'QPluginMetaData' and cannot be named from here.

    What to expect
    --------------

    - The C++ QPluginMetaData::ElfNoteHeader is created by
      'QPluginMetaData::ElfNoteHeader(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPluginMetaData::ElfNoteHeader back gives a copy
      the ritual made for Python, in a new cute
      QPluginMetaData::ElfNoteHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPluginMetaData::ElfNoteHeader'

    #  What C++ makes a QPluginMetaData::ElfNoteHeader of, unasked, where a
    #  QPluginMetaData::ElfNoteHeader is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QPluginMetaData::ElfNoteHeader is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('int',)

    #  Qt's '~QPluginMetaData::ElfNoteHeader()'. Naming it makes this a value
    #  class: Python owns every C++ QPluginMetaData::ElfNoteHeader behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QPluginMetaData13ElfNoteHeaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPluginMetaData::ElfNoteHeader, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    n_namesz = Field()
    n_descsz = Field()
    n_type = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @n_namesz.GET
    def _getN_namesz(self) -> int:
      """
      Reads Qt's data member 'quint32
      QPluginMetaData::ElfNoteHeader::n_namesz'.
      """
      #  reads the data member quint32
      #      QPluginMetaData::ElfNoteHeader::n_namesz
      return self.uglySide.call(
          'ritual_get_15QPluginMetaData13ElfNoteHeader8n_namesz',
      )

    @n_descsz.GET
    def _getN_descsz(self) -> int:
      """
      Reads Qt's data member 'quint32
      QPluginMetaData::ElfNoteHeader::n_descsz'.
      """
      #  reads the data member quint32
      #      QPluginMetaData::ElfNoteHeader::n_descsz
      return self.uglySide.call(
          'ritual_get_15QPluginMetaData13ElfNoteHeader8n_descsz',
      )

    @n_type.GET
    def _getN_type(self) -> int:
      """
      Reads Qt's data member 'quint32
      QPluginMetaData::ElfNoteHeader::n_type'.
      """
      #  reads the data member quint32 QPluginMetaData::ElfNoteHeader::n_type
      return self.uglySide.call(
          'ritual_get_15QPluginMetaData13ElfNoteHeader6n_type',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @n_namesz.SET
    def _setN_namesz(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QPluginMetaData::ElfNoteHeader::n_namesz'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('n_namesz', value, int)
      #  writes the data member quint32
      #      QPluginMetaData::ElfNoteHeader::n_namesz
      self.uglySide.call(
          'ritual_set_15QPluginMetaData13ElfNoteHeader8n_namesz', value,
      )

    @n_descsz.SET
    def _setN_descsz(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QPluginMetaData::ElfNoteHeader::n_descsz'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('n_descsz', value, int)
      #  writes the data member quint32
      #      QPluginMetaData::ElfNoteHeader::n_descsz
      self.uglySide.call(
          'ritual_set_15QPluginMetaData13ElfNoteHeader8n_descsz', value,
      )

    @n_type.SET
    def _setN_type(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QPluginMetaData::ElfNoteHeader::n_type'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('n_type', value, int)
      #  writes the data member quint32
      #      QPluginMetaData::ElfNoteHeader::n_type
      self.uglySide.call(
          'ritual_set_15QPluginMetaData13ElfNoteHeader6n_type', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ElfNoteHeader:
      """
      Gives a new QPluginMetaData::ElfNoteHeader made by Qt's copy
      constructor: a C++ QPluginMetaData::ElfNoteHeader of its own, which
      Python owns, holding what this one holds.
      """
      return QPluginMetaData.ElfNoteHeader(self)

    def __deepcopy__(self, memo: dict) -> ElfNoteHeader:
      """As '__copy__': C++ copies a QPluginMetaData::ElfNoteHeader whole."""
      return QPluginMetaData.ElfNoteHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __init__(self, payloadSize: int) -> None:
      """
      Notes what was given, for Qt's
      'QPluginMetaData::ElfNoteHeader::ElfNoteHeader(quint32 payloadSize)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpluginmetadata-elfnoteheader.html#ElfNoteHeader

      Parameters
      ----------

      payloadSize : int
        Passed on as it is.
      """
      #  QPluginMetaData::ElfNoteHeader::ElfNoteHeader(quint32 payloadSize)
      self._noteCreation(
          QPluginMetaData.ElfNoteHeader, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QPluginMetaData13ElfNoteHeaderC1Ej',
              payloadSize,
          ))

    @overload(THIS)
    def __init__(self, other: QPluginMetaData.ElfNoteHeader) -> None:
      """
      Calls Qt's 'QPluginMetaData::ElfNoteHeader::ElfNoteHeader(const
      QPluginMetaData::ElfNoteHeader &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qpluginmetadata-elfnoteheader.html#ElfNoteHeader

      Parameters
      ----------

      other : QPluginMetaData.ElfNoteHeader
        Passed on as a value: Qt reads the C++
        QPluginMetaData::ElfNoteHeader, which stays Python's own.
      """
      #  QPluginMetaData::ElfNoteHeader::ElfNoteHeader(const
      #      QPluginMetaData::ElfNoteHeader &other)
      self._noteCreation(
          QPluginMetaData.ElfNoteHeader, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QPluginMetaData13ElfNoteHeaderC1ERKS0_',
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

  class Header(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPluginMetaData::Header: a plain Python object
    standing in front of one C++ QPluginMetaData::Header.

    C++ hands a QPluginMetaData::Header around as a copy, so every C++
    QPluginMetaData::Header behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QPluginMetaData::Header yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QPluginMetaData::Header that Python can read are attributes, 4 in all:
    'version', 'qt_major_version', 'qt_minor_version',
    'plugin_arch_requirements'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPluginMetaData::Header::~Header()': the destructor: Python
      removes its C++ QPluginMetaData::Header by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QPluginMetaData::Header is created by
      'QPluginMetaData::Header(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPluginMetaData::Header back gives a copy the
      ritual made for Python, in a new cute QPluginMetaData::Header.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPluginMetaData::Header'

    #  Qt's '~QPluginMetaData::Header()'. Naming it makes this a value class:
    #  Python owns every C++ QPluginMetaData::Header behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QPluginMetaData6HeaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPluginMetaData::Header, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    version = Field()
    qt_major_version = Field()
    qt_minor_version = Field()
    plugin_arch_requirements = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @version.GET
    def _getVersion(self) -> int:
      """
      Reads Qt's data member 'quint8 QPluginMetaData::Header::version'.
      """
      #  reads the data member quint8 QPluginMetaData::Header::version
      return self.uglySide.call(
          'ritual_get_15QPluginMetaData6Header7version',
      )

    @qt_major_version.GET
    def _getQt_major_version(self) -> int:
      """
      Reads Qt's data member 'quint8
      QPluginMetaData::Header::qt_major_version'.
      """
      #  reads the data member quint8
      #      QPluginMetaData::Header::qt_major_version
      return self.uglySide.call(
          'ritual_get_15QPluginMetaData6Header16qt_major_version',
      )

    @qt_minor_version.GET
    def _getQt_minor_version(self) -> int:
      """
      Reads Qt's data member 'quint8
      QPluginMetaData::Header::qt_minor_version'.
      """
      #  reads the data member quint8
      #      QPluginMetaData::Header::qt_minor_version
      return self.uglySide.call(
          'ritual_get_15QPluginMetaData6Header16qt_minor_version',
      )

    @plugin_arch_requirements.GET
    def _getPlugin_arch_requirements(self) -> int:
      """
      Reads Qt's data member 'quint8
      QPluginMetaData::Header::plugin_arch_requirements'.
      """
      #  reads the data member quint8
      #      QPluginMetaData::Header::plugin_arch_requirements
      return self.uglySide.call(
          'ritual_get_15QPluginMetaData6Header24plugin_arch_requirements',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @version.SET
    def _setVersion(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8 QPluginMetaData::Header::version'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('version', value, int)
      #  writes the data member quint8 QPluginMetaData::Header::version
      self.uglySide.call(
          'ritual_set_15QPluginMetaData6Header7version', value,
      )

    @qt_major_version.SET
    def _setQt_major_version(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8
      QPluginMetaData::Header::qt_major_version'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('qt_major_version', value, int)
      #  writes the data member quint8
      #      QPluginMetaData::Header::qt_major_version
      self.uglySide.call(
          'ritual_set_15QPluginMetaData6Header16qt_major_version', value,
      )

    @qt_minor_version.SET
    def _setQt_minor_version(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8
      QPluginMetaData::Header::qt_minor_version'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('qt_minor_version', value, int)
      #  writes the data member quint8
      #      QPluginMetaData::Header::qt_minor_version
      self.uglySide.call(
          'ritual_set_15QPluginMetaData6Header16qt_minor_version', value,
      )

    @plugin_arch_requirements.SET
    def _setPlugin_arch_requirements(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8
      QPluginMetaData::Header::plugin_arch_requirements'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('plugin_arch_requirements', value, int)
      #  writes the data member quint8
      #      QPluginMetaData::Header::plugin_arch_requirements
      self.uglySide.call(
          'ritual_set_15QPluginMetaData6Header24plugin_arch_requirements',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Header:
      """
      Gives a new QPluginMetaData::Header made by Qt's copy constructor: a
      C++ QPluginMetaData::Header of its own, which Python owns, holding what
      this one holds.
      """
      return QPluginMetaData.Header(self)

    def __deepcopy__(self, memo: dict) -> Header:
      """As '__copy__': C++ copies a QPluginMetaData::Header whole."""
      return QPluginMetaData.Header(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QPluginMetaData::Header::Header()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpluginmetadata-header.html#Header
      """
      #  QPluginMetaData::Header::Header()
      self._noteCreation(QPluginMetaData.Header, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN15QPluginMetaData6HeaderC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QPluginMetaData.Header) -> None:
      """
      Calls Qt's 'QPluginMetaData::Header::Header(const
      QPluginMetaData::Header &other)' at once, as C++ does: Qt reads what it
      is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qpluginmetadata-header.html#Header

      Parameters
      ----------

      other : QPluginMetaData.Header
        Passed on as a value: Qt reads the C++ QPluginMetaData::Header, which
        stays Python's own.
      """
      #  QPluginMetaData::Header::Header(const QPluginMetaData::Header
      #      &other)
      self._noteCreation(QPluginMetaData.Header, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN15QPluginMetaData6HeaderC1ERKS0_',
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

  class MagicHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPluginMetaData::MagicHeader: a plain Python object
    standing in front of one C++ QPluginMetaData::MagicHeader.

    C++ hands a QPluginMetaData::MagicHeader around as a copy, so every C++
    QPluginMetaData::MagicHeader behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QPluginMetaData::MagicHeader yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPluginMetaData::MagicHeader::~MagicHeader()': the destructor:
      Python removes its C++ QPluginMetaData::MagicHeader by it, and has no
      other use for it.
    - Qt's 'reads the data member Header
      QPluginMetaData::MagicHeader::header': names 'QPluginMetaData::Header',
      which stands beside this class inside 'QPluginMetaData' and cannot be
      named from here.

    What to expect
    --------------

    - The C++ QPluginMetaData::MagicHeader is created by
      'QPluginMetaData::MagicHeader(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPluginMetaData::MagicHeader back gives a copy the
      ritual made for Python, in a new cute QPluginMetaData::MagicHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPluginMetaData::MagicHeader'

    #  Qt's '~QPluginMetaData::MagicHeader()'. Naming it makes this a value
    #  class: Python owns every C++ QPluginMetaData::MagicHeader behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QPluginMetaData11MagicHeaderD1Ev'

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

    def __copy__(self) -> MagicHeader:
      """
      Gives a new QPluginMetaData::MagicHeader made by Qt's copy constructor:
      a C++ QPluginMetaData::MagicHeader of its own, which Python owns,
      holding what this one holds.
      """
      return QPluginMetaData.MagicHeader(self)

    def __deepcopy__(self, memo: dict) -> MagicHeader:
      """As '__copy__': C++ copies a QPluginMetaData::MagicHeader whole."""
      return QPluginMetaData.MagicHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPluginMetaData::MagicHeader::MagicHeader()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpluginmetadata-magicheader.html#MagicHeader
      """
      #  QPluginMetaData::MagicHeader::MagicHeader()
      self._noteCreation(
          QPluginMetaData.MagicHeader, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QPluginMetaData11MagicHeaderC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QPluginMetaData.MagicHeader) -> None:
      """
      Calls Qt's 'QPluginMetaData::MagicHeader::MagicHeader(const
      QPluginMetaData::MagicHeader &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qpluginmetadata-magicheader.html#MagicHeader

      Parameters
      ----------

      other : QPluginMetaData.MagicHeader
        Passed on as a value: Qt reads the C++ QPluginMetaData::MagicHeader,
        which stays Python's own.
      """
      #  QPluginMetaData::MagicHeader::MagicHeader(const
      #      QPluginMetaData::MagicHeader &other)
      self._noteCreation(
          QPluginMetaData.MagicHeader, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QPluginMetaData11MagicHeaderC1ERKS0_',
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

  #  The shape of what a plugin says of itself: 'static constexpr quint8
  #  CurrentMetaDataVersion'.
  CurrentMetaDataVersion = 1

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def archRequirements() -> int:
    """
    Calls Qt's 'quint8 QPluginMetaData::archRequirements()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginmetadata.html#archRequirements
    """
    #  quint8 QPluginMetaData::archRequirements()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN15QPluginMetaData16archRequirementsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPluginMetaData'

  #  Qt's '~QPluginMetaData()'. Naming it makes this a value class: Python
  #  owns every C++ QPluginMetaData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QPluginMetaDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPluginMetaData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  data = Field()
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QPluginMetaData::data'.
    """
    #  reads the data member const void * QPluginMetaData::data
    return self.uglySide.call('ritual_get_15QPluginMetaData4data')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'size_t QPluginMetaData::size'.
    """
    #  reads the data member size_t QPluginMetaData::size
    return self.uglySide.call('ritual_get_15QPluginMetaData4size')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QPluginMetaData::size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member size_t QPluginMetaData::size
    self.uglySide.call('ritual_set_15QPluginMetaData4size', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPluginMetaData:
    """
    Gives a new QPluginMetaData made by Qt's copy constructor: a C++
    QPluginMetaData of its own, which Python owns, holding what this one
    holds.
    """
    return QPluginMetaData(self)

  def __deepcopy__(self, memo: dict) -> QPluginMetaData:
    """As '__copy__': C++ copies a QPluginMetaData whole."""
    return QPluginMetaData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPluginMetaData::QPluginMetaData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginmetadata.html#QPluginMetaData
    """
    #  QPluginMetaData::QPluginMetaData()
    self._noteCreation(QPluginMetaData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QPluginMetaDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPluginMetaData) -> None:
    """
    Calls Qt's 'QPluginMetaData::QPluginMetaData(const QPluginMetaData
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qpluginmetadata.html#QPluginMetaData

    Parameters
    ----------

    other : QPluginMetaData
      Passed on as a value: Qt reads the C++ QPluginMetaData, which stays
      Python's own.
    """
    #  QPluginMetaData::QPluginMetaData(const QPluginMetaData &other)
    self._noteCreation(QPluginMetaData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QPluginMetaDataC1ERKS_', self._valueOf(other),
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
  @overload(object, object)
  def copy(out: object, in_: object) -> None:
    """
    Copies the first items of one array over every item of another, as
    Qt's template 'void QPluginMetaData::copy<OSize, OO, ISize, II>(OO
    (&out)[OSize], II (&in)[ISize])' does: 'copy(out, in_)', where C++
    names the second array 'in', a word Python keeps for itself. Written
    by hand, in Python as Qt's line 'q20::copy_n(in, OSize, out)', on no
    ritual: Qt's function is one the C++ compiler runs, and no library
    holds it.

    The sizes C++ fixes when it compiles are the lengths of the Python
    values: 'len(out)' items are copied, 'out[i] = in_[i]' for each, so
    'out' takes each item as it takes any item given to it. Where it
    refuses one, as a bytearray refuses 256, what it held is put back
    and its error raised.

    Qt's own words: Qt documents no such function.

    Parameters
    ----------

    out : object
      The array written to: a row of items with a length that can be
      written at each place, as a list, a bytearray, an array.array, an
      array of ctypes or a writable memoryview of one row.

    in_ : object
      The array read: a row of items with a length, at least as long as
      'out', as bytes, a str, a tuple or any of those 'out' may be.

    Raises
    ------

    TypeError
      'out' is no row that can be written, or 'in_' no row with a
      length. Or 'out' is longer than 'in_', which the C++ compiler
      refuses: "Output would not be fully initialized".
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from collections.abc import Mapping
    for name, row, written in (('out', out, True), ('in_', in_, False)):
      held = type(row)
      isRow = hasattr(held, '__len__') and hasattr(held, '__getitem__')
      if isRow and isinstance(row, memoryview):
        isRow = row.ndim == 1 and not (written and row.readonly)
      if isRow and written:
        isRow = hasattr(held, '__setitem__')
      if not isRow or isinstance(row, Mapping):
        infoSpec = """Qt's 'QPluginMetaData::copy' takes an array for
        '%s': a row of items with a length%s, not a '%s'."""
        more = ' that can be written at each place' if written else ''
        info = infoSpec % (name, more, held.__name__)
        raise TypeError(' '.join(info.split()))
    size = len(out)
    if size > len(in_):
      infoSpec = """Output would not be fully initialized: 'out' holds %d
      items and 'in_' only %d. Qt's 'QPluginMetaData::copy' takes an
      'in_' at least as long as 'out'."""
      raise TypeError(' '.join((infoSpec % (size, len(in_))).split()))
    items = [in_[index] for index in range(size)]
    before = [out[index] for index in range(size)]
    done = 0
    try:
      for item in items:
        out[done] = item
        done += 1
    except BaseException:
      #  Nothing half copied is left behind.
      for index in range(done):
        out[index] = before[index]
      raise
