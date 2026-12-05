"""
QJsonPrivate::Variant binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qjson_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QJsonPrivate::Variant to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class Variant(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJsonPrivate::Variant: a plain Python object standing
  in front of one C++ QJsonPrivate::Variant.

  C++ hands a QJsonPrivate::Variant around as a copy, so every C++
  QJsonPrivate::Variant behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QJsonPrivate::Variant yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJsonPrivate::Variant::~Variant()': the destructor: Python removes
    its C++ QJsonPrivate::Variant by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QJsonPrivate::Variant is created at the first use, not by
    'QJsonPrivate::Variant(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJsonPrivate::Variant back gives a copy the ritual
    made for Python, in a new cute QJsonPrivate::Variant.
  - Each name of Qt's QJsonPrivate::Variant that has no cute function yet,
    'toJsonArray', 'toJsonObject', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJsonPrivate::Variant'

  #  Qt's '~QJsonPrivate::Variant()'. Naming it makes this a value class:
  #  Python owns every C++ QJsonPrivate::Variant behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QJsonPrivate7VariantD1Ev'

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

  def __copy__(self) -> Variant:
    """
    Gives a new QJsonPrivate::Variant made by Qt's copy constructor: a C++
    QJsonPrivate::Variant of its own, which Python owns, holding what this
    one holds.
    """
    return Variant(self)

  def __deepcopy__(self, memo: dict) -> Variant:
    """As '__copy__': C++ copies a QJsonPrivate::Variant whole."""
    return Variant(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QJsonPrivate::Variant::Variant()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonprivate-variant.html#Variant
    """
    #  QJsonPrivate::Variant::Variant()
    self._noteCreation(Variant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QJsonPrivate7VariantC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Variant) -> None:
    """
    Notes what was given, for Qt's 'QJsonPrivate::Variant::Variant(const
    QJsonPrivate::Variant &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonprivate-variant.html#Variant

    Parameters
    ----------

    other : Variant
      Passed on as a value: Qt reads the C++ QJsonPrivate::Variant, which
      stays Python's own.
    """
    #  QJsonPrivate::Variant::Variant(const QJsonPrivate::Variant &other)
    self._noteCreation(Variant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QJsonPrivate7VariantC1ERKS0_',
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
  def toJsonArray(*__, **_) -> Never:
    """
    Qt's 'QJsonArray QJsonPrivate::Variant::toJsonArray(const QVariantList
    &list)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'convertToJsonArray'.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Variant.toJsonArray' has no cute function yet. Qt's "
        "'QJsonArray QJsonPrivate::Variant::toJsonArray(const QVariantList "
        "&list)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'convertToJsonArray'.")

  @staticmethod
  def toJsonObject(*__, **_) -> Never:
    """
    Qt's 'QJsonObject QJsonPrivate::Variant::toJsonObject(const QVariantMap
    &map)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'convertToJsonObject'.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Variant.toJsonObject' has no cute function yet. Qt's "
        "'QJsonObject QJsonPrivate::Variant::toJsonObject(const QVariantMap "
        "&map)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'convertToJsonObject'.")
