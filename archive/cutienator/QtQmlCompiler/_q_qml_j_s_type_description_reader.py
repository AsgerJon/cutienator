"""
QQmlJSTypeDescriptionReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstypedescriptionreader_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSTypeDescriptionReader to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from ..QtQml import QQmlJS
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QTypeRevision
  from . import QQmlJSMetaEnum, QQmlJSMetaMethod
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSMetaEnum = WAIT['QQmlJSMetaEnum']
  QQmlJSMetaMethod = WAIT['QQmlJSMetaMethod']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSTypeDescriptionReader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSTypeDescriptionReader: a plain Python object
  standing in front of one C++ QQmlJSTypeDescriptionReader.

  What exists
  -----------

  Every function of Qt's QQmlJSTypeDescriptionReader that has a ritual and
  that Python can call so far, 21 names in all: 'tr', '__call__',
  'errorMessage', 'warningMessage', 'readDocument', 'readModule',
  'readDependencies', 'readComponent', 'readParameter', 'readStringBinding',
  'readBoolBinding', 'readNumericBinding', 'readNumericVersionBinding',
  'readIntBinding', 'readExports', 'checkMetaObjectRevisions',
  'readStringList', 'readEnumValues', 'addError', 'addWarning', 'getArray'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQmlJSTypeDescriptionReader that Python can read are attributes, 8 in
  all: 'm_fileName', 'm_source', 'm_errorMessage', 'm_warningMessage',
  'm_objects', 'm_dependencies', 'm_currentCtorIndex',
  'm_currentMethodIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlJSTypeDescriptionReader::readSignalOrMethod(QQmlJS::AST::
    UiObjectDefinition *ast, bool isMethod, const QQmlJSScope::Ptr &scope)':
    names 'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'void
    QQmlJSTypeDescriptionReader::readProperty(QQmlJS::AST::UiObjectDefinition
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
  - Qt's 'void
    QQmlJSTypeDescriptionReader::readEnum(QQmlJS::AST::UiObjectDefinition
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
  - Qt's 'void
    QQmlJSTypeDescriptionReader::readAliases(QQmlJS::AST::UiScriptBinding
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
  - Qt's 'void
    QQmlJSTypeDescriptionReader::readInterfaces(QQmlJS::AST::UiScriptBinding
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
  - Qt's 'void QQmlJSTypeDescriptionReader::readDeferredNames(QQmlJS::AST::
    UiScriptBinding *ast, const QQmlJSScope::Ptr &scope)': names
    'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'void QQmlJSTypeDescriptionReader::readImmediateNames(QQmlJS::AST::
    UiScriptBinding *ast, const QQmlJSScope::Ptr &scope)': names
    'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'writes the data member QList<QQmlJSExportedScope> *
    QQmlJSTypeDescriptionReader::m_objects': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QStringList *
    QQmlJSTypeDescriptionReader::m_dependencies': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 33 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlJSTypeDescriptionReader is created at the first use, not by
    'QQmlJSTypeDescriptionReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJSTypeDescriptionReader.
  - Each name of Qt's QQmlJSTypeDescriptionReader that has no cute function
    yet, 'readAliases', 'readDeferredNames', 'readEnum',
    'readImmediateNames', 'readInterfaces', 'readProperty',
    'readSignalOrMethod', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(
      sourceText: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QQmlJSTypeDescriptionReader::tr(const char
    *sourceText, const char *disambiguation, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#tr

    Parameters
    ----------

    sourceText : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSTypeDescriptionReader::tr(const char *sourceText, const
    #      char *disambiguation, int n)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN27QQmlJSTypeDescriptionReader2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSTypeDescriptionReader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSTypeDescriptionReader, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_fileName = Field()
  m_source = Field()
  m_errorMessage = Field()
  m_warningMessage = Field()
  m_objects = Field()
  m_dependencies = Field()
  m_currentCtorIndex = Field()
  m_currentMethodIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileName.GET
  def _getM_fileName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSTypeDescriptionReader::m_fileName'.
    """
    #  reads the data member QString QQmlJSTypeDescriptionReader::m_fileName
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader10m_fileName',
    )

  @m_source.GET
  def _getM_source(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSTypeDescriptionReader::m_source'.
    """
    #  reads the data member QString QQmlJSTypeDescriptionReader::m_source
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader8m_source',
    )

  @m_errorMessage.GET
  def _getM_errorMessage(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlJSTypeDescriptionReader::m_errorMessage'.
    """
    #  reads the data member QString
    #      QQmlJSTypeDescriptionReader::m_errorMessage
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader14m_errorMessage',
    )

  @m_warningMessage.GET
  def _getM_warningMessage(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlJSTypeDescriptionReader::m_warningMessage'.
    """
    #  reads the data member QString
    #      QQmlJSTypeDescriptionReader::m_warningMessage
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader16m_warningMessage',
    )

  @m_objects.GET
  def _getM_objects(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<QQmlJSExportedScope> *
    QQmlJSTypeDescriptionReader::m_objects'.
    """
    #  reads the data member QList<QQmlJSExportedScope> *
    #      QQmlJSTypeDescriptionReader::m_objects
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader9m_objects',
    )

  @m_dependencies.GET
  def _getM_dependencies(self) -> Optional[int]:
    """
    Reads Qt's data member 'QStringList *
    QQmlJSTypeDescriptionReader::m_dependencies'.
    """
    #  reads the data member QStringList *
    #      QQmlJSTypeDescriptionReader::m_dependencies
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader14m_dependencies',
    )

  @m_currentCtorIndex.GET
  def _getM_currentCtorIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlJSTypeDescriptionReader::m_currentCtorIndex'.
    """
    #  reads the data member int
    #      QQmlJSTypeDescriptionReader::m_currentCtorIndex
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader18m_currentCtorIndex',
    )

  @m_currentMethodIndex.GET
  def _getM_currentMethodIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlJSTypeDescriptionReader::m_currentMethodIndex'.
    """
    #  reads the data member int
    #      QQmlJSTypeDescriptionReader::m_currentMethodIndex
    return self.uglySide.call(
        'ritual_get_27QQmlJSTypeDescriptionReader20m_currentMethodIndex',
    )

  def errorMessage(self) -> str:
    """
    Calls Qt's 'QString QQmlJSTypeDescriptionReader::errorMessage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#errorMessage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSTypeDescriptionReader::errorMessage() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlJSTypeDescriptionReader12errorMessageEv',
    )

  def warningMessage(self) -> str:
    """
    Calls Qt's 'QString QQmlJSTypeDescriptionReader::warningMessage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#warningMessage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSTypeDescriptionReader::warningMessage() const
    return self.uglySide.call(
        'ritual_ZNK27QQmlJSTypeDescriptionReader14warningMessageEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileName.SET
  def _setM_fileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlJSTypeDescriptionReader::m_fileName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fileName', value, str)
    #  writes the data member QString QQmlJSTypeDescriptionReader::m_fileName
    self.uglySide.call(
        'ritual_set_27QQmlJSTypeDescriptionReader10m_fileName', value,
    )

  @m_source.SET
  def _setM_source(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSTypeDescriptionReader::m_source'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_source', value, str)
    #  writes the data member QString QQmlJSTypeDescriptionReader::m_source
    self.uglySide.call(
        'ritual_set_27QQmlJSTypeDescriptionReader8m_source', value,
    )

  @m_errorMessage.SET
  def _setM_errorMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlJSTypeDescriptionReader::m_errorMessage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorMessage', value, str)
    #  writes the data member QString
    #      QQmlJSTypeDescriptionReader::m_errorMessage
    self.uglySide.call(
        'ritual_set_27QQmlJSTypeDescriptionReader14m_errorMessage', value,
    )

  @m_warningMessage.SET
  def _setM_warningMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlJSTypeDescriptionReader::m_warningMessage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_warningMessage', value, str)
    #  writes the data member QString
    #      QQmlJSTypeDescriptionReader::m_warningMessage
    self.uglySide.call(
        'ritual_set_27QQmlJSTypeDescriptionReader16m_warningMessage', value,
    )

  @m_currentCtorIndex.SET
  def _setM_currentCtorIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlJSTypeDescriptionReader::m_currentCtorIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentCtorIndex', value, int)
    #  writes the data member int
    #      QQmlJSTypeDescriptionReader::m_currentCtorIndex
    self.uglySide.call(
        'ritual_set_27QQmlJSTypeDescriptionReader18m_currentCtorIndex',
        value,
    )

  @m_currentMethodIndex.SET
  def _setM_currentMethodIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlJSTypeDescriptionReader::m_currentMethodIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentMethodIndex', value, int)
    #  writes the data member int
    #      QQmlJSTypeDescriptionReader::m_currentMethodIndex
    self.uglySide.call(
        'ritual_set_27QQmlJSTypeDescriptionReader20m_currentMethodIndex',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int)
  @overload(int, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def __call__(
      self,
      objects: Optional[int],
      dependencies: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSTypeDescriptionReader::operator()(QList<QQmlJSExportedScope>
    *objects, QStringList *dependencies)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#operator()

    Parameters
    ----------

    objects : Optional[int]
      The address of a 'QList<QQmlJSExportedScope>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    dependencies : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  bool
    #      QQmlJSTypeDescriptionReader::operator()(QList<QQmlJSExportedScope>
    #      *objects, QStringList *dependencies)
    return self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReaderclEP5QListIN6QQmlJS13Exporte'
        'dScopeI22QDeferredSharedPointerI11QQmlJSScopeEEEEPS0_I7QStringE',
        objects, dependencies,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str)
  def __init__(self, fileName: str, data: str) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSTypeDescriptionReader::QQmlJSTypeDescriptionReader(QString
    fileName, QString data)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    data : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJSTypeDescriptionReader::QQmlJSTypeDescriptionReader(QString
    #      fileName, QString data)
    self._noteCreation(QQmlJSTypeDescriptionReader, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN27QQmlJSTypeDescriptionReaderC1E7QStringS0_',
        fileName, data,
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

  @overload(WAIT['QQmlJS.AST.UiProgram'])
  @overload(NoneType)
  def readDocument(self, ast: Optional[QQmlJS.AST.UiProgram]) -> None:
    """
    Calls Qt's 'void
    QQmlJSTypeDescriptionReader::readDocument(QQmlJS::AST::UiProgram *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readDocument

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiProgram]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSTypeDescriptionReader::readDocument(QQmlJS::AST::UiProgram
    #      *ast)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader12readDocumentEPN6QQmlJS3AST'
        '9UiProgramE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'])
  @overload(NoneType)
  def readModule(self, ast: Optional[QQmlJS.AST.UiObjectDefinition]) -> None:
    """
    Calls Qt's 'void
    QQmlJSTypeDescriptionReader::readModule(QQmlJS::AST::UiObjectDefinition
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readModule

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSTypeDescriptionReader::readModule(QQmlJS::AST::
    #      UiObjectDefinition *ast)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader10readModuleEPN6QQmlJS3AST18'
        'UiObjectDefinitionE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readDependencies(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSTypeDescriptionReader::readDependencies(QQmlJS::AST::
    UiScriptBinding *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readDependencies

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSTypeDescriptionReader::readDependencies(QQmlJS::AST::
    #      UiScriptBinding *ast)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader16readDependenciesEPN6QQmlJS'
        '3AST15UiScriptBindingE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'])
  @overload(NoneType)
  def readComponent(
      self,
      ast: Optional[QQmlJS.AST.UiObjectDefinition],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSTypeDescriptionReader::readComponent(QQmlJS::AST::
    UiObjectDefinition *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readComponent

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSTypeDescriptionReader::readComponent(QQmlJS::AST::
    #      UiObjectDefinition *ast)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader13readComponentEPN6QQmlJS3AS'
        'T18UiObjectDefinitionE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'], QQmlJSMetaMethod)
  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'], NoneType)
  @overload(NoneType, QQmlJSMetaMethod)
  @overload(NoneType, NoneType)
  def readParameter(
      self,
      ast: Optional[QQmlJS.AST.UiObjectDefinition],
      metaMethod: Optional[QQmlJSMetaMethod],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSTypeDescriptionReader::readParameter(QQmlJS::AST::
    UiObjectDefinition *ast, QQmlJSMetaMethod *metaMethod)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readParameter

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    metaMethod : Optional[QQmlJSMetaMethod]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSTypeDescriptionReader::readParameter(QQmlJS::AST::
    #      UiObjectDefinition *ast, QQmlJSMetaMethod *metaMethod)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader13readParameterEPN6QQmlJS3AS'
        'T18UiObjectDefinitionEP16QQmlJSMetaMethod',
        self._addressOf(ast), self._addressOf(metaMethod),
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readStringBinding(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> str:
    """
    Calls Qt's 'QString
    QQmlJSTypeDescriptionReader::readStringBinding(QQmlJS::AST::
    UiScriptBinding *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readStringBinding

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSTypeDescriptionReader::readStringBinding(QQmlJS::AST::
    #      UiScriptBinding *ast)
    return self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader17readStringBindingEPN6QQmlJ'
        'S3AST15UiScriptBindingE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readBoolBinding(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSTypeDescriptionReader::readBoolBinding(QQmlJS::AST::UiScriptBinding
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readBoolBinding

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSTypeDescriptionReader::readBoolBinding(QQmlJS::AST::
    #      UiScriptBinding *ast)
    return self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader15readBoolBindingEPN6QQmlJS3'
        'AST15UiScriptBindingE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readNumericBinding(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> float:
    """
    Calls Qt's 'double
    QQmlJSTypeDescriptionReader::readNumericBinding(QQmlJS::AST::
    UiScriptBinding *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  double QQmlJSTypeDescriptionReader::readNumericBinding(QQmlJS::AST::
    #      UiScriptBinding *ast)
    return self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader18readNumericBindingEPN6QQml'
        'JS3AST15UiScriptBindingE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readNumericVersionBinding(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision
    QQmlJSTypeDescriptionReader::readNumericVersionBinding(QQmlJS::AST::
    UiScriptBinding *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision
    #      QQmlJSTypeDescriptionReader::readNumericVersionBinding(QQmlJS::
    #      AST::UiScriptBinding *ast)
    address = self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader25readNumericVersionBindingE'
        'PN6QQmlJS3AST15UiScriptBindingE',
        self._addressOf(ast),
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readIntBinding(self, ast: Optional[QQmlJS.AST.UiScriptBinding]) -> int:
    """
    Calls Qt's 'int
    QQmlJSTypeDescriptionReader::readIntBinding(QQmlJS::AST::UiScriptBinding
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readIntBinding

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQmlJSTypeDescriptionReader::readIntBinding(QQmlJS::AST::
    #      UiScriptBinding *ast)
    return self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader14readIntBindingEPN6QQmlJS3A'
        'ST15UiScriptBindingE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readExports(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> QList[QQmlJS.Export]:
    """
    Calls Qt's 'QList<QQmlJSScope::Export>
    QQmlJSTypeDescriptionReader::readExports(QQmlJS::AST::UiScriptBinding
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readExports

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QQmlJS.Export]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSScope::Export>
    #      QQmlJSTypeDescriptionReader::readExports(QQmlJS::AST::
    #      UiScriptBinding *ast)
    address = self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader11readExportsEPN6QQmlJS3AST1'
        '5UiScriptBindingE',
        self._addressOf(ast),
    )
    return QList[QQmlJS.Export]._cuteOwning(address)

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'], int)
  @overload(WAIT['QQmlJS.AST.UiScriptBinding'], NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def checkMetaObjectRevisions(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
      exports: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSTypeDescriptionReader::checkMetaObjectRevisions(QQmlJS::AST::
    UiScriptBinding *ast, QList<QQmlJSScope::Export> *exports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exports : Optional[int]
      The address of a 'QList<QQmlJSScope::Export>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQmlJSTypeDescriptionReader::checkMetaObjectRevisions(QQmlJS::
    #      AST::UiScriptBinding *ast, QList<QQmlJSScope::Export> *exports)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader24checkMetaObjectRevisionsEP'
        'N6QQmlJS3AST15UiScriptBindingEP5QListINS0_6ExportEE',
        self._addressOf(ast), exports,
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def readStringList(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> QStringList:
    """
    Calls Qt's 'QStringList
    QQmlJSTypeDescriptionReader::readStringList(QQmlJS::AST::UiScriptBinding
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readStringList

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSTypeDescriptionReader::readStringList(QQmlJS::AST::
    #      UiScriptBinding *ast)
    address = self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader14readStringListEPN6QQmlJS3A'
        'ST15UiScriptBindingE',
        self._addressOf(ast),
    )
    return QStringList._cuteOwning(address)

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'], QQmlJSMetaEnum)
  @overload(WAIT['QQmlJS.AST.UiScriptBinding'], NoneType)
  @overload(NoneType, QQmlJSMetaEnum)
  @overload(NoneType, NoneType)
  def readEnumValues(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
      metaEnum: Optional[QQmlJSMetaEnum],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSTypeDescriptionReader::readEnumValues(QQmlJS::AST::UiScriptBinding
    *ast, QQmlJSMetaEnum *metaEnum)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#readEnumValues

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    metaEnum : Optional[QQmlJSMetaEnum]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSTypeDescriptionReader::readEnumValues(QQmlJS::AST::
    #      UiScriptBinding *ast, QQmlJSMetaEnum *metaEnum)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader14readEnumValuesEPN6QQmlJS3A'
        'ST15UiScriptBindingEP14QQmlJSMetaEnum',
        self._addressOf(ast), self._addressOf(metaEnum),
    )

  @overload(WAIT['QQmlJS.SourceLocation'], str)
  def addError(self, loc: QQmlJS.SourceLocation, message: str) -> None:
    """
    Calls Qt's 'void QQmlJSTypeDescriptionReader::addError(const
    QQmlJS::SourceLocation &loc, const QString &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#addError

    Parameters
    ----------

    loc : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSTypeDescriptionReader::addError(const
    #      QQmlJS::SourceLocation &loc, const QString &message)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader8addErrorERKN6QQmlJS14Source'
        'LocationERK7QString',
        self._valueOf(loc), message,
    )

  @overload(WAIT['QQmlJS.SourceLocation'], str)
  def addWarning(self, loc: QQmlJS.SourceLocation, message: str) -> None:
    """
    Calls Qt's 'void QQmlJSTypeDescriptionReader::addWarning(const
    QQmlJS::SourceLocation &loc, const QString &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#addWarning

    Parameters
    ----------

    loc : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSTypeDescriptionReader::addWarning(const
    #      QQmlJS::SourceLocation &loc, const QString &message)
    self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader10addWarningERKN6QQmlJS14Sou'
        'rceLocationERK7QString',
        self._valueOf(loc), message,
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def getArray(
      self,
      ast: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> Optional[QQmlJS.AST.ArrayPattern]:
    """
    Calls Qt's 'QQmlJS::AST::ArrayPattern
    *QQmlJSTypeDescriptionReader::getArray(QQmlJS::AST::UiScriptBinding
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljstypedescriptionreader.html#getArray

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlJS.AST.ArrayPattern]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlJS::AST::ArrayPattern
    #      *QQmlJSTypeDescriptionReader::getArray(QQmlJS::AST::
    #      UiScriptBinding *ast)
    address = self.uglySide.call(
        'ritual_ZN27QQmlJSTypeDescriptionReader8getArrayEPN6QQmlJS3AST15UiS'
        'criptBindingE',
        self._addressOf(ast),
    )
    return QQmlJS.AST.ArrayPattern._cuteAt(address)

  @staticmethod
  def readAliases(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlJSTypeDescriptionReader::readAliases(QQmlJS::AST::UiScriptBinding
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSTypeDescriptionReader.readAliases' has no cute function "
        "yet. Qt's 'void "
        "QQmlJSTypeDescriptionReader::readAliases(QQmlJS::AST::UiScriptBindi"
        "ng *ast, const QQmlJSScope::Ptr &scope)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def readDeferredNames(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSTypeDescriptionReader::readDeferredNames(QQmlJS::AST::
    UiScriptBinding *ast, const QQmlJSScope::Ptr &scope)': names
    'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSTypeDescriptionReader.readDeferredNames' has no cute "
        "function yet. Qt's 'void "
        "QQmlJSTypeDescriptionReader::readDeferredNames(QQmlJS::AST::UiScrip"
        "tBinding *ast, const QQmlJSScope::Ptr &scope)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def readEnum(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlJSTypeDescriptionReader::readEnum(QQmlJS::AST::UiObjectDefinition
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSTypeDescriptionReader.readEnum' has no cute function yet. "
        "Qt's 'void "
        "QQmlJSTypeDescriptionReader::readEnum(QQmlJS::AST::UiObjectDefiniti"
        "on *ast, const QQmlJSScope::Ptr &scope)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def readImmediateNames(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSTypeDescriptionReader::readImmediateNames(QQmlJS::AST::
    UiScriptBinding *ast, const QQmlJSScope::Ptr &scope)': names
    'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSTypeDescriptionReader.readImmediateNames' has no cute "
        "function yet. Qt's 'void "
        "QQmlJSTypeDescriptionReader::readImmediateNames(QQmlJS::AST::UiScri"
        "ptBinding *ast, const QQmlJSScope::Ptr &scope)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def readInterfaces(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlJSTypeDescriptionReader::readInterfaces(QQmlJS::AST::UiScriptBinding
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSTypeDescriptionReader.readInterfaces' has no cute function "
        "yet. Qt's 'void "
        "QQmlJSTypeDescriptionReader::readInterfaces(QQmlJS::AST::UiScriptBi"
        "nding *ast, const QQmlJSScope::Ptr &scope)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def readProperty(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlJSTypeDescriptionReader::readProperty(QQmlJS::AST::UiObjectDefinition
    *ast, const QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSTypeDescriptionReader.readProperty' has no cute function "
        "yet. Qt's 'void "
        "QQmlJSTypeDescriptionReader::readProperty(QQmlJS::AST::UiObjectDefi"
        "nition *ast, const QQmlJSScope::Ptr &scope)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def readSignalOrMethod(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSTypeDescriptionReader::readSignalOrMethod(QQmlJS::AST::
    UiObjectDefinition *ast, bool isMethod, const QQmlJSScope::Ptr &scope)':
    names 'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSTypeDescriptionReader.readSignalOrMethod' has no cute "
        "function yet. Qt's 'void "
        "QQmlJSTypeDescriptionReader::readSignalOrMethod(QQmlJS::AST::UiObje"
        "ctDefinition *ast, bool isMethod, const QQmlJSScope::Ptr &scope)': "
        "names 'QQmlJSScope::Ptr', which has no cute class yet.")
