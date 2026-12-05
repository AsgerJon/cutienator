"""
qdesigner_internal::CETypes binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::CETypes to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CETypes(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::CETypes: a plain Python object
  standing in front of one C++ qdesigner_internal::CETypes.

  C++ hands a qdesigner_internal::CETypes around as a copy, so every C++
  qdesigner_internal::CETypes behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's qdesigner_internal::CETypes yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::CETypes::~CETypes()': the destructor: Python
    removes its C++ qdesigner_internal::CETypes by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::CETypes is created at the first use, not by
    'qdesigner_internal::CETypes(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::CETypes back gives a copy the
    ritual made for Python, in a new cute qdesigner_internal::CETypes.
  """

  #  The enums Qt writes inside qdesigner_internal::CETypes, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class LineDir(CuteNum):
    """
    The enum 'qdesigner_internal::CETypes::LineDir' of Qt, with the 4 names
    Qt gives in it.
    """

    UpDir = Kee[int](0)
    DownDir = Kee[int](1)
    RightDir = Kee[int](2)
    LeftDir = Kee[int](3)

  #  The classes Qt writes inside qdesigner_internal::CETypes, each a class
  #  in here as in C++.

  class EndPoint(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's qdesigner_internal::CETypes::EndPoint: a plain
    Python object standing in front of one C++
    qdesigner_internal::CETypes::EndPoint.

    C++ hands a qdesigner_internal::CETypes::EndPoint around as a copy, so
    every C++ qdesigner_internal::CETypes::EndPoint behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's qdesigner_internal::CETypes::EndPoint that has a
    ritual and that Python can call so far, 3 names in all: 'isNull',
    '__eq__', '__ne__'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    qdesigner_internal::CETypes::EndPoint that Python can read are
    attributes, 2 in all: 'con', 'type'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'qdesigner_internal::CETypes::EndPoint::~EndPoint()': the
      destructor: Python removes its C++
      qdesigner_internal::CETypes::EndPoint by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ qdesigner_internal::CETypes::EndPoint is created at the first
      use, not by 'qdesigner_internal::CETypes::EndPoint(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a qdesigner_internal::CETypes::EndPoint back gives a
      copy the ritual made for Python, in a new cute
      qdesigner_internal::CETypes::EndPoint.
    """

    #  The enums Qt writes inside qdesigner_internal::CETypes::EndPoint, each
    #  a class in here as in C++, and the names Qt has for the combinations
    #  of its flags enums.

    class Type(CuteNum):
      """
      The enum 'qdesigner_internal::CETypes::EndPoint::Type' of Qt, with the
      2 names Qt gives in it.
      """

      Source = Kee[int](0)
      Target = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'qdesigner_internal::CETypes::EndPoint'

    #  Qt's '~qdesigner_internal::CETypes::EndPoint()'. Naming it makes this
    #  a value class: Python owns every C++
    #  qdesigner_internal::CETypes::EndPoint behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN18qdesigner_internal7CETypes8EndPointD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's qdesigner_internal::CETypes::EndPoint, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    con = Field()
    type = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @con.GET
    def _getCon(self) -> Optional[qdesigner_internal.Connection]:
      """
      Reads Qt's data member 'qdesigner_internal::Connection *
      qdesigner_internal::CETypes::EndPoint::con'.
      """
      #  reads the data member Connection *
      #      qdesigner_internal::CETypes::EndPoint::con
      address = self.uglySide.call(
          'ritual_get_18qdesigner_internal7CETypes8EndPoint3con',
      )
      return qdesigner_internal.Connection._cuteAt(address)

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'qdesigner_internal::CETypes::EndPoint::Type
      qdesigner_internal::CETypes::EndPoint::type'.
      """
      #  reads the data member Type
      #      qdesigner_internal::CETypes::EndPoint::type
      return CETypes.EndPoint.Type(self.uglySide.call(
          'ritual_get_18qdesigner_internal7CETypes8EndPoint4type',
      ))

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool qdesigner_internal::CETypes::EndPoint::isNull()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-cetypes-endpoint.html#isNull
      """
      #  bool qdesigner_internal::CETypes::EndPoint::isNull() const
      return self.uglySide.call(
          'ritual_ZNK18qdesigner_internal7CETypes8EndPoint6isNullEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @con.SET
    def _setCon(self, value: qdesigner_internal.Connection) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::Connection *
      qdesigner_internal::CETypes::EndPoint::con'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (qdesigner_internal.Connection, NoneType)):
        raise TypeException(
            'con', value, qdesigner_internal.Connection, NoneType)
      #  writes the data member Connection *
      #      qdesigner_internal::CETypes::EndPoint::con
      self.uglySide.call(
          'ritual_set_18qdesigner_internal7CETypes8EndPoint3con',
          self._addressOf(value),
      )

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'qdesigner_internal::CETypes::EndPoint::Type
      qdesigner_internal::CETypes::EndPoint::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, CETypes.EndPoint.Type):
        raise TypeException('type', value, CETypes.EndPoint.Type)
      #  writes the data member Type
      #      qdesigner_internal::CETypes::EndPoint::type
      self.uglySide.call(
          'ritual_set_18qdesigner_internal7CETypes8EndPoint4type',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> EndPoint:
      """
      Gives a new qdesigner_internal::CETypes::EndPoint made by Qt's copy
      constructor: a C++ qdesigner_internal::CETypes::EndPoint of its own,
      which Python owns, holding what this one holds.
      """
      return CETypes.EndPoint(self)

    def __deepcopy__(self, memo: dict) -> EndPoint:
      """As '__copy__': C++ copies a qdesigner_internal::CETypes::EndPoint whole."""
      return CETypes.EndPoint(self)

    @overload(THIS)
    def __eq__(self, other: CETypes.EndPoint) -> bool:
      """
      Calls Qt's 'bool
      qdesigner_internal::CETypes::EndPoint::operator==(const EndPoint
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-cetypes-endpoint.html

      Parameters
      ----------

      other : CETypes.EndPoint
        Passed on as a value: Qt reads the C++
        qdesigner_internal::CETypes::EndPoint, which stays Python's own.
      """
      #  bool qdesigner_internal::CETypes::EndPoint::operator==(const
      #      EndPoint &other) const
      return self.uglySide.call(
          'ritual_ZNK18qdesigner_internal7CETypes8EndPointeqERKS1_',
          self._valueOf(other),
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
    def __ne__(self, other: CETypes.EndPoint) -> bool:
      """
      Calls Qt's 'bool
      qdesigner_internal::CETypes::EndPoint::operator!=(const EndPoint
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-cetypes-endpoint.html

      Parameters
      ----------

      other : CETypes.EndPoint
        Passed on as a value: Qt reads the C++
        qdesigner_internal::CETypes::EndPoint, which stays Python's own.
      """
      #  bool qdesigner_internal::CETypes::EndPoint::operator!=(const
      #      EndPoint &other) const
      return self.uglySide.call(
          'ritual_ZNK18qdesigner_internal7CETypes8EndPointneERKS1_',
          self._valueOf(other),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(WAIT['qdesigner_internal.Connection'])
    @overload(NoneType)
    @overload(WAIT['qdesigner_internal.Connection'], Type)
    @overload(NoneType, Type)
    def __init__(
        self,
        _con: Optional[qdesigner_internal.Connection] = None,
        _type: Type = Type.Source,
    ) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::CETypes::EndPoint::EndPoint(Connection *_con, Type
      _type)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-cetypes-endpoint.html

      Parameters
      ----------

      _con : Optional[qdesigner_internal.Connection]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.

      _type : Type
        Passed on as its number. May be left out, as in Qt: it is then
        Type.Source.
      """
      #  qdesigner_internal::CETypes::EndPoint::EndPoint(Connection *_con,
      #      Type _type)
      self._noteCreation(CETypes.EndPoint, lambda: Rituals.callFrom(
          'QtDesigner',
          'ritual_ZN18qdesigner_internal7CETypes8EndPointC1EPNS_10Connectio'
          'nENS1_4TypeE',
          self._addressOf(_con), _type.value,
      ))

    @overload(THIS)
    def __init__(self, other: CETypes.EndPoint) -> None:
      """
      Notes what was given, for Qt's
      'qdesigner_internal::CETypes::EndPoint::EndPoint(const
      qdesigner_internal::CETypes::EndPoint &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesigner_internal-cetypes-endpoint.html

      Parameters
      ----------

      other : CETypes.EndPoint
        Passed on as a value: Qt reads the C++
        qdesigner_internal::CETypes::EndPoint, which stays Python's own.
      """
      #  qdesigner_internal::CETypes::EndPoint::EndPoint(const
      #      qdesigner_internal::CETypes::EndPoint &other)
      self._noteCreation(CETypes.EndPoint, lambda: Rituals.callFrom(
          'QtDesigner',
          'ritual_ZN18qdesigner_internal7CETypes8EndPointC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::CETypes'

  #  Qt's '~qdesigner_internal::CETypes()'. Naming it makes this a value
  #  class: Python owns every C++ qdesigner_internal::CETypes behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18qdesigner_internal7CETypesD1Ev'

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

  def __copy__(self) -> CETypes:
    """
    Gives a new qdesigner_internal::CETypes made by Qt's copy constructor: a
    C++ qdesigner_internal::CETypes of its own, which Python owns, holding
    what this one holds.
    """
    return CETypes(self)

  def __deepcopy__(self, memo: dict) -> CETypes:
    """As '__copy__': C++ copies a qdesigner_internal::CETypes whole."""
    return CETypes(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'qdesigner_internal::CETypes::CETypes()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-cetypes.html#CETypes
    """
    #  qdesigner_internal::CETypes::CETypes()
    self._noteCreation(CETypes, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal7CETypesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CETypes) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::CETypes::CETypes(const qdesigner_internal::CETypes
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-cetypes.html#CETypes

    Parameters
    ----------

    other : CETypes
      Passed on as a value: Qt reads the C++ qdesigner_internal::CETypes,
      which stays Python's own.
    """
    #  qdesigner_internal::CETypes::CETypes(const qdesigner_internal::CETypes
    #      &other)
    self._noteCreation(CETypes, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal7CETypesC1ERKS0_',
        self._valueOf(other, 'qdesigner_internal::CETypes'),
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
