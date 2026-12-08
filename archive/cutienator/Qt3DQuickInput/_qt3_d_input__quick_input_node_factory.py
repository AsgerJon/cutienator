"""
Qt3DInput::QuickInputNodeFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickInput/6.12.0/Qt3DQuickInput/private/qt3dquickinputnodefactory_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DInput::QuickInputNodeFactory to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QuickInputNodeFactory(Qt3DCore.QAbstractNodeFactory):
  """
  The cute side of Qt's Qt3DInput::QuickInputNodeFactory: a plain Python
  object standing in front of one C++ Qt3DInput::QuickInputNodeFactory.

  It is built on the cute 'Qt3DCore::QAbstractNodeFactory', as Qt's
  Qt3DInput::QuickInputNodeFactory is built on Qt's
  Qt3DCore::QAbstractNodeFactory, and has everything that class has.

  C++ hands a Qt3DInput::QuickInputNodeFactory around as a copy, so every C++
  Qt3DInput::QuickInputNodeFactory behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QuickInputNodeFactory that has a ritual
  and that Python can call so far, 2 names in all: 'createNode',
  'registerType'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QuickInputNodeFactory::~QuickInputNodeFactory()': the
    destructor: Python removes its C++ Qt3DInput::QuickInputNodeFactory by
    it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ Qt3DInput::QuickInputNodeFactory is created at the first use, not
    by 'Qt3DInput::QuickInputNodeFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QuickInputNodeFactory back gives a copy
    the ritual made for Python, in a new cute
    Qt3DInput::QuickInputNodeFactory.
  - Each name of Qt's Qt3DInput::QuickInputNodeFactory that has no cute
    function yet, 'instance', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DInput::QuickInputNodeFactory, each a
  #  class in here as in C++.

  class Type(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DInput::QuickInputNodeFactory::Type: a plain
    Python object standing in front of one C++
    Qt3DInput::QuickInputNodeFactory::Type.

    C++ hands a Qt3DInput::QuickInputNodeFactory::Type around as a copy, so
    every C++ Qt3DInput::QuickInputNodeFactory::Type behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DInput::QuickInputNodeFactory::Type yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    Qt3DInput::QuickInputNodeFactory::Type that Python can read are
    attributes, 3 in all: 'quickName', 't', 'resolved'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DInput::QuickInputNodeFactory::Type::~Type()': the destructor:
      Python removes its C++ Qt3DInput::QuickInputNodeFactory::Type by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ Qt3DInput::QuickInputNodeFactory::Type is created at the first
      use, not by 'Qt3DInput::QuickInputNodeFactory::Type(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DInput::QuickInputNodeFactory::Type back gives a
      copy the ritual made for Python, in a new cute
      Qt3DInput::QuickInputNodeFactory::Type.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DInput::QuickInputNodeFactory::Type'

    #  Qt's '~Qt3DInput::QuickInputNodeFactory::Type()'. Naming it makes this
    #  a value class: Python owns every C++
    #  Qt3DInput::QuickInputNodeFactory::Type behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN9Qt3DInput21QuickInputNodeFactory4TypeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DInput::QuickInputNodeFactory::Type, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    quickName = Field()
    t = Field()
    resolved = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @quickName.GET
    def _getQuickName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      Qt3DInput::QuickInputNodeFactory::Type::quickName' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DInput::QuickInputNodeFactory::Type. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      Qt3DInput::QuickInputNodeFactory::Type::quickName
      address = self.uglySide.call(
          'ritual_get_9Qt3DInput21QuickInputNodeFactory4Type9quickName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @t.GET
    def _getT(self) -> QQmlType:
      """
      Reads Qt's data member 'QQmlType
      Qt3DInput::QuickInputNodeFactory::Type::t' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DInput::QuickInputNodeFactory::Type. It keeps this object alive
      while it is held.
      """
      #  reads the data member QQmlType
      #      Qt3DInput::QuickInputNodeFactory::Type::t
      address = self.uglySide.call(
          'ritual_get_9Qt3DInput21QuickInputNodeFactory4Type1t',
      )
      from ..QtQml import QQmlType
      return QQmlType._cuteInside(address, self)

    @resolved.GET
    def _getResolved(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DInput::QuickInputNodeFactory::Type::resolved'.
      """
      #  reads the data member bool
      #      Qt3DInput::QuickInputNodeFactory::Type::resolved
      return self.uglySide.call(
          'ritual_get_9Qt3DInput21QuickInputNodeFactory4Type8resolved',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @quickName.SET
    def _setQuickName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      Qt3DInput::QuickInputNodeFactory::Type::quickName'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('quickName', value, QByteArray)
      #  writes the data member QByteArray
      #      Qt3DInput::QuickInputNodeFactory::Type::quickName
      self.uglySide.call(
          'ritual_set_9Qt3DInput21QuickInputNodeFactory4Type9quickName',
          self._valueOf(value),
      )

    @t.SET
    def _setT(self, value: QQmlType) -> None:
      """
      Writes Qt's data member 'QQmlType
      Qt3DInput::QuickInputNodeFactory::Type::t'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQml import QQmlType
      if not isinstance(value, QQmlType):
        raise TypeException('t', value, QQmlType)
      #  writes the data member QQmlType
      #      Qt3DInput::QuickInputNodeFactory::Type::t
      self.uglySide.call(
          'ritual_set_9Qt3DInput21QuickInputNodeFactory4Type1t',
          self._valueOf(value),
      )

    @resolved.SET
    def _setResolved(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DInput::QuickInputNodeFactory::Type::resolved'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('resolved', value, bool)
      #  writes the data member bool
      #      Qt3DInput::QuickInputNodeFactory::Type::resolved
      self.uglySide.call(
          'ritual_set_9Qt3DInput21QuickInputNodeFactory4Type8resolved',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Type:
      """
      Gives a new Qt3DInput::QuickInputNodeFactory::Type made by Qt's copy
      constructor: a C++ Qt3DInput::QuickInputNodeFactory::Type of its own,
      which Python owns, holding what this one holds.
      """
      return QuickInputNodeFactory.Type(self)

    def __deepcopy__(self, memo: dict) -> Type:
      """As '__copy__': C++ copies a Qt3DInput::QuickInputNodeFactory::Type whole."""
      return QuickInputNodeFactory.Type(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DInput::QuickInputNodeFactory::Type::Type()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dinput-quickinputnodefactory-type.html#Type
      """
      #  Qt3DInput::QuickInputNodeFactory::Type::Type()
      self._noteCreation(
          QuickInputNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickInput',
              'ritual_ZN9Qt3DInput21QuickInputNodeFactory4TypeC1Ev',
          ))

    @overload(str, int, int)
    @overload(NoneType, int, int)
    def __init__(
        self,
        quickName: Optional[str],
        major: int,
        minor: int,
    ) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DInput::QuickInputNodeFactory::Type::Type(const char *quickName,
      int major, int minor)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dinput-quickinputnodefactory-type.html#Type

      Parameters
      ----------

      quickName : Optional[str]
        Passed on as the bytes of the text. None is passed on as no text.

      major : int
        Passed on as it is.

      minor : int
        Passed on as it is.
      """
      #  Qt3DInput::QuickInputNodeFactory::Type::Type(const char *quickName,
      #      int major, int minor)
      self._noteCreation(
          QuickInputNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickInput',
              'ritual_ZN9Qt3DInput21QuickInputNodeFactory4TypeC1EPKcii',
              self._bytesOf(quickName), major, minor,
          ))

    @overload(THIS)
    def __init__(self, other: QuickInputNodeFactory.Type) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DInput::QuickInputNodeFactory::Type::Type(const
      Qt3DInput::QuickInputNodeFactory::Type &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dinput-quickinputnodefactory-type.html#Type

      Parameters
      ----------

      other : QuickInputNodeFactory.Type
        Passed on as a value: Qt reads the C++
        Qt3DInput::QuickInputNodeFactory::Type, which stays Python's own.
      """
      #  Qt3DInput::QuickInputNodeFactory::Type::Type(const
      #      Qt3DInput::QuickInputNodeFactory::Type &other)
      self._noteCreation(
          QuickInputNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickInput',
              'ritual_ZN9Qt3DInput21QuickInputNodeFactory4TypeC1ERKS1_',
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
  __qt_class__ = 'Qt3DInput::QuickInputNodeFactory'

  #  Qt's '~Qt3DInput::QuickInputNodeFactory()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QuickInputNodeFactory behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput21QuickInputNodeFactoryD1Ev'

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

  def __copy__(self) -> QuickInputNodeFactory:
    """
    Gives a new Qt3DInput::QuickInputNodeFactory made by Qt's copy
    constructor: a C++ Qt3DInput::QuickInputNodeFactory of its own, which
    Python owns, holding what this one holds.
    """
    return QuickInputNodeFactory(self)

  def __deepcopy__(self, memo: dict) -> QuickInputNodeFactory:
    """As '__copy__': C++ copies a Qt3DInput::QuickInputNodeFactory whole."""
    return QuickInputNodeFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QuickInputNodeFactory::QuickInputNodeFactory()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-quickinputnodefactory.html
    """
    #  Qt3DInput::QuickInputNodeFactory::QuickInputNodeFactory()
    self._noteCreation(QuickInputNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuickInput', 'ritual_ZN9Qt3DInput21QuickInputNodeFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QuickInputNodeFactory) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QuickInputNodeFactory::QuickInputNodeFactory(const
    Qt3DInput::QuickInputNodeFactory &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-quickinputnodefactory.html

    Parameters
    ----------

    other : QuickInputNodeFactory
      Passed on as a value: Qt reads the C++
      Qt3DInput::QuickInputNodeFactory, which stays Python's own.
    """
    #  Qt3DInput::QuickInputNodeFactory::QuickInputNodeFactory(const
    #      Qt3DInput::QuickInputNodeFactory &other)
    self._noteCreation(QuickInputNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuickInput',
        'ritual_ZN9Qt3DInput21QuickInputNodeFactoryC1ERKS0_',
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

  @overload(str)
  @overload(NoneType)
  def createNode(self, type: Optional[str]) -> Optional[Qt3DCore.QNode]:
    """
    Calls Qt's 'Qt3DCore::QNode
    *Qt3DInput::QuickInputNodeFactory::createNode(const char *type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-quickinputnodefactory.html#createNode

    Parameters
    ----------

    type : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[Qt3DCore.QNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QNode *Qt3DInput::QuickInputNodeFactory::createNode(const
    #      char *type)
    ritual = 'ritual_ZN9Qt3DInput21QuickInputNodeFactory10createNodeEPKc'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9Qt3DInput21QuickInputNodeFactory10createNodeEPKc')
    address = self.uglySide.call(ritual, self._bytesOf(type))
    return Qt3DCore.QNode._cuteAt(address)

  @overload(str, str, int, int)
  @overload(str, NoneType, int, int)
  @overload(NoneType, str, int, int)
  @overload(NoneType, NoneType, int, int)
  def registerType(
      self,
      className: Optional[str],
      quickName: Optional[str],
      major: int,
      minor: int,
  ) -> None:
    """
    Calls Qt's 'void Qt3DInput::QuickInputNodeFactory::registerType(const
    char *className, const char *quickName, int major, int minor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-quickinputnodefactory.html#registerType

    Parameters
    ----------

    className : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    quickName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    major : int
      Passed on as it is.

    minor : int
      Passed on as it is.
    """
    #  void Qt3DInput::QuickInputNodeFactory::registerType(const char
    #      *className, const char *quickName, int major, int minor)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput21QuickInputNodeFactory12registerTypeEPKcS2_ii',
        self._bytesOf(className), self._bytesOf(quickName), major, minor,
    )

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QuickInputNodeFactory
    *Qt3DInput::QuickInputNodeFactory::instance()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'quick_Input_node_factory'; did you mean
    'QuickInputNodeFactory'?.
    """
    raise NotImplementedError(
        "'Qt3DInput.QuickInputNodeFactory.instance' has no cute function "
        "yet. Qt's 'QuickInputNodeFactory "
        "*Qt3DInput::QuickInputNodeFactory::instance()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'quick_Input_node_factory'; did you mean 'QuickInputNodeFactory'?.")
