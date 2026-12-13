"""
QDomEntity binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtXml/qdom.h, Qt
#  6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QDomNode


class QDomEntity(QDomNode):
  """
  The cute side of Qt's QDomEntity: a plain Python object standing in front
  of one C++ QDomEntity.

  It is built on the cute 'QDomNode', as Qt's QDomEntity is built on Qt's
  QDomNode, and has everything that class has.

  C++ hands a QDomEntity around as a copy, so every C++ QDomEntity behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomEntity that has a ritual and that Python can
  call so far, 4 names in all: 'publicId', 'systemId', 'notationName',
  'nodeType'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomEntity &QDomEntity::operator=(const QDomEntity &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDomEntity::~QDomEntity()': the destructor: Python removes its C++
    QDomEntity by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 9 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QDomEntity is created by 'QDomEntity(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomEntity back gives a copy the ritual made for
    Python, in a new cute QDomEntity.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomEntity'

  #  Qt's '~QDomEntity()'. Naming it makes this a value class: Python owns
  #  every C++ QDomEntity behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QDomEntityD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def publicId(self) -> str:
    """
    Calls Qt's 'QString QDomEntity::publicId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomentity.html#publicId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDomEntity::publicId() const
    return self.uglySide.call('ritual_ZNK10QDomEntity8publicIdEv')

  def systemId(self) -> str:
    """
    Calls Qt's 'QString QDomEntity::systemId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomentity.html#systemId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDomEntity::systemId() const
    return self.uglySide.call('ritual_ZNK10QDomEntity8systemIdEv')

  def notationName(self) -> str:
    """
    Calls Qt's 'QString QDomEntity::notationName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomentity.html#notationName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDomEntity::notationName() const
    return self.uglySide.call('ritual_ZNK10QDomEntity12notationNameEv')

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomEntity::nodeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomentity.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomEntity::nodeType() const
    return QDomNode.NodeType(self.uglySide.call(
        'ritual_ZNK10QDomEntity8nodeTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomEntity:
    """
    Gives a new QDomEntity made by Qt's copy constructor: a C++ QDomEntity of
    its own, which Python owns, holding what this one holds.
    """
    return QDomEntity(self)

  def __deepcopy__(self, memo: dict) -> QDomEntity:
    """As '__copy__': C++ copies a QDomEntity whole."""
    return QDomEntity(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDomEntity::QDomEntity()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdomentity.html#QDomEntity
    """
    #  QDomEntity::QDomEntity()
    self._noteCreation(QDomEntity, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN10QDomEntityC1Ev',
    ))

  @overload(THIS)
  def __init__(self, entity: QDomEntity) -> None:
    """
    Calls Qt's 'QDomEntity::QDomEntity(const QDomEntity &entity)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdomentity.html#QDomEntity

    Parameters
    ----------

    entity : QDomEntity
      Passed on as a value: Qt reads the C++ QDomEntity, which stays Python's
      own.
    """
    #  QDomEntity::QDomEntity(const QDomEntity &entity)
    self._noteCreation(QDomEntity, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN10QDomEntityC1ERKS_', self._valueOf(entity),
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
