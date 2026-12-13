"""
QOpcUaBrowseRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuabrowserequest.h, Qt 6.12.0. Changes made here are lost,
#  save 'setBrowseDirection', 'setNodeClassMask', written by hand on
#  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QOpcUa

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QOpcUaBrowseRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaBrowseRequest: a plain Python object standing
  in front of one C++ QOpcUaBrowseRequest.

  C++ hands a QOpcUaBrowseRequest around as a copy, so every C++
  QOpcUaBrowseRequest behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaBrowseRequest that has a ritual and that
  Python can call so far, 8 names in all: 'browseDirection',
  'referenceTypeId', 'setReferenceTypeId', 'includeSubtypes',
  'setIncludeSubtypes', 'nodeClassMask', 'setBrowseDirection',
  'setNodeClassMask'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaBrowseRequest &QOpcUaBrowseRequest::operator=(const
    QOpcUaBrowseRequest &rhs)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QOpcUaBrowseRequest::~QOpcUaBrowseRequest()': the destructor:
    Python removes its C++ QOpcUaBrowseRequest by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOpcUaBrowseRequest is created at the first use, not by
    'QOpcUaBrowseRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaBrowseRequest back gives a copy the ritual made
    for Python, in a new cute QOpcUaBrowseRequest.
  - 'setBrowseDirection' and 'setNodeClassMask' are written by hand: each
    hands Qt the number of the member, or of the flags, by its address, as
    the ritual RitualGenerator writes takes it.
  """

  #  The enums Qt writes inside QOpcUaBrowseRequest, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class BrowseDirection(CuteNum, scoped=True):
    """
    The enum 'QOpcUaBrowseRequest::BrowseDirection' of Qt, with the 3 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Forward = Kee[int](0)
    Inverse = Kee[int](1)
    Both = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaBrowseRequest'

  #  Qt's '~QOpcUaBrowseRequest()'. Naming it makes this a value class:
  #  Python owns every C++ QOpcUaBrowseRequest behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QOpcUaBrowseRequestD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def browseDirection(self) -> BrowseDirection:
    """
    Calls Qt's 'QOpcUaBrowseRequest::BrowseDirection
    QOpcUaBrowseRequest::browseDirection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#browseDirection

    Returns
    -------

    BrowseDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'BrowseDirection(number)'
      gives.
    """
    #  QOpcUaBrowseRequest::BrowseDirection
    #      QOpcUaBrowseRequest::browseDirection() const
    return QOpcUaBrowseRequest.BrowseDirection(self.uglySide.call(
        'ritual_ZNK19QOpcUaBrowseRequest15browseDirectionEv',
    ))

  def referenceTypeId(self) -> str:
    """
    Calls Qt's 'QString QOpcUaBrowseRequest::referenceTypeId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#referenceTypeId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOpcUaBrowseRequest::referenceTypeId() const
    return self.uglySide.call(
        'ritual_ZNK19QOpcUaBrowseRequest15referenceTypeIdEv',
    )

  def includeSubtypes(self) -> bool:
    """
    Calls Qt's 'bool QOpcUaBrowseRequest::includeSubtypes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#includeSubtypes
    """
    #  bool QOpcUaBrowseRequest::includeSubtypes() const
    return self.uglySide.call(
        'ritual_ZNK19QOpcUaBrowseRequest15includeSubtypesEv',
    )

  def nodeClassMask(self) -> QOpcUa.NodeClasses:
    """
    Calls Qt's 'QOpcUa::NodeClasses QOpcUaBrowseRequest::nodeClassMask()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#nodeClassMask

    Returns
    -------

    QOpcUa.NodeClasses
      The value standing for the combination Qt gave back.
    """
    #  QOpcUa::NodeClasses QOpcUaBrowseRequest::nodeClassMask() const
    return QOpcUa.NodeClasses(self.uglySide.call(
        'ritual_ZNK19QOpcUaBrowseRequest13nodeClassMaskEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setReferenceTypeId(self, referenceTypeId: str) -> None:
    """
    Calls Qt's 'void QOpcUaBrowseRequest::setReferenceTypeId(const QString
    &referenceTypeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#setReferenceTypeId

    Parameters
    ----------

    referenceTypeId : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOpcUaBrowseRequest::setReferenceTypeId(const QString
    #      &referenceTypeId)
    self.uglySide.call(
        'ritual_ZN19QOpcUaBrowseRequest18setReferenceTypeIdERK7QString',
        referenceTypeId,
    )

  @overload(QOpcUa.ReferenceTypeId)
  def setReferenceTypeId(
      self,
      referenceTypeId: QOpcUa.ReferenceTypeId,
  ) -> None:
    """
    Calls Qt's 'void
    QOpcUaBrowseRequest::setReferenceTypeId(QOpcUa::ReferenceTypeId
    referenceTypeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#setReferenceTypeId

    Parameters
    ----------

    referenceTypeId : QOpcUa.ReferenceTypeId
      Passed on as its number.
    """
    #  void QOpcUaBrowseRequest::setReferenceTypeId(QOpcUa::ReferenceTypeId
    #      referenceTypeId)
    self.uglySide.call(
        'ritual_ZN19QOpcUaBrowseRequest18setReferenceTypeIdEN6QOpcUa15Refer'
        'enceTypeIdE',
        referenceTypeId.value,
    )

  @overload(bool)
  def setIncludeSubtypes(self, includeSubtypes: bool) -> None:
    """
    Calls Qt's 'void QOpcUaBrowseRequest::setIncludeSubtypes(bool
    includeSubtypes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#setIncludeSubtypes

    Parameters
    ----------

    includeSubtypes : bool
      Passed on as it is.
    """
    #  void QOpcUaBrowseRequest::setIncludeSubtypes(bool includeSubtypes)
    self.uglySide.call(
        'ritual_ZN19QOpcUaBrowseRequest18setIncludeSubtypesEb',
        includeSubtypes,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaBrowseRequest:
    """
    Gives a new QOpcUaBrowseRequest made by Qt's copy constructor: a C++
    QOpcUaBrowseRequest of its own, which Python owns, holding what this one
    holds.
    """
    return QOpcUaBrowseRequest(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaBrowseRequest:
    """As '__copy__': C++ copies a QOpcUaBrowseRequest whole."""
    return QOpcUaBrowseRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaBrowseRequest::QOpcUaBrowseRequest()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#QOpcUaBrowseRequest
    """
    #  QOpcUaBrowseRequest::QOpcUaBrowseRequest()
    self._noteCreation(QOpcUaBrowseRequest, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN19QOpcUaBrowseRequestC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOpcUaBrowseRequest) -> None:
    """
    Calls Qt's 'QOpcUaBrowseRequest::QOpcUaBrowseRequest(const
    QOpcUaBrowseRequest &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#QOpcUaBrowseRequest

    Parameters
    ----------

    other : QOpcUaBrowseRequest
      Passed on as a value: Qt reads the C++ QOpcUaBrowseRequest, which stays
      Python's own.
    """
    #  QOpcUaBrowseRequest::QOpcUaBrowseRequest(const QOpcUaBrowseRequest
    #      &other)
    self._noteCreation(QOpcUaBrowseRequest, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN19QOpcUaBrowseRequestC1ERKS_',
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

  @overload(BrowseDirection)
  def setBrowseDirection(self, browseDirection: BrowseDirection) -> None:
    """
    Calls Qt's 'void QOpcUaBrowseRequest::setBrowseDirection(const
    QOpcUaBrowseRequest::BrowseDirection &browseDirection)'. Written by hand
    on 2026-12-12: Qt takes the member by reference, and the ritual
    RitualGenerator writes takes it by its address. It is called here with
    the address of a C 'uint32_t' holding the number of the member: Qt
    declares BrowseDirection an 'enum class' of 'quint32', four bytes on
    every system.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#setBrowseDirection

    Parameters
    ----------

    browseDirection : BrowseDirection
      A member of QOpcUaBrowseRequest.BrowseDirection, passed on as its
      number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_uint32(browseDirection.value)
    #  void QOpcUaBrowseRequest::setBrowseDirection(const
    #      QOpcUaBrowseRequest::BrowseDirection &browseDirection)
    self.uglySide.call(
        'ritual_ZN19QOpcUaBrowseRequest18setBrowseDirectionERKNS_15BrowseDi'
        'rectionE',
        ctypes.addressof(number),
    )

  @overload(QOpcUa.NodeClasses)
  def setNodeClassMask(self, nodeClassMask: QOpcUa.NodeClasses) -> None:
    """
    Calls Qt's 'void QOpcUaBrowseRequest::setNodeClassMask(const
    QOpcUa::NodeClasses &nodeClassMask)'. Written by hand on 2026-12-12: Qt
    takes the flags by reference, and the ritual RitualGenerator writes takes
    them by their address. It is called here with the address of a C 'int'
    holding their number: a QFlags of QOpcUa::NodeClass, an 'enum class' of
    no type of its own, holds it as an 'int' on every system.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuabrowserequest.html#setNodeClassMask

    Parameters
    ----------

    nodeClassMask : QOpcUa.NodeClasses
      Passed on as its number: a member of QOpcUa.NodeClass, or a join of
      members.
    """
    import ctypes
    #  The flags as C++ keeps them, held here until the ritual has run.
    number = ctypes.c_int(nodeClassMask.value)
    #  void QOpcUaBrowseRequest::setNodeClassMask(const QOpcUa::NodeClasses
    #      &nodeClassMask)
    self.uglySide.call(
        'ritual_ZN19QOpcUaBrowseRequest16setNodeClassMaskERK6QFlagsIN6QOpcU'
        'a9NodeClassEE',
        ctypes.addressof(number),
    )
