"""
QQmlDeferredAndCustomParserBindingScanner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypecompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlDeferredAndCustomParserBindingScanner to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QQmlCompilePass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlTypeCompiler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlTypeCompiler = WAIT['QQmlTypeCompiler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDeferredAndCustomParserBindingScanner(QQmlCompilePass):
  """
  The cute side of Qt's QQmlDeferredAndCustomParserBindingScanner: a plain
  Python object standing in front of one C++
  QQmlDeferredAndCustomParserBindingScanner.

  It is built on the cute 'QQmlCompilePass', as Qt's
  QQmlDeferredAndCustomParserBindingScanner is built on Qt's QQmlCompilePass,
  and has everything that class has.

  C++ hands a QQmlDeferredAndCustomParserBindingScanner around as a copy, so
  every C++ QQmlDeferredAndCustomParserBindingScanner behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlDeferredAndCustomParserBindingScanner that has a
  ritual and that Python can call so far, 1 name in all: 'tr'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlDeferredAndCustomParserBindingScanner that Python can read are
  attributes, 4 in all: 'qmlObjects', 'propertyCaches', 'customParsers',
  '_seenObjectWithId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlDeferredAndCustomParserBindingScanner::
    ~QQmlDeferredAndCustomParserBindingScanner()': the destructor: Python
    removes its C++ QQmlDeferredAndCustomParserBindingScanner by it, and has
    no other use for it.
  - Qt's 'writes the data member QList<QmlIR::Object *> *
    QQmlDeferredAndCustomParserBindingScanner::qmlObjects': a data member of
    a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QQmlDeferredAndCustomParserBindingScanner.

  What to expect
  --------------

  - The C++ QQmlDeferredAndCustomParserBindingScanner is created at the first
    use, not by 'QQmlDeferredAndCustomParserBindingScanner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDeferredAndCustomParserBindingScanner back gives
    a copy the ritual made for Python, in a new cute
    QQmlDeferredAndCustomParserBindingScanner.
  - Each name of Qt's QQmlDeferredAndCustomParserBindingScanner that has no
    cute function yet, 'scanObject', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlDeferredAndCustomParserBindingScanner,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class ScopeDeferred(CuteNum, scoped=True):
    """
    The enum 'QQmlDeferredAndCustomParserBindingScanner::ScopeDeferred' of
    Qt, with the 2 names Qt gives in it. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    FALSE = Kee[int](0)
    TRUE = Kee[int](1)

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
    Calls Qt's 'QString QQmlDeferredAndCustomParserBindingScanner::tr(const
    char *sourceText, const char *disambiguation, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldeferredandcustomparserbindingscanner.html#tr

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
    #  QString QQmlDeferredAndCustomParserBindingScanner::tr(const char
    #      *sourceText, const char *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN41QQmlDeferredAndCustomParserBindingScanner2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDeferredAndCustomParserBindingScanner'

  #  What C++ makes a QQmlDeferredAndCustomParserBindingScanner of, unasked,
  #  where a QQmlDeferredAndCustomParserBindingScanner is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QQmlDeferredAndCustomParserBindingScanner is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlTypeCompiler',)

  #  Qt's '~QQmlDeferredAndCustomParserBindingScanner()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QQmlDeferredAndCustomParserBindingScanner behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN41QQmlDeferredAndCustomParserBindingScannerD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDeferredAndCustomParserBindingScanner, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  qmlObjects = Field()
  propertyCaches = Field()
  customParsers = Field()
  _seenObjectWithId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlObjects.GET
  def _getQmlObjects(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<QmlIR::Object *> *
    QQmlDeferredAndCustomParserBindingScanner::qmlObjects'.
    """
    #  reads the data member QList<QmlIR::Object *> *
    #      QQmlDeferredAndCustomParserBindingScanner::qmlObjects
    return self.uglySide.call(
        'ritual_get_41QQmlDeferredAndCustomParserBindingScanner10qmlObjects',
    )

  @propertyCaches.GET
  def _getPropertyCaches(self) -> Optional[QQmlPropertyCacheVector]:
    """
    Reads Qt's data member 'const QQmlPropertyCacheVector *
    QQmlDeferredAndCustomParserBindingScanner::propertyCaches'.
    """
    #  reads the data member const QQmlPropertyCacheVector *const
    #      QQmlDeferredAndCustomParserBindingScanner::propertyCaches
    address = self.uglySide.call(
        'ritual_get_41QQmlDeferredAndCustomParserBindingScanner14propertyCa'
        'ches',
    )
    from . import QQmlPropertyCacheVector
    return QQmlPropertyCacheVector._cuteAt(address)

  @customParsers.GET
  def _getCustomParsers(self) -> QHash[int, QQmlCustomParser]:
    """
    Reads Qt's data member 'const QHash<int, QQmlCustomParser *> &
    QQmlDeferredAndCustomParserBindingScanner::customParsers'.
    """
    #  reads the data member const QHash<int, QQmlCustomParser *> &
    #      QQmlDeferredAndCustomParserBindingScanner::customParsers
    address = self.uglySide.call(
        'ritual_get_41QQmlDeferredAndCustomParserBindingScanner13customPars'
        'ers',
    )
    from . import QQmlCustomParser
    return QHash[int, QQmlCustomParser]._cuteOwning(address)

  @_seenObjectWithId.GET
  def _getSeenObjectWithId(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlDeferredAndCustomParserBindingScanner::_seenObjectWithId'.
    """
    #  reads the data member bool
    #      QQmlDeferredAndCustomParserBindingScanner::_seenObjectWithId
    return self.uglySide.call(
        'ritual_get_41QQmlDeferredAndCustomParserBindingScanner17_seenObjec'
        'tWithId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_seenObjectWithId.SET
  def _setSeenObjectWithId(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlDeferredAndCustomParserBindingScanner::_seenObjectWithId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_seenObjectWithId', value, bool)
    #  writes the data member bool
    #      QQmlDeferredAndCustomParserBindingScanner::_seenObjectWithId
    self.uglySide.call(
        'ritual_set_41QQmlDeferredAndCustomParserBindingScanner17_seenObjec'
        'tWithId',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlDeferredAndCustomParserBindingScanner:
    """
    Gives a new QQmlDeferredAndCustomParserBindingScanner made by Qt's copy
    constructor: a C++ QQmlDeferredAndCustomParserBindingScanner of its own,
    which Python owns, holding what this one holds.
    """
    return QQmlDeferredAndCustomParserBindingScanner(self)

  def __deepcopy__(self, memo: dict) -> QQmlDeferredAndCustomParserBindingScanner:
    """As '__copy__': C++ copies a QQmlDeferredAndCustomParserBindingScanner whole."""
    return QQmlDeferredAndCustomParserBindingScanner(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlTypeCompiler)
  @overload(NoneType)
  def __init__(self, typeCompiler: Optional[QQmlTypeCompiler]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDeferredAndCustomParserBindingScanner::
    QQmlDeferredAndCustomParserBindingScanner(QQmlTypeCompiler
    *typeCompiler)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldeferredandcustomparserbindingscanner.html

    Parameters
    ----------

    typeCompiler : Optional[QQmlTypeCompiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlDeferredAndCustomParserBindingScanner::
    #      QQmlDeferredAndCustomParserBindingScanner(QQmlTypeCompiler
    #      *typeCompiler)
    self._noteCreation(
        QQmlDeferredAndCustomParserBindingScanner, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN41QQmlDeferredAndCustomParserBindingScannerC1EP16QQml'
            'TypeCompiler',
            self._addressOf(typeCompiler),
        ))

  @overload(THIS)
  def __init__(
      self,
      other: QQmlDeferredAndCustomParserBindingScanner,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDeferredAndCustomParserBindingScanner::
    QQmlDeferredAndCustomParserBindingScanner(const
    QQmlDeferredAndCustomParserBindingScanner &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldeferredandcustomparserbindingscanner.html

    Parameters
    ----------

    other : QQmlDeferredAndCustomParserBindingScanner
      Passed on as a value: Qt reads the C++
      QQmlDeferredAndCustomParserBindingScanner, which stays Python's own.
    """
    #  QQmlDeferredAndCustomParserBindingScanner::
    #      QQmlDeferredAndCustomParserBindingScanner(const
    #      QQmlDeferredAndCustomParserBindingScanner &other)
    self._noteCreation(
        QQmlDeferredAndCustomParserBindingScanner, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN41QQmlDeferredAndCustomParserBindingScannerC1ERKS_',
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
  def scanObject(*__, **_) -> Never:
    """
    - Qt's 'bool QQmlDeferredAndCustomParserBindingScanner::scanObject(int
      objectIndex, ScopeDeferred scopeDeferred)': Qt's library has no name
      for it, and its code in Qt's source does not compile apart from its
      file: use of undeclared identifier 'disableInternalDeferredProperties'.
    - Qt's 'bool QQmlDeferredAndCustomParserBindingScanner::scanObject()':
      leans on 'QQmlDeferredAndCustomParserBindingScanner::scanObject(int,
      QQmlDeferredAndCustomParserBindingScanner::ScopeDeferred)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'QQmlDeferredAndCustomParserBindingScanner.scanObject' has no cute "
        "function yet. Qt's 'bool "
        "QQmlDeferredAndCustomParserBindingScanner::scanObject(int "
        "objectIndex, ScopeDeferred scopeDeferred)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'disableInternalDeferredProperties'. Qt's 'bool "
        "QQmlDeferredAndCustomParserBindingScanner::scanObject()': leans on "
        "'QQmlDeferredAndCustomParserBindingScanner::scanObject(int, "
        "QQmlDeferredAndCustomParserBindingScanner::ScopeDeferred)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
