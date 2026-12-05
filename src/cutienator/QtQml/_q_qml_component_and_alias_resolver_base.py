"""
QQmlComponentAndAliasResolverBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlcomponentandaliasresolver_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlComponentAndAliasResolverBase to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlComponentAndAliasResolverBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlComponentAndAliasResolverBase: a plain Python
  object standing in front of one C++ QQmlComponentAndAliasResolverBase.

  C++ hands a QQmlComponentAndAliasResolverBase around as a copy, so every
  C++ QQmlComponentAndAliasResolverBase behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QQmlComponentAndAliasResolverBase that has a ritual
  and that Python can call so far, 1 name in all: 'tr'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlComponentAndAliasResolverBase::~QQmlComponentAndAliasResolverBase(
    )': the destructor: Python removes its C++
    QQmlComponentAndAliasResolverBase by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlComponentAndAliasResolverBase is created at the first use,
    not by 'QQmlComponentAndAliasResolverBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlComponentAndAliasResolverBase back gives a copy
    the ritual made for Python, in a new cute
    QQmlComponentAndAliasResolverBase.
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
    Calls Qt's 'QString QQmlComponentAndAliasResolverBase::tr(const char
    *sourceText, const char *disambiguation, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentandaliasresolverbase.html#tr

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
    #  QString QQmlComponentAndAliasResolverBase::tr(const char *sourceText,
    #      const char *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN33QQmlComponentAndAliasResolverBase2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlComponentAndAliasResolverBase'

  #  Qt's '~QQmlComponentAndAliasResolverBase()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlComponentAndAliasResolverBase
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QQmlComponentAndAliasResolverBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlComponentAndAliasResolverBase:
    """
    Gives a new QQmlComponentAndAliasResolverBase made by Qt's copy
    constructor: a C++ QQmlComponentAndAliasResolverBase of its own, which
    Python owns, holding what this one holds.
    """
    return QQmlComponentAndAliasResolverBase(self)

  def __deepcopy__(self, memo: dict) -> QQmlComponentAndAliasResolverBase:
    """As '__copy__': C++ copies a QQmlComponentAndAliasResolverBase whole."""
    return QQmlComponentAndAliasResolverBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlComponentAndAliasResolverBase::QQmlComponentAndAliasResolverBase()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentandaliasresolverbase.html
    """
    #  QQmlComponentAndAliasResolverBase::QQmlComponentAndAliasResolverBase()
    self._noteCreation(
        QQmlComponentAndAliasResolverBase, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN33QQmlComponentAndAliasResolverBaseC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlComponentAndAliasResolverBase) -> None:
    """
    Notes what was given, for Qt's
    'QQmlComponentAndAliasResolverBase::QQmlComponentAndAliasResolverBase(
    const QQmlComponentAndAliasResolverBase &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcomponentandaliasresolverbase.html

    Parameters
    ----------

    other : QQmlComponentAndAliasResolverBase
      Passed on as a value: Qt reads the C++
      QQmlComponentAndAliasResolverBase, which stays Python's own.
    """
    #  QQmlComponentAndAliasResolverBase::
    #      QQmlComponentAndAliasResolverBase(const
    #      QQmlComponentAndAliasResolverBase &other)
    self._noteCreation(
        QQmlComponentAndAliasResolverBase, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN33QQmlComponentAndAliasResolverBaseC1ERKS_',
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
