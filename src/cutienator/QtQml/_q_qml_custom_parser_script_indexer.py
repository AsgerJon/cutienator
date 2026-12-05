"""
QQmlCustomParserScriptIndexer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypecompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlCustomParserScriptIndexer to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from . import QQmlCompilePass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlTypeCompiler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlTypeCompiler = WAIT['QQmlTypeCompiler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlCustomParserScriptIndexer(QQmlCompilePass):
  """
  The cute side of Qt's QQmlCustomParserScriptIndexer: a plain Python object
  standing in front of one C++ QQmlCustomParserScriptIndexer.

  It is built on the cute 'QQmlCompilePass', as Qt's
  QQmlCustomParserScriptIndexer is built on Qt's QQmlCompilePass, and has
  everything that class has.

  C++ hands a QQmlCustomParserScriptIndexer around as a copy, so every C++
  QQmlCustomParserScriptIndexer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlCustomParserScriptIndexer that has a ritual and
  that Python can call so far, 2 names in all:
  'annotateBindingsWithScriptStrings', 'scanObjectRecursively'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlCustomParserScriptIndexer that Python can read are attributes, 2 in
  all: 'qmlObjects', 'customParsers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlCustomParserScriptIndexer::~QQmlCustomParserScriptIndexer()':
    the destructor: Python removes its C++ QQmlCustomParserScriptIndexer by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlCustomParserScriptIndexer is created at the first use, not by
    'QQmlCustomParserScriptIndexer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlCustomParserScriptIndexer back gives a copy the
    ritual made for Python, in a new cute QQmlCustomParserScriptIndexer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlCustomParserScriptIndexer'

  #  What C++ makes a QQmlCustomParserScriptIndexer of, unasked, where a
  #  QQmlCustomParserScriptIndexer is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlCustomParserScriptIndexer is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlTypeCompiler',)

  #  Qt's '~QQmlCustomParserScriptIndexer()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlCustomParserScriptIndexer behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQmlCustomParserScriptIndexerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlCustomParserScriptIndexer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  qmlObjects = Field()
  customParsers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlObjects.GET
  def _getQmlObjects(self) -> QList[QmlIR.Object]:
    """
    Reads Qt's data member 'const QList<QmlIR::Object *> &
    QQmlCustomParserScriptIndexer::qmlObjects'.
    """
    #  reads the data member const QList<QmlIR::Object *> &
    #      QQmlCustomParserScriptIndexer::qmlObjects
    address = self.uglySide.call(
        'ritual_get_29QQmlCustomParserScriptIndexer10qmlObjects',
    )
    return QList[QmlIR.Object]._cuteOwning(address)

  @customParsers.GET
  def _getCustomParsers(self) -> QHash[int, QQmlCustomParser]:
    """
    Reads Qt's data member 'const QHash<int, QQmlCustomParser *> &
    QQmlCustomParserScriptIndexer::customParsers'.
    """
    #  reads the data member const QHash<int, QQmlCustomParser *> &
    #      QQmlCustomParserScriptIndexer::customParsers
    address = self.uglySide.call(
        'ritual_get_29QQmlCustomParserScriptIndexer13customParsers',
    )
    from . import QQmlCustomParser
    return QHash[int, QQmlCustomParser]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlCustomParserScriptIndexer:
    """
    Gives a new QQmlCustomParserScriptIndexer made by Qt's copy constructor:
    a C++ QQmlCustomParserScriptIndexer of its own, which Python owns,
    holding what this one holds.
    """
    return QQmlCustomParserScriptIndexer(self)

  def __deepcopy__(self, memo: dict) -> QQmlCustomParserScriptIndexer:
    """As '__copy__': C++ copies a QQmlCustomParserScriptIndexer whole."""
    return QQmlCustomParserScriptIndexer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlTypeCompiler)
  @overload(NoneType)
  def __init__(self, typeCompiler: Optional[QQmlTypeCompiler]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlCustomParserScriptIndexer::QQmlCustomParserScriptIndexer(
    QQmlTypeCompiler *typeCompiler)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcustomparserscriptindexer.html

    Parameters
    ----------

    typeCompiler : Optional[QQmlTypeCompiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlCustomParserScriptIndexer::QQmlCustomParserScriptIndexer(
    #      QQmlTypeCompiler *typeCompiler)
    self._noteCreation(
        QQmlCustomParserScriptIndexer, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN29QQmlCustomParserScriptIndexerC1EP16QQmlTypeCompiler',
            self._addressOf(typeCompiler),
        ))

  @overload(THIS)
  def __init__(self, other: QQmlCustomParserScriptIndexer) -> None:
    """
    Notes what was given, for Qt's
    'QQmlCustomParserScriptIndexer::QQmlCustomParserScriptIndexer(const
    QQmlCustomParserScriptIndexer &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcustomparserscriptindexer.html

    Parameters
    ----------

    other : QQmlCustomParserScriptIndexer
      Passed on as a value: Qt reads the C++ QQmlCustomParserScriptIndexer,
      which stays Python's own.
    """
    #  QQmlCustomParserScriptIndexer::QQmlCustomParserScriptIndexer(const
    #      QQmlCustomParserScriptIndexer &other)
    self._noteCreation(
        QQmlCustomParserScriptIndexer, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN29QQmlCustomParserScriptIndexerC1ERKS_',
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

  def annotateBindingsWithScriptStrings(self) -> None:
    """
    Calls Qt's 'void
    QQmlCustomParserScriptIndexer::annotateBindingsWithScriptStrings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcustomparserscriptindexer.html
    """
    #  void
    #      QQmlCustomParserScriptIndexer::annotateBindingsWithScriptStrings()
    self.uglySide.call(
        'ritual_ZN29QQmlCustomParserScriptIndexer33annotateBindingsWithScri'
        'ptStringsEv',
    )

  @overload(int)
  @overload(int, bool)
  def scanObjectRecursively(
      self,
      objectIndex: int,
      annotateScriptBindings: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQmlCustomParserScriptIndexer::scanObjectRecursively(int
    objectIndex, bool annotateScriptBindings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcustomparserscriptindexer.html

    Parameters
    ----------

    objectIndex : int
      Passed on as it is.

    annotateScriptBindings : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQmlCustomParserScriptIndexer::scanObjectRecursively(int
    #      objectIndex, bool annotateScriptBindings)
    self.uglySide.call(
        'ritual_ZN29QQmlCustomParserScriptIndexer21scanObjectRecursivelyEib',
        objectIndex, annotateScriptBindings,
    )
