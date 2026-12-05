"""
QQmlJS::AST::BoundName binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::BoundName to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BoundName(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::BoundName: a plain Python object
  standing in front of one C++ QQmlJS::AST::BoundName.

  C++ hands a QQmlJS::AST::BoundName around as a copy, so every C++
  QQmlJS::AST::BoundName behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::BoundName that has a ritual and that
  Python can call so far, 1 name in all: 'isInjected'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::BoundName that Python can read are attributes, 2 in all: 'id',
  'location'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::BoundName::~BoundName()': the destructor: Python
    removes its C++ QQmlJS::AST::BoundName by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QQmlJS::AST::BoundName is created at the first use, not by
    'QQmlJS::AST::BoundName(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::AST::BoundName back gives a copy the ritual
    made for Python, in a new cute QQmlJS::AST::BoundName.
  """

  #  The enums Qt writes inside QQmlJS::AST::BoundName, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QQmlJS::AST::BoundName::Type' of Qt, with the 2 names Qt gives
    in it.
    """

    Declared = Kee[int](0)
    Injected = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::BoundName'

  #  Qt's '~QQmlJS::AST::BoundName()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::AST::BoundName behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS3AST9BoundNameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::BoundName, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJS::AST::BoundName::id'.
    """
    #  reads the data member QString QQmlJS::AST::BoundName::id
    return self.uglySide.call('ritual_get_6QQmlJS3AST9BoundName2id')

  @location.GET
  def _getLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::BoundName::location' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::AST::BoundName. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJS::AST::BoundName::location
    address = self.uglySide.call('ritual_get_6QQmlJS3AST9BoundName8location')
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def isInjected(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::BoundName::isInjected() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-boundname.html#isInjected
    """
    #  bool QQmlJS::AST::BoundName::isInjected() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST9BoundName10isInjectedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJS::AST::BoundName::id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QString QQmlJS::AST::BoundName::id
    self.uglySide.call('ritual_set_6QQmlJS3AST9BoundName2id', value)

  @location.SET
  def _setLocation(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::BoundName::location'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('location', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJS::AST::BoundName::location
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST9BoundName8location', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BoundName:
    """
    Gives a new QQmlJS::AST::BoundName made by Qt's copy constructor: a C++
    QQmlJS::AST::BoundName of its own, which Python owns, holding what this
    one holds.
    """
    return BoundName(self)

  def __deepcopy__(self, memo: dict) -> BoundName:
    """As '__copy__': C++ copies a QQmlJS::AST::BoundName whole."""
    return BoundName(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      str, WAIT['QQmlJS.SourceLocation'], WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(str, WAIT['QQmlJS.SourceLocation'], NoneType)
  @overload(
      str, WAIT['QQmlJS.SourceLocation'], WAIT['QQmlJS.AST.TypeAnnotation'],
      Type,
  )
  @overload(str, WAIT['QQmlJS.SourceLocation'], NoneType, Type)
  def __init__(
      self,
      id: str,
      location: QQmlJS.SourceLocation,
      typeAnnotation: Optional[QQmlJS.AST.TypeAnnotation],
      type: Type = Type.Declared,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::BoundName::BoundName(const
    QString &id, const QQmlJS::SourceLocation &location, TypeAnnotation
    *typeAnnotation, Type type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-boundname.html#BoundName

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    typeAnnotation : Optional[QQmlJS.AST.TypeAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Type
      Passed on as its number. May be left out, as in Qt: it is then
      Type.Declared.
    """
    #  QQmlJS::AST::BoundName::BoundName(const QString &id, const
    #      QQmlJS::SourceLocation &location, TypeAnnotation *typeAnnotation,
    #      Type type)
    self._noteCreation(BoundName, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST9BoundNameC1ERK7QStringRKNS_14SourceLocationEP'
        'NS0_14TypeAnnotationENS1_4TypeE',
        id, self._valueOf(location), self._addressOf(typeAnnotation),
        type.value,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::BoundName::BoundName()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-boundname.html#BoundName
    """
    #  QQmlJS::AST::BoundName::BoundName()
    self._noteCreation(BoundName, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST9BoundNameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BoundName) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::BoundName::BoundName(const
    QQmlJS::AST::BoundName &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-boundname.html#BoundName

    Parameters
    ----------

    other : BoundName
      Passed on as a value: Qt reads the C++ QQmlJS::AST::BoundName, which
      stays Python's own.
    """
    #  QQmlJS::AST::BoundName::BoundName(const QQmlJS::AST::BoundName &other)
    self._noteCreation(BoundName, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST9BoundNameC1ERKS1_',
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
