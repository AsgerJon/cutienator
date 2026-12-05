"""
Qt3DCore::QNodeIdTypePair binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qnode.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNodeIdTypePair(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QNodeIdTypePair: a plain Python object
  standing in front of one C++ Qt3DCore::QNodeIdTypePair.

  C++ hands a Qt3DCore::QNodeIdTypePair around as a copy, so every C++
  Qt3DCore::QNodeIdTypePair behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::QNodeIdTypePair yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  Qt3DCore::QNodeIdTypePair that Python can read are attributes, 2 in all:
  'id', 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QNodeIdTypePair::~QNodeIdTypePair()': the destructor:
    Python removes its C++ Qt3DCore::QNodeIdTypePair by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::QNodeIdTypePair is created at the first use, not by
    'Qt3DCore::QNodeIdTypePair(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QNodeIdTypePair back gives a copy the
    ritual made for Python, in a new cute Qt3DCore::QNodeIdTypePair.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QNodeIdTypePair'

  #  Qt's '~Qt3DCore::QNodeIdTypePair()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::QNodeIdTypePair behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore15QNodeIdTypePairD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QNodeIdTypePair, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  id = Field()
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId Qt3DCore::QNodeIdTypePair::id'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QNodeIdTypePair. It keeps this object
    alive while it is held.
    """
    #  reads the data member QNodeId Qt3DCore::QNodeIdTypePair::id
    address = self.uglySide.call('ritual_get_8Qt3DCore15QNodeIdTypePair2id')
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @type.GET
  def _getType(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    Qt3DCore::QNodeIdTypePair::type'.
    """
    #  reads the data member const QMetaObject *
    #      Qt3DCore::QNodeIdTypePair::type
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore15QNodeIdTypePair4type',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DCore::QNodeIdTypePair::id'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('id', value, Qt3DCore.QNodeId)
    #  writes the data member QNodeId Qt3DCore::QNodeIdTypePair::id
    self.uglySide.call(
        'ritual_set_8Qt3DCore15QNodeIdTypePair2id', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    Qt3DCore::QNodeIdTypePair::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('type', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      Qt3DCore::QNodeIdTypePair::type
    self.uglySide.call(
        'ritual_set_8Qt3DCore15QNodeIdTypePair4type',
        self._addressOf(value, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNodeIdTypePair:
    """
    Gives a new Qt3DCore::QNodeIdTypePair made by Qt's copy constructor: a
    C++ Qt3DCore::QNodeIdTypePair of its own, which Python owns, holding what
    this one holds.
    """
    return QNodeIdTypePair(self)

  def __deepcopy__(self, memo: dict) -> QNodeIdTypePair:
    """As '__copy__': C++ copies a Qt3DCore::QNodeIdTypePair whole."""
    return QNodeIdTypePair(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QNodeIdTypePair::QNodeIdTypePair()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qnodeidtypepair.html#QNodeIdTypePair
    """
    #  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair()
    self._noteCreation(QNodeIdTypePair, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore15QNodeIdTypePairC1Ev',
    ))

  @overload(WAIT['Qt3DCore.QNodeId'], QMetaObject)
  @overload(WAIT['Qt3DCore.QNodeId'], NoneType)
  def __init__(
      self,
      _id: Qt3DCore.QNodeId,
      _type: Optional[QMetaObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QNodeIdTypePair::QNodeIdTypePair(QNodeId _id, const
    QMetaObject *_type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qnodeidtypepair.html#QNodeIdTypePair

    Parameters
    ----------

    _id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    _type : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair(QNodeId _id, const
    #      QMetaObject *_type)
    self._noteCreation(QNodeIdTypePair, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore15QNodeIdTypePairC1ENS_7QNodeIdEPK11QMetaObject',
        self._valueOf(_id), self._addressOf(_type, 'QMetaObject'),
    ))

  @overload(THIS)
  def __init__(self, other: QNodeIdTypePair) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QNodeIdTypePair::QNodeIdTypePair(const
    Qt3DCore::QNodeIdTypePair &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qnodeidtypepair.html#QNodeIdTypePair

    Parameters
    ----------

    other : QNodeIdTypePair
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeIdTypePair, which
      stays Python's own.
    """
    #  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair(const
    #      Qt3DCore::QNodeIdTypePair &other)
    self._noteCreation(QNodeIdTypePair, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore15QNodeIdTypePairC1ERKS0_',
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


#  Qt's 'QList<Qt3DCore::QNodeIdTypePair>': the list of
#  Qt3DCore::QNodeIdTypePair, which 'QList[QNodeIdTypePair]' gives. It is
#  made here, so that there is one as soon as there can be a
#  Qt3DCore::QNodeIdTypePair.
QList.createSpecialization(
    QNodeIdTypePair, 'value',
    make='ritual_list_make_Qt3DCore__QNodeIdTypePair',
    add='ritual_list_add_Qt3DCore__QNodeIdTypePair',
    size='ritual_list_size_Qt3DCore__QNodeIdTypePair',
    at='ritual_list_at_Qt3DCore__QNodeIdTypePair',
    drop='ritual_list_drop_Qt3DCore__QNodeIdTypePair',
)
