"""
QXmlStreamNotationDeclaration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QList


class QXmlStreamNotationDeclaration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlStreamNotationDeclaration: a plain Python object
  standing in front of one C++ QXmlStreamNotationDeclaration.

  C++ hands a QXmlStreamNotationDeclaration around as a copy, so every C++
  QXmlStreamNotationDeclaration behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QXmlStreamNotationDeclaration that has a ritual and
  that Python can call so far, 5 names in all: 'name', 'systemId',
  'publicId', '__eq__', '__ne__'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlStreamNotationDeclaration::~QXmlStreamNotationDeclaration()':
    the destructor: Python removes its C++ QXmlStreamNotationDeclaration by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QXmlStreamNotationDeclaration is created by
    'QXmlStreamNotationDeclaration(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXmlStreamNotationDeclaration back gives a copy the
    ritual made for Python, in a new cute QXmlStreamNotationDeclaration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlStreamNotationDeclaration'

  #  Qt's '~QXmlStreamNotationDeclaration()'. Naming it makes this a value
  #  class: Python owns every C++ QXmlStreamNotationDeclaration behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QXmlStreamNotationDeclarationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamNotationDeclaration::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnotationdeclaration.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamNotationDeclaration::name() const
    return self.uglySide.call(
        'ritual_ZNK29QXmlStreamNotationDeclaration4nameEv',
    )

  def systemId(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamNotationDeclaration::systemId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnotationdeclaration.html#systemId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamNotationDeclaration::systemId() const
    return self.uglySide.call(
        'ritual_ZNK29QXmlStreamNotationDeclaration8systemIdEv',
    )

  def publicId(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamNotationDeclaration::publicId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnotationdeclaration.html#publicId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamNotationDeclaration::publicId() const
    return self.uglySide.call(
        'ritual_ZNK29QXmlStreamNotationDeclaration8publicIdEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QXmlStreamNotationDeclaration:
    """
    Gives a new QXmlStreamNotationDeclaration made by Qt's copy constructor:
    a C++ QXmlStreamNotationDeclaration of its own, which Python owns,
    holding what this one holds.
    """
    return QXmlStreamNotationDeclaration(self)

  def __deepcopy__(self, memo: dict) -> QXmlStreamNotationDeclaration:
    """As '__copy__': C++ copies a QXmlStreamNotationDeclaration whole."""
    return QXmlStreamNotationDeclaration(self)

  @overload(THIS)
  def __eq__(self, rhs: QXmlStreamNotationDeclaration) -> bool:
    """
    Calls Qt's 'bool operator==(const QXmlStreamNotationDeclaration &lhs,
    const QXmlStreamNotationDeclaration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnotationdeclaration.html#operator==

    Parameters
    ----------

    rhs : QXmlStreamNotationDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamNotationDeclaration,
      which stays Python's own.
    """
    #  bool operator==(const QXmlStreamNotationDeclaration &lhs, const
    #      QXmlStreamNotationDeclaration &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK29QXmlStreamNotationDeclarationS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QXmlStreamNotationDeclaration) -> bool:
    """
    Calls Qt's 'bool operator!=(const QXmlStreamNotationDeclaration &lhs,
    const QXmlStreamNotationDeclaration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnotationdeclaration.html#operator!=

    Parameters
    ----------

    rhs : QXmlStreamNotationDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamNotationDeclaration,
      which stays Python's own.
    """
    #  bool operator!=(const QXmlStreamNotationDeclaration &lhs, const
    #      QXmlStreamNotationDeclaration &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK29QXmlStreamNotationDeclarationS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnotationdeclaration.html
    """
    #  QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration()
    self._noteCreation(
        QXmlStreamNotationDeclaration, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN29QXmlStreamNotationDeclarationC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QXmlStreamNotationDeclaration) -> None:
    """
    Calls Qt's
    'QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration(const
    QXmlStreamNotationDeclaration &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnotationdeclaration.html

    Parameters
    ----------

    other : QXmlStreamNotationDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamNotationDeclaration,
      which stays Python's own.
    """
    #  QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration(const
    #      QXmlStreamNotationDeclaration &other)
    self._noteCreation(
        QXmlStreamNotationDeclaration, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN29QXmlStreamNotationDeclarationC1ERKS_',
            self._valueOf(other),
        ))
    self._getUglySide()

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


#  Qt's 'QList<QXmlStreamNotationDeclaration>': the list of
#  QXmlStreamNotationDeclaration, which
#  'QList[QXmlStreamNotationDeclaration]' gives. It is made here, so that
#  there is one as soon as there can be a QXmlStreamNotationDeclaration. Qt
#  has a name of its own for it.
QXmlStreamNotationDeclarations = QList.createSpecialization(
    QXmlStreamNotationDeclaration, 'value',
    name='QXmlStreamNotationDeclarations',
    make='ritual_list_make_QXmlStreamNotationDeclaration',
    add='ritual_list_add_QXmlStreamNotationDeclaration',
    size='ritual_list_size_QXmlStreamNotationDeclaration',
    at='ritual_list_at_QXmlStreamNotationDeclaration',
    drop='ritual_list_drop_QXmlStreamNotationDeclaration',
)
