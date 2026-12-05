"""
QmlIR::Document binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Document to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QmlIR

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Document(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmlIR::Document: a plain Python object standing in
  front of one C++ QmlIR::Document.

  What exists
  -----------

  Every function of Qt's QmlIR::Document that has a ritual and that Python
  can call so far, 5 names in all: 'isSingleton', 'registerString',
  'stringAt', 'objectCount', 'objectAt'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QmlIR::Document that Python
  can read are attributes, 6 in all: 'code', 'jsModule', 'pragmas',
  'program', 'objects', 'jsGenerator'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QmlIR::Document is created at the first use, not by
    'QmlIR::Document(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlIR::Document.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::Document'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Document, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  code = Field()
  jsModule = Field()
  pragmas = Field()
  program = Field()
  objects = Field()
  jsGenerator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @code.GET
  def _getCode(self) -> str:
    """
    Reads Qt's data member 'QString QmlIR::Document::code'.
    """
    #  reads the data member QString QmlIR::Document::code
    return self.uglySide.call('ritual_get_5QmlIR8Document4code')

  @jsModule.GET
  def _getJsModule(self) -> QV4.Compiler.Module:
    """
    Reads Qt's data member 'QV4::Compiler::Module QmlIR::Document::jsModule'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QmlIR::Document. It keeps this object alive while
    it is held.
    """
    #  reads the data member QV4::Compiler::Module QmlIR::Document::jsModule
    address = self.uglySide.call('ritual_get_5QmlIR8Document8jsModule')
    return QV4.Compiler.Module._cuteInside(address, self)

  @pragmas.GET
  def _getPragmas(self) -> QList[QmlIR.Pragma]:
    """
    Reads Qt's data member 'QList<QmlIR::Pragma *> QmlIR::Document::pragmas'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QmlIR::Document. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Pragma *> QmlIR::Document::pragmas
    address = self.uglySide.call('ritual_get_5QmlIR8Document7pragmas')
    return QList[QmlIR.Pragma]._cuteInside(address, self)

  @program.GET
  def _getProgram(self) -> Optional[QQmlJS.AST.UiProgram]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiProgram *
    QmlIR::Document::program'.
    """
    #  reads the data member QQmlJS::AST::UiProgram *
    #      QmlIR::Document::program
    address = self.uglySide.call('ritual_get_5QmlIR8Document7program')
    return QQmlJS.AST.UiProgram._cuteAt(address)

  @objects.GET
  def _getObjects(self) -> QList[QmlIR.Object]:
    """
    Reads Qt's data member 'QList<QmlIR::Object *> QmlIR::Document::objects'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QmlIR::Document. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Object *> QmlIR::Document::objects
    address = self.uglySide.call('ritual_get_5QmlIR8Document7objects')
    return QList[QmlIR.Object]._cuteInside(address, self)

  @jsGenerator.GET
  def _getJsGenerator(self) -> QV4.Compiler.JSUnitGenerator:
    """
    Reads Qt's data member 'QV4::Compiler::JSUnitGenerator
    QmlIR::Document::jsGenerator' in place: what it gives stands for the
    member itself, and a change made through it changes this QmlIR::Document.
    It keeps this object alive while it is held.
    """
    #  reads the data member QV4::Compiler::JSUnitGenerator
    #      QmlIR::Document::jsGenerator
    address = self.uglySide.call('ritual_get_5QmlIR8Document11jsGenerator')
    return QV4.Compiler.JSUnitGenerator._cuteInside(address, self)

  def isSingleton(self) -> bool:
    """
    Calls Qt's 'bool QmlIR::Document::isSingleton() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-document.html#isSingleton
    """
    #  bool QmlIR::Document::isSingleton() const
    return self.uglySide.call('ritual_ZNK5QmlIR8Document11isSingletonEv')

  @overload(int)
  def stringAt(self, index: int) -> str:
    """
    Calls Qt's 'QString QmlIR::Document::stringAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-document.html#stringAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlIR::Document::stringAt(int index) const
    return self.uglySide.call('ritual_ZNK5QmlIR8Document8stringAtEi', index)

  def objectCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Document::objectCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-document.html#objectCount
    """
    #  int QmlIR::Document::objectCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR8Document11objectCountEv')

  @overload(int)
  def objectAt(self, i: int) -> Optional[QmlIR.Object]:
    """
    Calls Qt's 'Object *QmlIR::Document::objectAt(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-document.html#objectAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QmlIR.Object]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Object *QmlIR::Document::objectAt(int i) const
    address = self.uglySide.call('ritual_ZNK5QmlIR8Document8objectAtEi', i)
    return QmlIR.Object._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @code.SET
  def _setCode(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QmlIR::Document::code'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('code', value, str)
    #  writes the data member QString QmlIR::Document::code
    self.uglySide.call('ritual_set_5QmlIR8Document4code', value)

  @jsModule.SET
  def _setJsModule(self, value: QV4.Compiler.Module) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Module
    QmlIR::Document::jsModule'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QV4.Compiler.Module):
      raise TypeException('jsModule', value, QV4.Compiler.Module)
    #  writes the data member QV4::Compiler::Module QmlIR::Document::jsModule
    self.uglySide.call(
        'ritual_set_5QmlIR8Document8jsModule', self._valueOf(value),
    )

  @pragmas.SET
  def _setPragmas(self, value: QList[QmlIR.Pragma]) -> None:
    """
    Writes Qt's data member 'QList<QmlIR::Pragma *>
    QmlIR::Document::pragmas'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QmlIR.Pragma](value)
    if not isinstance(value, QList[QmlIR.Pragma]):
      raise TypeException('pragmas', value, QList[QmlIR.Pragma])
    #  writes the data member QList<Pragma *> QmlIR::Document::pragmas
    self.uglySide.call(
        'ritual_set_5QmlIR8Document7pragmas', self._valueOf(value),
    )

  @program.SET
  def _setProgram(self, value: QQmlJS.AST.UiProgram) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiProgram *
    QmlIR::Document::program'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiProgram, NoneType)):
      raise TypeException('program', value, QQmlJS.AST.UiProgram, NoneType)
    #  writes the data member QQmlJS::AST::UiProgram *
    #      QmlIR::Document::program
    self.uglySide.call(
        'ritual_set_5QmlIR8Document7program', self._addressOf(value),
    )

  @objects.SET
  def _setObjects(self, value: QList[QmlIR.Object]) -> None:
    """
    Writes Qt's data member 'QList<QmlIR::Object *>
    QmlIR::Document::objects'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QmlIR.Object](value)
    if not isinstance(value, QList[QmlIR.Object]):
      raise TypeException('objects', value, QList[QmlIR.Object])
    #  writes the data member QList<Object *> QmlIR::Document::objects
    self.uglySide.call(
        'ritual_set_5QmlIR8Document7objects', self._valueOf(value),
    )

  @jsGenerator.SET
  def _setJsGenerator(self, value: QV4.Compiler.JSUnitGenerator) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::JSUnitGenerator
    QmlIR::Document::jsGenerator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.Compiler.JSUnitGenerator):
      raise TypeException('jsGenerator', value, QV4.Compiler.JSUnitGenerator)
    #  writes the data member QV4::Compiler::JSUnitGenerator
    #      QmlIR::Document::jsGenerator
    self.uglySide.call(
        'ritual_set_5QmlIR8Document11jsGenerator', self._valueOf(value),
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

  @overload(str, str, bool)
  def __init__(self, fileName: str, finalUrl: str, debugMode: bool) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Document::Document(const QString
    &fileName, const QString &finalUrl, bool debugMode)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-document.html#Document

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    finalUrl : str
      Passed on as it is: a QString is made of it for the call.

    debugMode : bool
      Passed on as it is.
    """
    #  QmlIR::Document::Document(const QString &fileName, const QString
    #      &finalUrl, bool debugMode)
    self._noteCreation(Document, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR8DocumentC1ERK7QStringS3_b',
        fileName, finalUrl, debugMode,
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

  @overload(str)
  def registerString(self, str: str) -> int:
    """
    Calls Qt's 'int QmlIR::Document::registerString(const QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-document.html#registerString

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QmlIR::Document::registerString(const QString &str)
    return self.uglySide.call(
        'ritual_ZN5QmlIR8Document14registerStringERK7QString', str,
    )
