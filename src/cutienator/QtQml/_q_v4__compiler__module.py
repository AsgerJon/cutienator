"""
QV4::Compiler::Module binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Compiler::Module to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QV4, QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Module(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Compiler::Module: a plain Python object standing
  in front of one C++ QV4::Compiler::Module.

  C++ hands a QV4::Compiler::Module around as a copy, so every C++
  QV4::Compiler::Module behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::Module that has a ritual and that
  Python can call so far, 1 name in all: 'newContext'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Compiler::Module that Python can read are attributes, 15 in all:
  'functions', 'blocks', 'classes', 'templateObjects', 'rootContext',
  'fileName', 'finalUrl', 'sourceTimeStamp', 'unitFlags', 'debugMode',
  'localExportEntries', 'indirectExportEntries', 'starExportEntries',
  'importEntries', 'moduleRequests'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::Module::~Module()': the destructor: Python removes
    its C++ QV4::Compiler::Module by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Compiler::Module is created at the first use, not by
    'QV4::Compiler::Module(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::Module back gives a copy the ritual
    made for Python, in a new cute QV4::Compiler::Module.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::Module'

  #  Qt's '~QV4::Compiler::Module()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::Compiler::Module behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler6ModuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::Module, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  functions = Field()
  blocks = Field()
  classes = Field()
  templateObjects = Field()
  rootContext = Field()
  fileName = Field()
  finalUrl = Field()
  sourceTimeStamp = Field()
  unitFlags = Field()
  debugMode = Field()
  localExportEntries = Field()
  indirectExportEntries = Field()
  starExportEntries = Field()
  importEntries = Field()
  moduleRequests = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functions.GET
  def _getFunctions(self) -> QList[QV4.Compiler.Context]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::Context *>
    QV4::Compiler::Module::functions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Context *>
    #      QV4::Compiler::Module::functions
    address = self.uglySide.call('ritual_get_3QV48Compiler6Module9functions')
    return QList[QV4.Compiler.Context]._cuteInside(address, self)

  @blocks.GET
  def _getBlocks(self) -> QList[QV4.Compiler.Context]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::Context *>
    QV4::Compiler::Module::blocks' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Context *> QV4::Compiler::Module::blocks
    address = self.uglySide.call('ritual_get_3QV48Compiler6Module6blocks')
    return QList[QV4.Compiler.Context]._cuteInside(address, self)

  @classes.GET
  def _getClasses(self) -> QList[QV4.Compiler.Class]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::Class>
    QV4::Compiler::Module::classes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Class> QV4::Compiler::Module::classes
    address = self.uglySide.call('ritual_get_3QV48Compiler6Module7classes')
    return QList[QV4.Compiler.Class]._cuteInside(address, self)

  @templateObjects.GET
  def _getTemplateObjects(self) -> QList[QV4.Compiler.TemplateObject]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::TemplateObject>
    QV4::Compiler::Module::templateObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<TemplateObject>
    #      QV4::Compiler::Module::templateObjects
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module15templateObjects',
    )
    return QList[QV4.Compiler.TemplateObject]._cuteInside(address, self)

  @rootContext.GET
  def _getRootContext(self) -> Optional[QV4.Compiler.Context]:
    """
    Reads Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Module::rootContext'.
    """
    #  reads the data member Context * QV4::Compiler::Module::rootContext
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module11rootContext',
    )
    return QV4.Compiler.Context._cuteAt(address)

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::Module::fileName'.
    """
    #  reads the data member QString QV4::Compiler::Module::fileName
    return self.uglySide.call('ritual_get_3QV48Compiler6Module8fileName')

  @finalUrl.GET
  def _getFinalUrl(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::Module::finalUrl'.
    """
    #  reads the data member QString QV4::Compiler::Module::finalUrl
    return self.uglySide.call('ritual_get_3QV48Compiler6Module8finalUrl')

  @sourceTimeStamp.GET
  def _getSourceTimeStamp(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QV4::Compiler::Module::sourceTimeStamp'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QV4::Compiler::Module. It keeps this object alive
    while it is held.
    """
    #  reads the data member QDateTime QV4::Compiler::Module::sourceTimeStamp
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module15sourceTimeStamp',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  @unitFlags.GET
  def _getUnitFlags(self) -> int:
    """
    Reads Qt's data member 'uint QV4::Compiler::Module::unitFlags'.
    """
    #  reads the data member uint QV4::Compiler::Module::unitFlags
    return self.uglySide.call('ritual_get_3QV48Compiler6Module9unitFlags')

  @debugMode.GET
  def _getDebugMode(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Module::debugMode'.
    """
    #  reads the data member bool QV4::Compiler::Module::debugMode
    return self.uglySide.call('ritual_get_3QV48Compiler6Module9debugMode')

  @localExportEntries.GET
  def _getLocalExportEntries(self) -> QList[QV4.Compiler.ExportEntry]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Module::localExportEntries' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ExportEntry>
    #      QV4::Compiler::Module::localExportEntries
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module18localExportEntries',
    )
    return QList[QV4.Compiler.ExportEntry]._cuteInside(address, self)

  @indirectExportEntries.GET
  def _getIndirectExportEntries(self) -> QList[QV4.Compiler.ExportEntry]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Module::indirectExportEntries' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ExportEntry>
    #      QV4::Compiler::Module::indirectExportEntries
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module21indirectExportEntries',
    )
    return QList[QV4.Compiler.ExportEntry]._cuteInside(address, self)

  @starExportEntries.GET
  def _getStarExportEntries(self) -> QList[QV4.Compiler.ExportEntry]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Module::starExportEntries' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ExportEntry>
    #      QV4::Compiler::Module::starExportEntries
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module17starExportEntries',
    )
    return QList[QV4.Compiler.ExportEntry]._cuteInside(address, self)

  @importEntries.GET
  def _getImportEntries(self) -> QList[QV4.Compiler.ImportEntry]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::ImportEntry>
    QV4::Compiler::Module::importEntries' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ImportEntry>
    #      QV4::Compiler::Module::importEntries
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module13importEntries',
    )
    return QList[QV4.Compiler.ImportEntry]._cuteInside(address, self)

  @moduleRequests.GET
  def _getModuleRequests(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QV4::Compiler::Module::moduleRequests' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::Module. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QV4::Compiler::Module::moduleRequests
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler6Module14moduleRequests',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functions.SET
  def _setFunctions(self, value: QList[QV4.Compiler.Context]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::Context *>
    QV4::Compiler::Module::functions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.Context](value)
    if not isinstance(value, QList[QV4.Compiler.Context]):
      raise TypeException('functions', value, QList[QV4.Compiler.Context])
    #  writes the data member QList<Context *>
    #      QV4::Compiler::Module::functions
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module9functions', self._valueOf(value),
    )

  @blocks.SET
  def _setBlocks(self, value: QList[QV4.Compiler.Context]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::Context *>
    QV4::Compiler::Module::blocks'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.Context](value)
    if not isinstance(value, QList[QV4.Compiler.Context]):
      raise TypeException('blocks', value, QList[QV4.Compiler.Context])
    #  writes the data member QList<Context *> QV4::Compiler::Module::blocks
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module6blocks', self._valueOf(value),
    )

  @classes.SET
  def _setClasses(self, value: QList[QV4.Compiler.Class]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::Class>
    QV4::Compiler::Module::classes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.Class](value)
    if not isinstance(value, QList[QV4.Compiler.Class]):
      raise TypeException('classes', value, QList[QV4.Compiler.Class])
    #  writes the data member QList<Class> QV4::Compiler::Module::classes
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module7classes', self._valueOf(value),
    )

  @templateObjects.SET
  def _setTemplateObjects(
      self,
      value: QList[QV4.Compiler.TemplateObject],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::TemplateObject>
    QV4::Compiler::Module::templateObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.TemplateObject](value)
    if not isinstance(value, QList[QV4.Compiler.TemplateObject]):
      raise TypeException(
          'templateObjects', value, QList[QV4.Compiler.TemplateObject])
    #  writes the data member QList<TemplateObject>
    #      QV4::Compiler::Module::templateObjects
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module15templateObjects',
        self._valueOf(value),
    )

  @rootContext.SET
  def _setRootContext(self, value: QV4.Compiler.Context) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Module::rootContext'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.Context, NoneType)):
      raise TypeException(
          'rootContext', value, QV4.Compiler.Context, NoneType)
    #  writes the data member Context * QV4::Compiler::Module::rootContext
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module11rootContext',
        self._addressOf(value),
    )

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::Module::fileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString QV4::Compiler::Module::fileName
    self.uglySide.call('ritual_set_3QV48Compiler6Module8fileName', value)

  @finalUrl.SET
  def _setFinalUrl(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::Module::finalUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('finalUrl', value, str)
    #  writes the data member QString QV4::Compiler::Module::finalUrl
    self.uglySide.call('ritual_set_3QV48Compiler6Module8finalUrl', value)

  @sourceTimeStamp.SET
  def _setSourceTimeStamp(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime
    QV4::Compiler::Module::sourceTimeStamp'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('sourceTimeStamp', value, QDateTime)
    #  writes the data member QDateTime
    #      QV4::Compiler::Module::sourceTimeStamp
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module15sourceTimeStamp',
        self._valueOf(value),
    )

  @unitFlags.SET
  def _setUnitFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::Compiler::Module::unitFlags'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unitFlags', value, int)
    #  writes the data member uint QV4::Compiler::Module::unitFlags
    self.uglySide.call('ritual_set_3QV48Compiler6Module9unitFlags', value)

  @debugMode.SET
  def _setDebugMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Module::debugMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('debugMode', value, bool)
    #  writes the data member bool QV4::Compiler::Module::debugMode
    self.uglySide.call('ritual_set_3QV48Compiler6Module9debugMode', value)

  @localExportEntries.SET
  def _setLocalExportEntries(
      self,
      value: QList[QV4.Compiler.ExportEntry],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Module::localExportEntries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.ExportEntry](value)
    if not isinstance(value, QList[QV4.Compiler.ExportEntry]):
      raise TypeException(
          'localExportEntries', value, QList[QV4.Compiler.ExportEntry])
    #  writes the data member QList<ExportEntry>
    #      QV4::Compiler::Module::localExportEntries
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module18localExportEntries',
        self._valueOf(value),
    )

  @indirectExportEntries.SET
  def _setIndirectExportEntries(
      self,
      value: QList[QV4.Compiler.ExportEntry],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Module::indirectExportEntries'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.ExportEntry](value)
    if not isinstance(value, QList[QV4.Compiler.ExportEntry]):
      raise TypeException(
          'indirectExportEntries', value, QList[QV4.Compiler.ExportEntry])
    #  writes the data member QList<ExportEntry>
    #      QV4::Compiler::Module::indirectExportEntries
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module21indirectExportEntries',
        self._valueOf(value),
    )

  @starExportEntries.SET
  def _setStarExportEntries(
      self,
      value: QList[QV4.Compiler.ExportEntry],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Module::starExportEntries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.ExportEntry](value)
    if not isinstance(value, QList[QV4.Compiler.ExportEntry]):
      raise TypeException(
          'starExportEntries', value, QList[QV4.Compiler.ExportEntry])
    #  writes the data member QList<ExportEntry>
    #      QV4::Compiler::Module::starExportEntries
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module17starExportEntries',
        self._valueOf(value),
    )

  @importEntries.SET
  def _setImportEntries(
      self,
      value: QList[QV4.Compiler.ImportEntry],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::ImportEntry>
    QV4::Compiler::Module::importEntries'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.ImportEntry](value)
    if not isinstance(value, QList[QV4.Compiler.ImportEntry]):
      raise TypeException(
          'importEntries', value, QList[QV4.Compiler.ImportEntry])
    #  writes the data member QList<ImportEntry>
    #      QV4::Compiler::Module::importEntries
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module13importEntries',
        self._valueOf(value),
    )

  @moduleRequests.SET
  def _setModuleRequests(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QV4::Compiler::Module::moduleRequests'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('moduleRequests', value, QStringList)
    #  writes the data member QStringList
    #      QV4::Compiler::Module::moduleRequests
    self.uglySide.call(
        'ritual_set_3QV48Compiler6Module14moduleRequests',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Module:
    """
    Gives a new QV4::Compiler::Module made by Qt's copy constructor: a C++
    QV4::Compiler::Module of its own, which Python owns, holding what this
    one holds.
    """
    return Module(self)

  def __deepcopy__(self, memo: dict) -> Module:
    """As '__copy__': C++ copies a QV4::Compiler::Module whole."""
    return Module(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str, bool)
  def __init__(self, fileName: str, finalUrl: str, debugMode: bool) -> None:
    """
    Notes what was given, for Qt's 'QV4::Compiler::Module::Module(const
    QString &fileName, const QString &finalUrl, bool debugMode)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-module.html#Module

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    finalUrl : str
      Passed on as it is: a QString is made of it for the call.

    debugMode : bool
      Passed on as it is.
    """
    #  QV4::Compiler::Module::Module(const QString &fileName, const QString
    #      &finalUrl, bool debugMode)
    self._noteCreation(Module, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler6ModuleC1ERK7QStringS4_b',
        fileName, finalUrl, debugMode,
    ))

  @overload(THIS)
  def __init__(self, other: Module) -> None:
    """
    Notes what was given, for Qt's 'QV4::Compiler::Module::Module(const
    QV4::Compiler::Module &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-module.html#Module

    Parameters
    ----------

    other : Module
      Passed on as a value: Qt reads the C++ QV4::Compiler::Module, which
      stays Python's own.
    """
    #  QV4::Compiler::Module::Module(const QV4::Compiler::Module &other)
    self._noteCreation(Module, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler6ModuleC1ERKS1_',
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

  @overload(
      WAIT['QQmlJS.AST.Node'], WAIT['QV4.Compiler.Context'],
      QV4.Compiler.ContextType,
  )
  @overload(WAIT['QQmlJS.AST.Node'], NoneType, QV4.Compiler.ContextType)
  @overload(NoneType, WAIT['QV4.Compiler.Context'], QV4.Compiler.ContextType)
  @overload(NoneType, NoneType, QV4.Compiler.ContextType)
  def newContext(
      self,
      node: Optional[QQmlJS.AST.Node],
      parent: Optional[QV4.Compiler.Context],
      compilationMode: QV4.Compiler.ContextType,
  ) -> Optional[QV4.Compiler.Context]:
    """
    Calls Qt's 'Context *QV4::Compiler::Module::newContext(QQmlJS::AST::Node
    *node, Context *parent, ContextType compilationMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-module.html#newContext

    Parameters
    ----------

    node : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QV4.Compiler.Context]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    compilationMode : QV4.Compiler.ContextType
      Passed on as its number.

    Returns
    -------

    Optional[QV4.Compiler.Context]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Context *QV4::Compiler::Module::newContext(QQmlJS::AST::Node *node,
    #      Context *parent, ContextType compilationMode)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler6Module10newContextEPN6QQmlJS3AST4NodeEPNS0_'
        '7ContextENS0_11ContextTypeE',
        self._addressOf(node), self._addressOf(parent),
        compilationMode.value,
    )
    return QV4.Compiler.Context._cuteAt(address)
