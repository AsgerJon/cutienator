"""
QQmlDirParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldirparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlDirParser to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QTypeRevision
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTypeRevision = WAIT['QTypeRevision']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDirParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDirParser: a plain Python object standing in
  front of one C++ QQmlDirParser.

  C++ hands a QQmlDirParser around as a copy, so every C++ QQmlDirParser
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlDirParser that has a ritual and that Python can
  call so far, 23 names in all: 'clear', 'parse',
  'disambiguateFileSelectors', 'hasError', 'setError', 'errors',
  'hasTypeNamespace', 'typeNamespace', 'setTypeNamespace',
  'checkNonRelative', 'dependencies', 'imports', 'scripts', 'plugins',
  'designerSupported', 'isStaticModule', 'isSystemModule', 'typeInfos',
  'classNames', 'preferredPath', 'linkTarget', 'reportError',
  'insertComponentOrScript'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlDirParser that Python can read are
  attributes, 13 in all: '_errors', '_typeNamespace', '_preferredPath',
  '_dependencies', '_imports', '_scripts', '_plugins', '_designerSupported',
  '_isStaticModule', '_isSystemModule', '_typeInfos', '_classNames',
  '_linkTarget'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMultiHash<QString, Component> QQmlDirParser::components() const':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlDirParser::~QQmlDirParser()': the destructor: Python removes
    its C++ QQmlDirParser by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 29 functions Qt declares: 1 not a gap; 1 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QQmlDirParser is created at the first use, not by
    'QQmlDirParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDirParser back gives a copy the ritual made for
    Python, in a new cute QQmlDirParser.
  - Each name of Qt's QQmlDirParser that has no cute function yet,
    'components', 'scanQuotedWord', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQmlDirParser, each a class in here as in
  #  C++.

  class Component(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDirParser::Component: a plain Python object
    standing in front of one C++ QQmlDirParser::Component.

    C++ hands a QQmlDirParser::Component around as a copy, so every C++
    QQmlDirParser::Component behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlDirParser::Component yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QQmlDirParser::Component that Python can read are attributes, 5 in all:
    'typeName', 'fileName', 'version', 'internal', 'singleton'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDirParser::Component::~Component()': the destructor: Python
      removes its C++ QQmlDirParser::Component by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlDirParser::Component is created at the first use, not by
      'QQmlDirParser::Component(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlDirParser::Component back gives a copy the
      ritual made for Python, in a new cute QQmlDirParser::Component.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTypeRevision = WAIT['QTypeRevision']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDirParser::Component'

    #  Qt's '~QQmlDirParser::Component()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlDirParser::Component behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQmlDirParser9ComponentD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDirParser::Component, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    typeName = Field()
    fileName = Field()
    version = Field()
    internal = Field()
    singleton = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @typeName.GET
    def _getTypeName(self) -> str:
      """
      Reads Qt's data member 'QString QQmlDirParser::Component::typeName'.
      """
      #  reads the data member QString QQmlDirParser::Component::typeName
      return self.uglySide.call(
          'ritual_get_13QQmlDirParser9Component8typeName',
      )

    @fileName.GET
    def _getFileName(self) -> str:
      """
      Reads Qt's data member 'QString QQmlDirParser::Component::fileName'.
      """
      #  reads the data member QString QQmlDirParser::Component::fileName
      return self.uglySide.call(
          'ritual_get_13QQmlDirParser9Component8fileName',
      )

    @version.GET
    def _getVersion(self) -> QTypeRevision:
      """
      Reads Qt's data member 'QTypeRevision
      QQmlDirParser::Component::version' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QQmlDirParser::Component. It keeps this object alive while it is held.
      """
      #  reads the data member QTypeRevision
      #      QQmlDirParser::Component::version
      address = self.uglySide.call(
          'ritual_get_13QQmlDirParser9Component7version',
      )
      from ..QtCore import QTypeRevision
      return QTypeRevision._cuteInside(address, self)

    @internal.GET
    def _getInternal(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlDirParser::Component::internal'.
      """
      #  reads the data member bool QQmlDirParser::Component::internal
      return self.uglySide.call(
          'ritual_get_13QQmlDirParser9Component8internal',
      )

    @singleton.GET
    def _getSingleton(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlDirParser::Component::singleton'.
      """
      #  reads the data member bool QQmlDirParser::Component::singleton
      return self.uglySide.call(
          'ritual_get_13QQmlDirParser9Component9singleton',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @typeName.SET
    def _setTypeName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlDirParser::Component::typeName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('typeName', value, str)
      #  writes the data member QString QQmlDirParser::Component::typeName
      self.uglySide.call(
          'ritual_set_13QQmlDirParser9Component8typeName', value,
      )

    @fileName.SET
    def _setFileName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlDirParser::Component::fileName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('fileName', value, str)
      #  writes the data member QString QQmlDirParser::Component::fileName
      self.uglySide.call(
          'ritual_set_13QQmlDirParser9Component8fileName', value,
      )

    @version.SET
    def _setVersion(self, value: QTypeRevision) -> None:
      """
      Writes Qt's data member 'QTypeRevision
      QQmlDirParser::Component::version'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtCore import QTypeRevision
      if not isinstance(value, QTypeRevision):
        raise TypeException('version', value, QTypeRevision)
      #  writes the data member QTypeRevision
      #      QQmlDirParser::Component::version
      self.uglySide.call(
          'ritual_set_13QQmlDirParser9Component7version',
          self._valueOf(value),
      )

    @internal.SET
    def _setInternal(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlDirParser::Component::internal'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('internal', value, bool)
      #  writes the data member bool QQmlDirParser::Component::internal
      self.uglySide.call(
          'ritual_set_13QQmlDirParser9Component8internal', value,
      )

    @singleton.SET
    def _setSingleton(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlDirParser::Component::singleton'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('singleton', value, bool)
      #  writes the data member bool QQmlDirParser::Component::singleton
      self.uglySide.call(
          'ritual_set_13QQmlDirParser9Component9singleton', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Component:
      """
      Gives a new QQmlDirParser::Component made by Qt's copy constructor: a
      C++ QQmlDirParser::Component of its own, which Python owns, holding
      what this one holds.
      """
      return QQmlDirParser.Component(self)

    def __deepcopy__(self, memo: dict) -> Component:
      """As '__copy__': C++ copies a QQmlDirParser::Component whole."""
      return QQmlDirParser.Component(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Component::Component()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldirparser-component.html#Component
      """
      #  QQmlDirParser::Component::Component()
      self._noteCreation(QQmlDirParser.Component, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser9ComponentC1Ev',
      ))

    @overload(str, str, QTypeRevision)
    def __init__(
        self,
        typeName: str,
        fileName: str,
        version: QTypeRevision,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDirParser::Component::Component(const QString &typeName, const
      QString &fileName, QTypeRevision version)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldirparser-component.html#Component

      Parameters
      ----------

      typeName : str
        Passed on as it is: a QString is made of it for the call.

      fileName : str
        Passed on as it is: a QString is made of it for the call.

      version : QTypeRevision
        Passed on as a value: Qt reads the C++ QTypeRevision, which stays
        Python's own.
      """
      #  QQmlDirParser::Component::Component(const QString &typeName, const
      #      QString &fileName, QTypeRevision version)
      self._noteCreation(QQmlDirParser.Component, lambda: Rituals.callFrom(
          'QtQml',
          'ritual_ZN13QQmlDirParser9ComponentC1ERK7QStringS3_13QTypeRevisio'
          'n',
          typeName, fileName, self._valueOf(version),
      ))

    @overload(THIS)
    def __init__(self, other: QQmlDirParser.Component) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDirParser::Component::Component(const QQmlDirParser::Component
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldirparser-component.html#Component

      Parameters
      ----------

      other : QQmlDirParser.Component
        Passed on as a value: Qt reads the C++ QQmlDirParser::Component,
        which stays Python's own.
      """
      #  QQmlDirParser::Component::Component(const QQmlDirParser::Component
      #      &other)
      self._noteCreation(QQmlDirParser.Component, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser9ComponentC1ERKS0_',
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

  class Import(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDirParser::Import: a plain Python object
    standing in front of one C++ QQmlDirParser::Import.

    C++ hands a QQmlDirParser::Import around as a copy, so every C++
    QQmlDirParser::Import behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlDirParser::Import that has a ritual and that
    Python can call so far, 2 names in all: '__eq__', '__ne__'. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QQmlDirParser::Import that Python can read are attributes, 3 in all:
    'module', 'version', 'flags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDirParser::Import::~Import()': the destructor: Python removes
      its C++ QQmlDirParser::Import by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlDirParser::Import is created at the first use, not by
      'QQmlDirParser::Import(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlDirParser::Import back gives a copy the ritual
      made for Python, in a new cute QQmlDirParser::Import.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTypeRevision = WAIT['QTypeRevision']

    #  The enums Qt writes inside QQmlDirParser::Import, each a class in here
    #  as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Flag(CuteFlags):
      """
      The flags enum 'QQmlDirParser::Import::Flag' of Qt, with the 4 names Qt
      gives in it. Qt names the type of its combinations
      'QQmlDirParser::Import::Flags'.
      """

      Default = 0x0
      Auto = 0x1
      Optional = 0x2
      OptionalDefault = 0x4

    Flags = Flag

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDirParser::Import'

    #  Qt's '~QQmlDirParser::Import()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlDirParser::Import behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQmlDirParser6ImportD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDirParser::Import, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    module = Field()
    version = Field()
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @module.GET
    def _getModule(self) -> str:
      """
      Reads Qt's data member 'QString QQmlDirParser::Import::module'.
      """
      #  reads the data member QString QQmlDirParser::Import::module
      return self.uglySide.call('ritual_get_13QQmlDirParser6Import6module')

    @version.GET
    def _getVersion(self) -> QTypeRevision:
      """
      Reads Qt's data member 'QTypeRevision QQmlDirParser::Import::version'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQmlDirParser::Import. It keeps this object
      alive while it is held.
      """
      #  reads the data member QTypeRevision QQmlDirParser::Import::version
      address = self.uglySide.call(
          'ritual_get_13QQmlDirParser6Import7version',
      )
      from ..QtCore import QTypeRevision
      return QTypeRevision._cuteInside(address, self)

    @flags.GET
    def _getFlags(self) -> Flags:
      """
      Reads Qt's data member 'QQmlDirParser::Import::Flags
      QQmlDirParser::Import::flags'.
      """
      #  reads the data member Flags QQmlDirParser::Import::flags
      return QQmlDirParser.Import.Flags(self.uglySide.call(
          'ritual_get_13QQmlDirParser6Import5flags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @module.SET
    def _setModule(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlDirParser::Import::module'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('module', value, str)
      #  writes the data member QString QQmlDirParser::Import::module
      self.uglySide.call('ritual_set_13QQmlDirParser6Import6module', value)

    @version.SET
    def _setVersion(self, value: QTypeRevision) -> None:
      """
      Writes Qt's data member 'QTypeRevision QQmlDirParser::Import::version'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QTypeRevision
      if not isinstance(value, QTypeRevision):
        raise TypeException('version', value, QTypeRevision)
      #  writes the data member QTypeRevision QQmlDirParser::Import::version
      self.uglySide.call(
          'ritual_set_13QQmlDirParser6Import7version', self._valueOf(value),
      )

    @flags.SET
    def _setFlags(self, value: Flags) -> None:
      """
      Writes Qt's data member 'QQmlDirParser::Import::Flags
      QQmlDirParser::Import::flags'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QQmlDirParser.Import.Flags):
        raise TypeException('flags', value, QQmlDirParser.Import.Flags)
      #  writes the data member Flags QQmlDirParser::Import::flags
      self.uglySide.call(
          'ritual_set_13QQmlDirParser6Import5flags', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Import:
      """
      Gives a new QQmlDirParser::Import made by Qt's copy constructor: a C++
      QQmlDirParser::Import of its own, which Python owns, holding what this
      one holds.
      """
      return QQmlDirParser.Import(self)

    def __deepcopy__(self, memo: dict) -> Import:
      """As '__copy__': C++ copies a QQmlDirParser::Import whole."""
      return QQmlDirParser.Import(self)

    @overload(THIS)
    def __eq__(self, rhs: QQmlDirParser.Import) -> bool:
      """
      Calls Qt's 'bool operator==(const Import &lhs, const Import &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldirparser-import.html#operator==

      Parameters
      ----------

      rhs : QQmlDirParser.Import
        Passed on as a value: Qt reads the C++ QQmlDirParser::Import, which
        stays Python's own.
      """
      #  bool operator==(const Import &lhs, const Import &rhs)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZeqRKN13QQmlDirParser6ImportES2_',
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
    def __ne__(self, rhs: QQmlDirParser.Import) -> bool:
      """
      Calls Qt's 'bool operator!=(const Import &lhs, const Import &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldirparser-import.html#operator!=

      Parameters
      ----------

      rhs : QQmlDirParser.Import
        Passed on as a value: Qt reads the C++ QQmlDirParser::Import, which
        stays Python's own.
      """
      #  bool operator!=(const Import &lhs, const Import &rhs)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZneRKN13QQmlDirParser6ImportES2_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Import::Import()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-import.html#Import
      """
      #  QQmlDirParser::Import::Import()
      self._noteCreation(QQmlDirParser.Import, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser6ImportC1Ev',
      ))

    @overload(str, QTypeRevision, Flags)
    def __init__(
        self,
        module: str,
        version: QTypeRevision,
        flags: Flags,
    ) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Import::Import(QString
      module, QTypeRevision version, Flags flags)', which is called at the
      first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-import.html#Import

      Parameters
      ----------

      module : str
        Passed on as it is: a QString is made of it for the call.

      version : QTypeRevision
        Passed on as a value: Qt reads the C++ QTypeRevision, which stays
        Python's own.

      flags : Flags
        Passed on as its number.
      """
      #  QQmlDirParser::Import::Import(QString module, QTypeRevision version,
      #      Flags flags)
      self._noteCreation(QQmlDirParser.Import, lambda: Rituals.callFrom(
          'QtQml',
          'ritual_ZN13QQmlDirParser6ImportC1E7QString13QTypeRevision6QFlags'
          'INS0_4FlagEE',
          module, self._valueOf(version), flags.value,
      ))

    @overload(THIS)
    def __init__(self, other: QQmlDirParser.Import) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Import::Import(const
      QQmlDirParser::Import &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-import.html#Import

      Parameters
      ----------

      other : QQmlDirParser.Import
        Passed on as a value: Qt reads the C++ QQmlDirParser::Import, which
        stays Python's own.
      """
      #  QQmlDirParser::Import::Import(const QQmlDirParser::Import &other)
      self._noteCreation(QQmlDirParser.Import, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser6ImportC1ERKS0_',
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

  #  Qt's 'QList<QQmlDirParser::Import>': the list of QQmlDirParser::Import,
  #  which 'QList[Import]' gives. It is made here, so that there is one as
  #  soon as there can be a QQmlDirParser::Import. Qt has a name of its own
  #  for it.
  QQmlDirImports = QList.createSpecialization(
      Import, 'value',
      name='QQmlDirImports',
      make='ritual_list_make_QQmlDirParser__Import',
      add='ritual_list_add_QQmlDirParser__Import',
      size='ritual_list_size_QQmlDirParser__Import',
      at='ritual_list_at_QQmlDirParser__Import',
      drop='ritual_list_drop_QQmlDirParser__Import',
  )

  class Plugin(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDirParser::Plugin: a plain Python object
    standing in front of one C++ QQmlDirParser::Plugin.

    C++ hands a QQmlDirParser::Plugin around as a copy, so every C++
    QQmlDirParser::Plugin behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlDirParser::Plugin yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QQmlDirParser::Plugin that Python can read are attributes, 3 in all:
    'name', 'path', 'optional'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDirParser::Plugin::~Plugin()': the destructor: Python removes
      its C++ QQmlDirParser::Plugin by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlDirParser::Plugin is created at the first use, not by
      'QQmlDirParser::Plugin(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlDirParser::Plugin back gives a copy the ritual
      made for Python, in a new cute QQmlDirParser::Plugin.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDirParser::Plugin'

    #  Qt's '~QQmlDirParser::Plugin()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlDirParser::Plugin behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQmlDirParser6PluginD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDirParser::Plugin, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    name = Field()
    path = Field()
    optional = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QQmlDirParser::Plugin::name'.
      """
      #  reads the data member QString QQmlDirParser::Plugin::name
      return self.uglySide.call('ritual_get_13QQmlDirParser6Plugin4name')

    @path.GET
    def _getPath(self) -> str:
      """
      Reads Qt's data member 'QString QQmlDirParser::Plugin::path'.
      """
      #  reads the data member QString QQmlDirParser::Plugin::path
      return self.uglySide.call('ritual_get_13QQmlDirParser6Plugin4path')

    @optional.GET
    def _getOptional(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlDirParser::Plugin::optional'.
      """
      #  reads the data member bool QQmlDirParser::Plugin::optional
      return self.uglySide.call('ritual_get_13QQmlDirParser6Plugin8optional')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlDirParser::Plugin::name'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QQmlDirParser::Plugin::name
      self.uglySide.call('ritual_set_13QQmlDirParser6Plugin4name', value)

    @path.SET
    def _setPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlDirParser::Plugin::path'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('path', value, str)
      #  writes the data member QString QQmlDirParser::Plugin::path
      self.uglySide.call('ritual_set_13QQmlDirParser6Plugin4path', value)

    @optional.SET
    def _setOptional(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlDirParser::Plugin::optional'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('optional', value, bool)
      #  writes the data member bool QQmlDirParser::Plugin::optional
      self.uglySide.call('ritual_set_13QQmlDirParser6Plugin8optional', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Plugin:
      """
      Gives a new QQmlDirParser::Plugin made by Qt's copy constructor: a C++
      QQmlDirParser::Plugin of its own, which Python owns, holding what this
      one holds.
      """
      return QQmlDirParser.Plugin(self)

    def __deepcopy__(self, memo: dict) -> Plugin:
      """As '__copy__': C++ copies a QQmlDirParser::Plugin whole."""
      return QQmlDirParser.Plugin(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Plugin::Plugin()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-plugin.html#Plugin
      """
      #  QQmlDirParser::Plugin::Plugin()
      self._noteCreation(QQmlDirParser.Plugin, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser6PluginC1Ev',
      ))

    @overload(str, str, bool)
    def __init__(self, name: str, path: str, optional: bool) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Plugin::Plugin(const
      QString &name, const QString &path, bool optional)', which is called at
      the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-plugin.html#Plugin

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.

      path : str
        Passed on as it is: a QString is made of it for the call.

      optional : bool
        Passed on as it is.
      """
      #  QQmlDirParser::Plugin::Plugin(const QString &name, const QString
      #      &path, bool optional)
      self._noteCreation(QQmlDirParser.Plugin, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser6PluginC1ERK7QStringS3_b',
          name, path, optional,
      ))

    @overload(THIS)
    def __init__(self, other: QQmlDirParser.Plugin) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Plugin::Plugin(const
      QQmlDirParser::Plugin &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-plugin.html#Plugin

      Parameters
      ----------

      other : QQmlDirParser.Plugin
        Passed on as a value: Qt reads the C++ QQmlDirParser::Plugin, which
        stays Python's own.
      """
      #  QQmlDirParser::Plugin::Plugin(const QQmlDirParser::Plugin &other)
      self._noteCreation(QQmlDirParser.Plugin, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser6PluginC1ERKS0_',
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

  #  Qt's 'QList<QQmlDirParser::Plugin>': the list of QQmlDirParser::Plugin,
  #  which 'QList[Plugin]' gives. It is made here, so that there is one as
  #  soon as there can be a QQmlDirParser::Plugin. Qt has a name of its own
  #  for it.
  QQmlDirPlugins = QList.createSpecialization(
      Plugin, 'value',
      name='QQmlDirPlugins',
      make='ritual_list_make_QQmlDirParser__Plugin',
      add='ritual_list_add_QQmlDirParser__Plugin',
      size='ritual_list_size_QQmlDirParser__Plugin',
      at='ritual_list_at_QQmlDirParser__Plugin',
      drop='ritual_list_drop_QQmlDirParser__Plugin',
  )

  class Script(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDirParser::Script: a plain Python object
    standing in front of one C++ QQmlDirParser::Script.

    C++ hands a QQmlDirParser::Script around as a copy, so every C++
    QQmlDirParser::Script behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlDirParser::Script yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QQmlDirParser::Script that Python can read are attributes, 3 in all:
    'nameSpace', 'fileName', 'version'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlDirParser::Script::~Script()': the destructor: Python removes
      its C++ QQmlDirParser::Script by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlDirParser::Script is created at the first use, not by
      'QQmlDirParser::Script(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlDirParser::Script back gives a copy the ritual
      made for Python, in a new cute QQmlDirParser::Script.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTypeRevision = WAIT['QTypeRevision']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDirParser::Script'

    #  Qt's '~QQmlDirParser::Script()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlDirParser::Script behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QQmlDirParser6ScriptD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDirParser::Script, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    nameSpace = Field()
    fileName = Field()
    version = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nameSpace.GET
    def _getNameSpace(self) -> str:
      """
      Reads Qt's data member 'QString QQmlDirParser::Script::nameSpace'.
      """
      #  reads the data member QString QQmlDirParser::Script::nameSpace
      return self.uglySide.call(
          'ritual_get_13QQmlDirParser6Script9nameSpace',
      )

    @fileName.GET
    def _getFileName(self) -> str:
      """
      Reads Qt's data member 'QString QQmlDirParser::Script::fileName'.
      """
      #  reads the data member QString QQmlDirParser::Script::fileName
      return self.uglySide.call('ritual_get_13QQmlDirParser6Script8fileName')

    @version.GET
    def _getVersion(self) -> QTypeRevision:
      """
      Reads Qt's data member 'QTypeRevision QQmlDirParser::Script::version'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQmlDirParser::Script. It keeps this object
      alive while it is held.
      """
      #  reads the data member QTypeRevision QQmlDirParser::Script::version
      address = self.uglySide.call(
          'ritual_get_13QQmlDirParser6Script7version',
      )
      from ..QtCore import QTypeRevision
      return QTypeRevision._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nameSpace.SET
    def _setNameSpace(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlDirParser::Script::nameSpace'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('nameSpace', value, str)
      #  writes the data member QString QQmlDirParser::Script::nameSpace
      self.uglySide.call(
          'ritual_set_13QQmlDirParser6Script9nameSpace', value,
      )

    @fileName.SET
    def _setFileName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlDirParser::Script::fileName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('fileName', value, str)
      #  writes the data member QString QQmlDirParser::Script::fileName
      self.uglySide.call('ritual_set_13QQmlDirParser6Script8fileName', value)

    @version.SET
    def _setVersion(self, value: QTypeRevision) -> None:
      """
      Writes Qt's data member 'QTypeRevision QQmlDirParser::Script::version'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QTypeRevision
      if not isinstance(value, QTypeRevision):
        raise TypeException('version', value, QTypeRevision)
      #  writes the data member QTypeRevision QQmlDirParser::Script::version
      self.uglySide.call(
          'ritual_set_13QQmlDirParser6Script7version', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Script:
      """
      Gives a new QQmlDirParser::Script made by Qt's copy constructor: a C++
      QQmlDirParser::Script of its own, which Python owns, holding what this
      one holds.
      """
      return QQmlDirParser.Script(self)

    def __deepcopy__(self, memo: dict) -> Script:
      """As '__copy__': C++ copies a QQmlDirParser::Script whole."""
      return QQmlDirParser.Script(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Script::Script()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-script.html#Script
      """
      #  QQmlDirParser::Script::Script()
      self._noteCreation(QQmlDirParser.Script, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser6ScriptC1Ev',
      ))

    @overload(str, str, QTypeRevision)
    def __init__(
        self,
        nameSpace: str,
        fileName: str,
        version: QTypeRevision,
    ) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Script::Script(const
      QString &nameSpace, const QString &fileName, QTypeRevision version)',
      which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-script.html#Script

      Parameters
      ----------

      nameSpace : str
        Passed on as it is: a QString is made of it for the call.

      fileName : str
        Passed on as it is: a QString is made of it for the call.

      version : QTypeRevision
        Passed on as a value: Qt reads the C++ QTypeRevision, which stays
        Python's own.
      """
      #  QQmlDirParser::Script::Script(const QString &nameSpace, const
      #      QString &fileName, QTypeRevision version)
      self._noteCreation(QQmlDirParser.Script, lambda: Rituals.callFrom(
          'QtQml',
          'ritual_ZN13QQmlDirParser6ScriptC1ERK7QStringS3_13QTypeRevision',
          nameSpace, fileName, self._valueOf(version),
      ))

    @overload(THIS)
    def __init__(self, other: QQmlDirParser.Script) -> None:
      """
      Notes what was given, for Qt's 'QQmlDirParser::Script::Script(const
      QQmlDirParser::Script &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmldirparser-script.html#Script

      Parameters
      ----------

      other : QQmlDirParser.Script
        Passed on as a value: Qt reads the C++ QQmlDirParser::Script, which
        stays Python's own.
      """
      #  QQmlDirParser::Script::Script(const QQmlDirParser::Script &other)
      self._noteCreation(QQmlDirParser.Script, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN13QQmlDirParser6ScriptC1ERKS0_',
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

  #  Qt's 'QList<QQmlDirParser::Script>': the list of QQmlDirParser::Script,
  #  which 'QList[Script]' gives. It is made here, so that there is one as
  #  soon as there can be a QQmlDirParser::Script. Qt has a name of its own
  #  for it.
  QQmlDirScripts = QList.createSpecialization(
      Script, 'value',
      name='QQmlDirScripts',
      make='ritual_list_make_QQmlDirParser__Script',
      add='ritual_list_add_QQmlDirParser__Script',
      size='ritual_list_size_QQmlDirParser__Script',
      at='ritual_list_at_QQmlDirParser__Script',
      drop='ritual_list_drop_QQmlDirParser__Script',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, str, str)
  @overload(NoneType, str, str)
  def checkNonRelative(
      item: Optional[str],
      typeName: str,
      fileName: str,
  ) -> None:
    """
    Calls Qt's 'void QQmlDirParser::checkNonRelative(const char *item, const
    QString &typeName, const QString &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldirparser.html#checkNonRelative

    Parameters
    ----------

    item : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlDirParser::checkNonRelative(const char *item, const QString
    #      &typeName, const QString &fileName)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN13QQmlDirParser16checkNonRelativeEPKcRK7QStringS4_',
        CuteMixin._bytesOf(item), typeName, fileName,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDirParser'

  #  Qt's '~QQmlDirParser()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlDirParser behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QQmlDirParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDirParser, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  _errors = Field()
  _typeNamespace = Field()
  _preferredPath = Field()
  _dependencies = Field()
  _imports = Field()
  _scripts = Field()
  _plugins = Field()
  _designerSupported = Field()
  _isStaticModule = Field()
  _isSystemModule = Field()
  _typeInfos = Field()
  _classNames = Field()
  _linkTarget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_errors.GET
  def _getErrors(self) -> QList[QQmlJS.DiagnosticMessage]:
    """
    Reads Qt's data member 'QList<QQmlJS::DiagnosticMessage>
    QQmlDirParser::_errors' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlDirParser. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<QQmlJS::DiagnosticMessage>
    #      QQmlDirParser::_errors
    address = self.uglySide.call('ritual_get_13QQmlDirParser7_errors')
    return QList[QQmlJS.DiagnosticMessage]._cuteInside(address, self)

  @_typeNamespace.GET
  def _getTypeNamespace(self) -> str:
    """
    Reads Qt's data member 'QString QQmlDirParser::_typeNamespace'.
    """
    #  reads the data member QString QQmlDirParser::_typeNamespace
    return self.uglySide.call('ritual_get_13QQmlDirParser14_typeNamespace')

  @_preferredPath.GET
  def _getPreferredPath(self) -> str:
    """
    Reads Qt's data member 'QString QQmlDirParser::_preferredPath'.
    """
    #  reads the data member QString QQmlDirParser::_preferredPath
    return self.uglySide.call('ritual_get_13QQmlDirParser14_preferredPath')

  @_dependencies.GET
  def _getDependencies(self) -> QList[Import]:
    """
    Reads Qt's data member 'QList<QQmlDirParser::Import>
    QQmlDirParser::_dependencies' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlDirParser.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<Import> QQmlDirParser::_dependencies
    address = self.uglySide.call('ritual_get_13QQmlDirParser13_dependencies')
    return QList[QQmlDirParser.Import]._cuteInside(address, self)

  @_imports.GET
  def _getImports(self) -> QList[Import]:
    """
    Reads Qt's data member 'QList<QQmlDirParser::Import>
    QQmlDirParser::_imports' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlDirParser. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Import> QQmlDirParser::_imports
    address = self.uglySide.call('ritual_get_13QQmlDirParser8_imports')
    return QList[QQmlDirParser.Import]._cuteInside(address, self)

  @_scripts.GET
  def _getScripts(self) -> QList[Script]:
    """
    Reads Qt's data member 'QList<QQmlDirParser::Script>
    QQmlDirParser::_scripts' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlDirParser. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Script> QQmlDirParser::_scripts
    address = self.uglySide.call('ritual_get_13QQmlDirParser8_scripts')
    return QList[QQmlDirParser.Script]._cuteInside(address, self)

  @_plugins.GET
  def _getPlugins(self) -> QList[Plugin]:
    """
    Reads Qt's data member 'QList<QQmlDirParser::Plugin>
    QQmlDirParser::_plugins' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlDirParser. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<Plugin> QQmlDirParser::_plugins
    address = self.uglySide.call('ritual_get_13QQmlDirParser8_plugins')
    return QList[QQmlDirParser.Plugin]._cuteInside(address, self)

  @_designerSupported.GET
  def _getDesignerSupported(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDirParser::_designerSupported'.
    """
    #  reads the data member bool QQmlDirParser::_designerSupported
    return self.uglySide.call(
        'ritual_get_13QQmlDirParser18_designerSupported',
    )

  @_isStaticModule.GET
  def _getIsStaticModule(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDirParser::_isStaticModule'.
    """
    #  reads the data member bool QQmlDirParser::_isStaticModule
    return self.uglySide.call('ritual_get_13QQmlDirParser15_isStaticModule')

  @_isSystemModule.GET
  def _getIsSystemModule(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDirParser::_isSystemModule'.
    """
    #  reads the data member bool QQmlDirParser::_isSystemModule
    return self.uglySide.call('ritual_get_13QQmlDirParser15_isSystemModule')

  @_typeInfos.GET
  def _getTypeInfos(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlDirParser::_typeInfos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlDirParser. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QQmlDirParser::_typeInfos
    address = self.uglySide.call('ritual_get_13QQmlDirParser10_typeInfos')
    return QStringList._cuteInside(address, self)

  @_classNames.GET
  def _getClassNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlDirParser::_classNames' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlDirParser. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QQmlDirParser::_classNames
    address = self.uglySide.call('ritual_get_13QQmlDirParser11_classNames')
    return QStringList._cuteInside(address, self)

  @_linkTarget.GET
  def _getLinkTarget(self) -> str:
    """
    Reads Qt's data member 'QString QQmlDirParser::_linkTarget'.
    """
    #  reads the data member QString QQmlDirParser::_linkTarget
    return self.uglySide.call('ritual_get_13QQmlDirParser11_linkTarget')

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QQmlDirParser::hasError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#hasError
    """
    #  bool QQmlDirParser::hasError() const
    return self.uglySide.call('ritual_ZNK13QQmlDirParser8hasErrorEv')

  @overload(str)
  def errors(self, uri: str) -> QList[QQmlJS.DiagnosticMessage]:
    """
    Calls Qt's 'QList<QQmlJS::DiagnosticMessage> QQmlDirParser::errors(const
    QString &uri) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#errors

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QQmlJS.DiagnosticMessage]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJS::DiagnosticMessage> QQmlDirParser::errors(const QString
    #      &uri) const
    address = self.uglySide.call(
        'ritual_ZNK13QQmlDirParser6errorsERK7QString', uri,
    )
    return QList[QQmlJS.DiagnosticMessage]._cuteOwning(address)

  def hasTypeNamespace(self) -> bool:
    """
    Calls Qt's 'bool QQmlDirParser::hasTypeNamespace() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldirparser.html#hasTypeNamespace
    """
    #  bool QQmlDirParser::hasTypeNamespace() const
    return self.uglySide.call(
        'ritual_ZNK13QQmlDirParser16hasTypeNamespaceEv',
    )

  def typeNamespace(self) -> str:
    """
    Calls Qt's 'QString QQmlDirParser::typeNamespace() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#typeNamespace

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlDirParser::typeNamespace() const
    return self.uglySide.call('ritual_ZNK13QQmlDirParser13typeNamespaceEv')

  def dependencies(self) -> QList[Import]:
    """
    Calls Qt's 'QList<Import> QQmlDirParser::dependencies() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#dependencies

    Returns
    -------

    QList[Import]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Import> QQmlDirParser::dependencies() const
    address = self.uglySide.call('ritual_ZNK13QQmlDirParser12dependenciesEv')
    return QList[QQmlDirParser.Import]._cuteOwning(address)

  def imports(self) -> QList[Import]:
    """
    Calls Qt's 'QList<Import> QQmlDirParser::imports() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#imports

    Returns
    -------

    QList[Import]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Import> QQmlDirParser::imports() const
    address = self.uglySide.call('ritual_ZNK13QQmlDirParser7importsEv')
    return QList[QQmlDirParser.Import]._cuteOwning(address)

  def scripts(self) -> QList[Script]:
    """
    Calls Qt's 'QList<Script> QQmlDirParser::scripts() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#scripts

    Returns
    -------

    QList[Script]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Script> QQmlDirParser::scripts() const
    address = self.uglySide.call('ritual_ZNK13QQmlDirParser7scriptsEv')
    return QList[QQmlDirParser.Script]._cuteOwning(address)

  def plugins(self) -> QList[Plugin]:
    """
    Calls Qt's 'QList<Plugin> QQmlDirParser::plugins() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#plugins

    Returns
    -------

    QList[Plugin]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Plugin> QQmlDirParser::plugins() const
    address = self.uglySide.call('ritual_ZNK13QQmlDirParser7pluginsEv')
    return QList[QQmlDirParser.Plugin]._cuteOwning(address)

  def designerSupported(self) -> bool:
    """
    Calls Qt's 'bool QQmlDirParser::designerSupported() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldirparser.html#designerSupported
    """
    #  bool QQmlDirParser::designerSupported() const
    return self.uglySide.call(
        'ritual_ZNK13QQmlDirParser17designerSupportedEv',
    )

  def isStaticModule(self) -> bool:
    """
    Calls Qt's 'bool QQmlDirParser::isStaticModule() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#isStaticModule
    """
    #  bool QQmlDirParser::isStaticModule() const
    return self.uglySide.call('ritual_ZNK13QQmlDirParser14isStaticModuleEv')

  def isSystemModule(self) -> bool:
    """
    Calls Qt's 'bool QQmlDirParser::isSystemModule() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#isSystemModule
    """
    #  bool QQmlDirParser::isSystemModule() const
    return self.uglySide.call('ritual_ZNK13QQmlDirParser14isSystemModuleEv')

  def typeInfos(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlDirParser::typeInfos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#typeInfos

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlDirParser::typeInfos() const
    address = self.uglySide.call('ritual_ZNK13QQmlDirParser9typeInfosEv')
    return QStringList._cuteOwning(address)

  def classNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlDirParser::classNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#classNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlDirParser::classNames() const
    address = self.uglySide.call('ritual_ZNK13QQmlDirParser10classNamesEv')
    return QStringList._cuteOwning(address)

  def preferredPath(self) -> str:
    """
    Calls Qt's 'QString QQmlDirParser::preferredPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#preferredPath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlDirParser::preferredPath() const
    return self.uglySide.call('ritual_ZNK13QQmlDirParser13preferredPathEv')

  def linkTarget(self) -> str:
    """
    Calls Qt's 'QString QQmlDirParser::linkTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#linkTarget

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlDirParser::linkTarget() const
    return self.uglySide.call('ritual_ZNK13QQmlDirParser10linkTargetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_errors.SET
  def _setErrors(self, value: QList[QQmlJS.DiagnosticMessage]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJS::DiagnosticMessage>
    QQmlDirParser::_errors'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJS.DiagnosticMessage](value)
    if not isinstance(value, QList[QQmlJS.DiagnosticMessage]):
      raise TypeException('_errors', value, QList[QQmlJS.DiagnosticMessage])
    #  writes the data member QList<QQmlJS::DiagnosticMessage>
    #      QQmlDirParser::_errors
    self.uglySide.call(
        'ritual_set_13QQmlDirParser7_errors', self._valueOf(value),
    )

  @_typeNamespace.SET
  def _setTypeNamespace(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlDirParser::_typeNamespace'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('_typeNamespace', value, str)
    #  writes the data member QString QQmlDirParser::_typeNamespace
    self.uglySide.call('ritual_set_13QQmlDirParser14_typeNamespace', value)

  @_preferredPath.SET
  def _setPreferredPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlDirParser::_preferredPath'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('_preferredPath', value, str)
    #  writes the data member QString QQmlDirParser::_preferredPath
    self.uglySide.call('ritual_set_13QQmlDirParser14_preferredPath', value)

  @_dependencies.SET
  def _setDependencies(self, value: QList[Import]) -> None:
    """
    Writes Qt's data member 'QList<QQmlDirParser::Import>
    QQmlDirParser::_dependencies'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDirParser.Import](value)
    if not isinstance(value, QList[QQmlDirParser.Import]):
      raise TypeException(
          '_dependencies', value, QList[QQmlDirParser.Import])
    #  writes the data member QList<Import> QQmlDirParser::_dependencies
    self.uglySide.call(
        'ritual_set_13QQmlDirParser13_dependencies', self._valueOf(value),
    )

  @_imports.SET
  def _setImports(self, value: QList[Import]) -> None:
    """
    Writes Qt's data member 'QList<QQmlDirParser::Import>
    QQmlDirParser::_imports'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDirParser.Import](value)
    if not isinstance(value, QList[QQmlDirParser.Import]):
      raise TypeException('_imports', value, QList[QQmlDirParser.Import])
    #  writes the data member QList<Import> QQmlDirParser::_imports
    self.uglySide.call(
        'ritual_set_13QQmlDirParser8_imports', self._valueOf(value),
    )

  @_scripts.SET
  def _setScripts(self, value: QList[Script]) -> None:
    """
    Writes Qt's data member 'QList<QQmlDirParser::Script>
    QQmlDirParser::_scripts'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDirParser.Script](value)
    if not isinstance(value, QList[QQmlDirParser.Script]):
      raise TypeException('_scripts', value, QList[QQmlDirParser.Script])
    #  writes the data member QList<Script> QQmlDirParser::_scripts
    self.uglySide.call(
        'ritual_set_13QQmlDirParser8_scripts', self._valueOf(value),
    )

  @_plugins.SET
  def _setPlugins(self, value: QList[Plugin]) -> None:
    """
    Writes Qt's data member 'QList<QQmlDirParser::Plugin>
    QQmlDirParser::_plugins'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDirParser.Plugin](value)
    if not isinstance(value, QList[QQmlDirParser.Plugin]):
      raise TypeException('_plugins', value, QList[QQmlDirParser.Plugin])
    #  writes the data member QList<Plugin> QQmlDirParser::_plugins
    self.uglySide.call(
        'ritual_set_13QQmlDirParser8_plugins', self._valueOf(value),
    )

  @_designerSupported.SET
  def _setDesignerSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDirParser::_designerSupported'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_designerSupported', value, bool)
    #  writes the data member bool QQmlDirParser::_designerSupported
    self.uglySide.call(
        'ritual_set_13QQmlDirParser18_designerSupported', value,
    )

  @_isStaticModule.SET
  def _setIsStaticModule(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDirParser::_isStaticModule'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_isStaticModule', value, bool)
    #  writes the data member bool QQmlDirParser::_isStaticModule
    self.uglySide.call('ritual_set_13QQmlDirParser15_isStaticModule', value)

  @_isSystemModule.SET
  def _setIsSystemModule(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDirParser::_isSystemModule'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_isSystemModule', value, bool)
    #  writes the data member bool QQmlDirParser::_isSystemModule
    self.uglySide.call('ritual_set_13QQmlDirParser15_isSystemModule', value)

  @_typeInfos.SET
  def _setTypeInfos(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlDirParser::_typeInfos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('_typeInfos', value, QStringList)
    #  writes the data member QStringList QQmlDirParser::_typeInfos
    self.uglySide.call(
        'ritual_set_13QQmlDirParser10_typeInfos', self._valueOf(value),
    )

  @_classNames.SET
  def _setClassNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlDirParser::_classNames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('_classNames', value, QStringList)
    #  writes the data member QStringList QQmlDirParser::_classNames
    self.uglySide.call(
        'ritual_set_13QQmlDirParser11_classNames', self._valueOf(value),
    )

  @_linkTarget.SET
  def _setLinkTarget(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlDirParser::_linkTarget'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('_linkTarget', value, str)
    #  writes the data member QString QQmlDirParser::_linkTarget
    self.uglySide.call('ritual_set_13QQmlDirParser11_linkTarget', value)

  @overload(WAIT['QQmlJS.DiagnosticMessage'])
  def setError(self, e: QQmlJS.DiagnosticMessage) -> None:
    """
    Calls Qt's 'void QQmlDirParser::setError(const QQmlJS::DiagnosticMessage
    &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#setError

    Parameters
    ----------

    e : QQmlJS.DiagnosticMessage
      Passed on as a value: Qt reads the C++ QQmlJS::DiagnosticMessage, which
      stays Python's own.
    """
    #  void QQmlDirParser::setError(const QQmlJS::DiagnosticMessage &a0)
    self.uglySide.call(
        'ritual_ZN13QQmlDirParser8setErrorERKN6QQmlJS17DiagnosticMessageE',
        self._valueOf(e),
    )

  @overload(str)
  def setTypeNamespace(self, s: str) -> None:
    """
    Calls Qt's 'void QQmlDirParser::setTypeNamespace(const QString &s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldirparser.html#setTypeNamespace

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlDirParser::setTypeNamespace(const QString &s)
    self.uglySide.call(
        'ritual_ZN13QQmlDirParser16setTypeNamespaceERK7QString', s,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlDirParser:
    """
    Gives a new QQmlDirParser made by Qt's copy constructor: a C++
    QQmlDirParser of its own, which Python owns, holding what this one holds.
    """
    return QQmlDirParser(self)

  def __deepcopy__(self, memo: dict) -> QQmlDirParser:
    """As '__copy__': C++ copies a QQmlDirParser whole."""
    return QQmlDirParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlDirParser::QQmlDirParser()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#QQmlDirParser
    """
    #  QQmlDirParser::QQmlDirParser()
    self._noteCreation(QQmlDirParser, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlDirParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlDirParser) -> None:
    """
    Notes what was given, for Qt's 'QQmlDirParser::QQmlDirParser(const
    QQmlDirParser &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#QQmlDirParser

    Parameters
    ----------

    other : QQmlDirParser
      Passed on as a value: Qt reads the C++ QQmlDirParser, which stays
      Python's own.
    """
    #  QQmlDirParser::QQmlDirParser(const QQmlDirParser &other)
    self._noteCreation(QQmlDirParser, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlDirParserC1ERKS_', self._valueOf(other),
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlDirParser::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#clear
    """
    #  void QQmlDirParser::clear()
    self.uglySide.call('ritual_ZN13QQmlDirParser5clearEv')

  @overload(str)
  def parse(self, source: str) -> bool:
    """
    Calls Qt's 'bool QQmlDirParser::parse(const QString &source)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#parse

    Parameters
    ----------

    source : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlDirParser::parse(const QString &source)
    return self.uglySide.call(
        'ritual_ZN13QQmlDirParser5parseERK7QString', source,
    )

  def disambiguateFileSelectors(self) -> None:
    """
    Calls Qt's 'void QQmlDirParser::disambiguateFileSelectors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldirparser.html#disambiguateFileSelectors
    """
    #  void QQmlDirParser::disambiguateFileSelectors()
    self.uglySide.call(
        'ritual_ZN13QQmlDirParser25disambiguateFileSelectorsEv',
    )

  @overload(int, int, str)
  def reportError(self, line: int, column: int, message: str) -> None:
    """
    Calls Qt's 'void QQmlDirParser::reportError(quint16 line, quint16 column,
    const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldirparser.html#reportError

    Parameters
    ----------

    line : int
      Passed on as it is.

    column : int
      Passed on as it is.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlDirParser::reportError(quint16 line, quint16 column, const
    #      QString &message)
    self.uglySide.call(
        'ritual_ZN13QQmlDirParser11reportErrorEttRK7QString',
        line, column, message,
    )

  @overload(str, str, QTypeRevision)
  def insertComponentOrScript(
      self,
      name: str,
      fileName: str,
      version: QTypeRevision,
  ) -> None:
    """
    Calls Qt's 'void QQmlDirParser::insertComponentOrScript(const QString
    &name, const QString &fileName, QTypeRevision version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldirparser.html#insertComponentOrScript

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  void QQmlDirParser::insertComponentOrScript(const QString &name, const
    #      QString &fileName, QTypeRevision version)
    self.uglySide.call(
        'ritual_ZN13QQmlDirParser23insertComponentOrScriptERK7QStringS2_13Q'
        'TypeRevision',
        name, fileName, self._valueOf(version),
    )

  @staticmethod
  def components(*__, **_) -> Never:
    """
    Qt's 'QMultiHash<QString, Component> QQmlDirParser::components() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlDirParser.components' has no cute function yet. Qt's "
        "'QMultiHash<QString, Component> QQmlDirParser::components() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def scanQuotedWord(*__, **_) -> Never:
    """
    Qt's 'QString QQmlDirParser::scanQuotedWord(const QChar *&ch, quint16
    lineNumber, quint16 columnNumber)': takes or gives a type that cannot be
    passed yet: const QChar *&.
    """
    raise NotImplementedError(
        "'QQmlDirParser.scanQuotedWord' has no cute function yet. Qt's "
        "'QString QQmlDirParser::scanQuotedWord(const QChar *&ch, quint16 "
        "lineNumber, quint16 columnNumber)': takes or gives a type that "
        "cannot be passed yet: const QChar *&.")
