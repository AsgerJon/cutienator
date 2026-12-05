"""
QmlIR::ScriptDirectivesCollector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::ScriptDirectivesCollector to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS, QmlIR

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScriptDirectivesCollector(QQmlJS.Directives):
  """
  The cute side of Qt's QmlIR::ScriptDirectivesCollector: a plain Python
  object standing in front of one C++ QmlIR::ScriptDirectivesCollector.

  It is built on the cute 'QQmlJS::Directives', as Qt's
  QmlIR::ScriptDirectivesCollector is built on Qt's QQmlJS::Directives, and
  has everything that class has.

  C++ hands a QmlIR::ScriptDirectivesCollector around as a copy, so every C++
  QmlIR::ScriptDirectivesCollector behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QmlIR::ScriptDirectivesCollector that has a ritual
  and that Python can call so far, 3 names in all: 'pragmaLibrary',
  'importFile', 'importModule'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QmlIR::ScriptDirectivesCollector that
  Python can read are attributes, 3 in all: 'document', 'engine',
  'jsGenerator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::ScriptDirectivesCollector::~ScriptDirectivesCollector()':
    the destructor: Python removes its C++ QmlIR::ScriptDirectivesCollector
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QmlIR::ScriptDirectivesCollector is created at the first use, not
    by 'QmlIR::ScriptDirectivesCollector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::ScriptDirectivesCollector back gives a copy
    the ritual made for Python, in a new cute
    QmlIR::ScriptDirectivesCollector.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::ScriptDirectivesCollector'

  #  What C++ makes a QmlIR::ScriptDirectivesCollector of, unasked, where a
  #  QmlIR::ScriptDirectivesCollector is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QmlIR::ScriptDirectivesCollector is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QmlIR.Document',)

  #  A C++ QmlIR::ScriptDirectivesCollector Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlIR_ScriptDirectivesCollector'

  #  Qt's '~QmlIR::ScriptDirectivesCollector()'. Naming it makes this a value
  #  class: Python owns every C++ QmlIR::ScriptDirectivesCollector behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR25ScriptDirectivesCollectorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::ScriptDirectivesCollector, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  document = Field()
  engine = Field()
  jsGenerator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @document.GET
  def _getDocument(self) -> Optional[QmlIR.Document]:
    """
    Reads Qt's data member 'QmlIR::Document *
    QmlIR::ScriptDirectivesCollector::document'.
    """
    #  reads the data member QmlIR::Document *
    #      QmlIR::ScriptDirectivesCollector::document
    address = self.uglySide.call(
        'ritual_get_5QmlIR25ScriptDirectivesCollector8document',
    )
    return QmlIR.Document._cuteAt(address)

  @engine.GET
  def _getEngine(self) -> Optional[QQmlJS.Engine]:
    """
    Reads Qt's data member 'QQmlJS::Engine *
    QmlIR::ScriptDirectivesCollector::engine'.
    """
    #  reads the data member QQmlJS::Engine *
    #      QmlIR::ScriptDirectivesCollector::engine
    address = self.uglySide.call(
        'ritual_get_5QmlIR25ScriptDirectivesCollector6engine',
    )
    return QQmlJS.Engine._cuteAt(address)

  @jsGenerator.GET
  def _getJsGenerator(self) -> Optional[QV4.Compiler.JSUnitGenerator]:
    """
    Reads Qt's data member 'QV4::Compiler::JSUnitGenerator *
    QmlIR::ScriptDirectivesCollector::jsGenerator'.
    """
    #  reads the data member QV4::Compiler::JSUnitGenerator *
    #      QmlIR::ScriptDirectivesCollector::jsGenerator
    address = self.uglySide.call(
        'ritual_get_5QmlIR25ScriptDirectivesCollector11jsGenerator',
    )
    return QV4.Compiler.JSUnitGenerator._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @document.SET
  def _setDocument(self, value: QmlIR.Document) -> None:
    """
    Writes Qt's data member 'QmlIR::Document *
    QmlIR::ScriptDirectivesCollector::document'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QmlIR.Document, NoneType)):
      raise TypeException('document', value, QmlIR.Document, NoneType)
    #  writes the data member QmlIR::Document *
    #      QmlIR::ScriptDirectivesCollector::document
    self.uglySide.call(
        'ritual_set_5QmlIR25ScriptDirectivesCollector8document',
        self._addressOf(value),
    )

  @engine.SET
  def _setEngine(self, value: QQmlJS.Engine) -> None:
    """
    Writes Qt's data member 'QQmlJS::Engine *
    QmlIR::ScriptDirectivesCollector::engine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.Engine, NoneType)):
      raise TypeException('engine', value, QQmlJS.Engine, NoneType)
    #  writes the data member QQmlJS::Engine *
    #      QmlIR::ScriptDirectivesCollector::engine
    self.uglySide.call(
        'ritual_set_5QmlIR25ScriptDirectivesCollector6engine',
        self._addressOf(value),
    )

  @jsGenerator.SET
  def _setJsGenerator(self, value: QV4.Compiler.JSUnitGenerator) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::JSUnitGenerator *
    QmlIR::ScriptDirectivesCollector::jsGenerator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.JSUnitGenerator, NoneType)):
      raise TypeException(
          'jsGenerator', value, QV4.Compiler.JSUnitGenerator, NoneType)
    #  writes the data member QV4::Compiler::JSUnitGenerator *
    #      QmlIR::ScriptDirectivesCollector::jsGenerator
    self.uglySide.call(
        'ritual_set_5QmlIR25ScriptDirectivesCollector11jsGenerator',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScriptDirectivesCollector:
    """
    Gives a new QmlIR::ScriptDirectivesCollector made by Qt's copy
    constructor: a C++ QmlIR::ScriptDirectivesCollector of its own, which
    Python owns, holding what this one holds.
    """
    return ScriptDirectivesCollector(self)

  def __deepcopy__(self, memo: dict) -> ScriptDirectivesCollector:
    """As '__copy__': C++ copies a QmlIR::ScriptDirectivesCollector whole."""
    return ScriptDirectivesCollector(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QmlIR.Document'])
  @overload(NoneType)
  def __init__(self, doc: Optional[QmlIR.Document]) -> None:
    """
    Notes what was given, for Qt's
    'QmlIR::ScriptDirectivesCollector::ScriptDirectivesCollector(QmlIR::
    Document *doc)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-scriptdirectivescollector.html

    Parameters
    ----------

    doc : Optional[QmlIR.Document]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QmlIR::ScriptDirectivesCollector::ScriptDirectivesCollector(
    #      QmlIR::Document *doc)
    self._noteCreation(ScriptDirectivesCollector, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN5QmlIR25ScriptDirectivesCollectorC1EPNS_8DocumentE',
        self._addressOf(doc),
    ))

  @overload(THIS)
  def __init__(self, other: ScriptDirectivesCollector) -> None:
    """
    Notes what was given, for Qt's
    'QmlIR::ScriptDirectivesCollector::ScriptDirectivesCollector(const
    QmlIR::ScriptDirectivesCollector &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-scriptdirectivescollector.html

    Parameters
    ----------

    other : ScriptDirectivesCollector
      Passed on as a value: Qt reads the C++
      QmlIR::ScriptDirectivesCollector, which stays Python's own.
    """
    #  QmlIR::ScriptDirectivesCollector::ScriptDirectivesCollector(const
    #      QmlIR::ScriptDirectivesCollector &other)
    self._noteCreation(ScriptDirectivesCollector, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR25ScriptDirectivesCollectorC1ERKS0_',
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

  def pragmaLibrary(self) -> None:
    """
    Calls Qt's 'void QmlIR::ScriptDirectivesCollector::pragmaLibrary()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-scriptdirectivescollector.html#pragmaLibrary
    """
    #  void QmlIR::ScriptDirectivesCollector::pragmaLibrary()
    ritual = 'ritual_ZN5QmlIR25ScriptDirectivesCollector13pragmaLibraryEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN5QmlIR25ScriptDirectivesCollector13pragmaLibraryEv')
    self.uglySide.call(ritual)

  @overload(str, str, int, int)
  def importFile(
      self,
      jsfile: str,
      module: str,
      lineNumber: int,
      column: int,
  ) -> None:
    """
    Calls Qt's 'void QmlIR::ScriptDirectivesCollector::importFile(const
    QString &jsfile, const QString &module, int lineNumber, int column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-scriptdirectivescollector.html#importFile

    Parameters
    ----------

    jsfile : str
      Passed on as it is: a QString is made of it for the call.

    module : str
      Passed on as it is: a QString is made of it for the call.

    lineNumber : int
      Passed on as it is.

    column : int
      Passed on as it is.
    """
    #  void QmlIR::ScriptDirectivesCollector::importFile(const QString
    #      &jsfile, const QString &module, int lineNumber, int column)
    ritual = (
        'ritual_ZN5QmlIR25ScriptDirectivesCollector10importFileERK7QStringS'
        '3_ii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN5QmlIR25ScriptDirectivesCollector10importFileERK7QS'
          'tringS3_ii')
    self.uglySide.call(ritual, jsfile, module, lineNumber, column)

  @overload(str, str, str, int, int)
  def importModule(
      self,
      uri: str,
      version: str,
      module: str,
      lineNumber: int,
      column: int,
  ) -> None:
    """
    Calls Qt's 'void QmlIR::ScriptDirectivesCollector::importModule(const
    QString &uri, const QString &version, const QString &module, int
    lineNumber, int column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-scriptdirectivescollector.html#importModule

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    version : str
      Passed on as it is: a QString is made of it for the call.

    module : str
      Passed on as it is: a QString is made of it for the call.

    lineNumber : int
      Passed on as it is.

    column : int
      Passed on as it is.
    """
    #  void QmlIR::ScriptDirectivesCollector::importModule(const QString
    #      &uri, const QString &version, const QString &module, int
    #      lineNumber, int column)
    ritual = (
        'ritual_ZN5QmlIR25ScriptDirectivesCollector12importModuleERK7QStrin'
        'gS3_S3_ii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN5QmlIR25ScriptDirectivesCollector12importModuleERK7'
          'QStringS3_S3_ii')
    self.uglySide.call(ritual, uri, version, module, lineNumber, column)
