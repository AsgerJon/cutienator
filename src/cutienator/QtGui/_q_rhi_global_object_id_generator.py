"""
QRhiGlobalObjectIdGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiGlobalObjectIdGenerator to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QRhiGlobalObjectIdGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiGlobalObjectIdGenerator: a plain Python object
  standing in front of one C++ QRhiGlobalObjectIdGenerator.

  C++ hands a QRhiGlobalObjectIdGenerator around as a copy, so every C++
  QRhiGlobalObjectIdGenerator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QRhiGlobalObjectIdGenerator yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiGlobalObjectIdGenerator::~QRhiGlobalObjectIdGenerator()': the
    destructor: Python removes its C++ QRhiGlobalObjectIdGenerator by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QRhiGlobalObjectIdGenerator is created at the first use, not by
    'QRhiGlobalObjectIdGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiGlobalObjectIdGenerator back gives a copy the
    ritual made for Python, in a new cute QRhiGlobalObjectIdGenerator.
  - Each name of Qt's QRhiGlobalObjectIdGenerator that has no cute function
    yet, 'newId', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiGlobalObjectIdGenerator'

  #  Qt's '~QRhiGlobalObjectIdGenerator()'. Naming it makes this a value
  #  class: Python owns every C++ QRhiGlobalObjectIdGenerator behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QRhiGlobalObjectIdGeneratorD1Ev'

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

  def __copy__(self) -> QRhiGlobalObjectIdGenerator:
    """
    Gives a new QRhiGlobalObjectIdGenerator made by Qt's copy constructor: a
    C++ QRhiGlobalObjectIdGenerator of its own, which Python owns, holding
    what this one holds.
    """
    return QRhiGlobalObjectIdGenerator(self)

  def __deepcopy__(self, memo: dict) -> QRhiGlobalObjectIdGenerator:
    """As '__copy__': C++ copies a QRhiGlobalObjectIdGenerator whole."""
    return QRhiGlobalObjectIdGenerator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGlobalObjectIdGenerator::QRhiGlobalObjectIdGenerator()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiglobalobjectidgenerator.html
    """
    #  QRhiGlobalObjectIdGenerator::QRhiGlobalObjectIdGenerator()
    self._noteCreation(QRhiGlobalObjectIdGenerator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN27QRhiGlobalObjectIdGeneratorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiGlobalObjectIdGenerator) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGlobalObjectIdGenerator::QRhiGlobalObjectIdGenerator(const
    QRhiGlobalObjectIdGenerator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiglobalobjectidgenerator.html

    Parameters
    ----------

    other : QRhiGlobalObjectIdGenerator
      Passed on as a value: Qt reads the C++ QRhiGlobalObjectIdGenerator,
      which stays Python's own.
    """
    #  QRhiGlobalObjectIdGenerator::QRhiGlobalObjectIdGenerator(const
    #      QRhiGlobalObjectIdGenerator &other)
    self._noteCreation(QRhiGlobalObjectIdGenerator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN27QRhiGlobalObjectIdGeneratorC1ERKS_',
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
  def newId(*__, **_) -> Never:
    """
    Qt's 'Type QRhiGlobalObjectIdGenerator::newId()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'counter'.
    """
    raise NotImplementedError(
        "'QRhiGlobalObjectIdGenerator.newId' has no cute function yet. Qt's "
        "'Type QRhiGlobalObjectIdGenerator::newId()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'counter'.")
