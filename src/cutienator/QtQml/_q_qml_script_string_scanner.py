"""
QQmlScriptStringScanner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypecompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlScriptStringScanner to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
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


class QQmlScriptStringScanner(QQmlCompilePass):
  """
  The cute side of Qt's QQmlScriptStringScanner: a plain Python object
  standing in front of one C++ QQmlScriptStringScanner.

  It is built on the cute 'QQmlCompilePass', as Qt's QQmlScriptStringScanner
  is built on Qt's QQmlCompilePass, and has everything that class has.

  C++ hands a QQmlScriptStringScanner around as a copy, so every C++
  QQmlScriptStringScanner behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlScriptStringScanner that has a ritual and that
  Python can call so far, 1 name in all: 'scan'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQmlScriptStringScanner
  that Python can read are attributes, 2 in all: 'qmlObjects',
  'propertyCaches'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlScriptStringScanner::~QQmlScriptStringScanner()': the
    destructor: Python removes its C++ QQmlScriptStringScanner by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QQmlScriptStringScanner is created at the first use, not by
    'QQmlScriptStringScanner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlScriptStringScanner back gives a copy the ritual
    made for Python, in a new cute QQmlScriptStringScanner.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlScriptStringScanner'

  #  What C++ makes a QQmlScriptStringScanner of, unasked, where a
  #  QQmlScriptStringScanner is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQmlScriptStringScanner is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlTypeCompiler',)

  #  Qt's '~QQmlScriptStringScanner()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlScriptStringScanner behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQmlScriptStringScannerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlScriptStringScanner, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  qmlObjects = Field()
  propertyCaches = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlObjects.GET
  def _getQmlObjects(self) -> QList[QmlIR.Object]:
    """
    Reads Qt's data member 'const QList<QmlIR::Object *> &
    QQmlScriptStringScanner::qmlObjects'.
    """
    #  reads the data member const QList<QmlIR::Object *> &
    #      QQmlScriptStringScanner::qmlObjects
    address = self.uglySide.call(
        'ritual_get_23QQmlScriptStringScanner10qmlObjects',
    )
    return QList[QmlIR.Object]._cuteOwning(address)

  @propertyCaches.GET
  def _getPropertyCaches(self) -> Optional[QQmlPropertyCacheVector]:
    """
    Reads Qt's data member 'const QQmlPropertyCacheVector *
    QQmlScriptStringScanner::propertyCaches'.
    """
    #  reads the data member const QQmlPropertyCacheVector *const
    #      QQmlScriptStringScanner::propertyCaches
    address = self.uglySide.call(
        'ritual_get_23QQmlScriptStringScanner14propertyCaches',
    )
    from . import QQmlPropertyCacheVector
    return QQmlPropertyCacheVector._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlScriptStringScanner:
    """
    Gives a new QQmlScriptStringScanner made by Qt's copy constructor: a C++
    QQmlScriptStringScanner of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlScriptStringScanner(self)

  def __deepcopy__(self, memo: dict) -> QQmlScriptStringScanner:
    """As '__copy__': C++ copies a QQmlScriptStringScanner whole."""
    return QQmlScriptStringScanner(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlTypeCompiler)
  @overload(NoneType)
  def __init__(self, typeCompiler: Optional[QQmlTypeCompiler]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlScriptStringScanner::QQmlScriptStringScanner(QQmlTypeCompiler
    *typeCompiler)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptstringscanner.html

    Parameters
    ----------

    typeCompiler : Optional[QQmlTypeCompiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlScriptStringScanner::QQmlScriptStringScanner(QQmlTypeCompiler
    #      *typeCompiler)
    self._noteCreation(QQmlScriptStringScanner, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlScriptStringScannerC1EP16QQmlTypeCompiler',
        self._addressOf(typeCompiler),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlScriptStringScanner) -> None:
    """
    Notes what was given, for Qt's
    'QQmlScriptStringScanner::QQmlScriptStringScanner(const
    QQmlScriptStringScanner &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptstringscanner.html

    Parameters
    ----------

    other : QQmlScriptStringScanner
      Passed on as a value: Qt reads the C++ QQmlScriptStringScanner, which
      stays Python's own.
    """
    #  QQmlScriptStringScanner::QQmlScriptStringScanner(const
    #      QQmlScriptStringScanner &other)
    self._noteCreation(QQmlScriptStringScanner, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlScriptStringScannerC1ERKS_',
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

  def scan(self) -> None:
    """
    Calls Qt's 'void QQmlScriptStringScanner::scan()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlscriptstringscanner.html#scan
    """
    #  void QQmlScriptStringScanner::scan()
    self.uglySide.call('ritual_ZN23QQmlScriptStringScanner4scanEv')
