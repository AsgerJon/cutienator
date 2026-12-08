"""
Qt3DCore::QuickNodeFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquicknodefactory_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::QuickNodeFactory to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class QuickNodeFactory(Qt3DCore.QAbstractNodeFactory):
  """
  The cute side of Qt's Qt3DCore::QuickNodeFactory: a plain Python object
  standing in front of one C++ Qt3DCore::QuickNodeFactory.

  It is built on the cute 'Qt3DCore::QAbstractNodeFactory', as Qt's
  Qt3DCore::QuickNodeFactory is built on Qt's Qt3DCore::QAbstractNodeFactory,
  and has everything that class has.

  C++ hands a Qt3DCore::QuickNodeFactory around as a copy, so every C++
  Qt3DCore::QuickNodeFactory behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QuickNodeFactory that has a ritual and
  that Python can call so far, 2 names in all: 'createNode', 'registerType'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QuickNodeFactory::~QuickNodeFactory()': the destructor:
    Python removes its C++ Qt3DCore::QuickNodeFactory by it, and has no other
    use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ Qt3DCore::QuickNodeFactory is created at the first use, not by
    'Qt3DCore::QuickNodeFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QuickNodeFactory back gives a copy the
    ritual made for Python, in a new cute Qt3DCore::QuickNodeFactory.
  - Each name of Qt's Qt3DCore::QuickNodeFactory that has no cute function
    yet, 'instance', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside Qt3DCore::QuickNodeFactory, each a class in
  #  here as in C++.

  class Type(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DCore::QuickNodeFactory::Type: a plain Python
    object standing in front of one C++ Qt3DCore::QuickNodeFactory::Type.

    C++ hands a Qt3DCore::QuickNodeFactory::Type around as a copy, so every
    C++ Qt3DCore::QuickNodeFactory::Type behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's Qt3DCore::QuickNodeFactory::Type yet. It can be made
    from Python, in 3 ways; see '__init__'. The data members of Qt's
    Qt3DCore::QuickNodeFactory::Type that Python can read are attributes, 3
    in all: 'quickName', 't', 'resolved'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DCore::QuickNodeFactory::Type::~Type()': the destructor:
      Python removes its C++ Qt3DCore::QuickNodeFactory::Type by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ Qt3DCore::QuickNodeFactory::Type is created at the first use,
      not by 'Qt3DCore::QuickNodeFactory::Type(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DCore::QuickNodeFactory::Type back gives a copy
      the ritual made for Python, in a new cute
      Qt3DCore::QuickNodeFactory::Type.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DCore::QuickNodeFactory::Type'

    #  Qt's '~Qt3DCore::QuickNodeFactory::Type()'. Naming it makes this a
    #  value class: Python owns every C++ Qt3DCore::QuickNodeFactory::Type
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8Qt3DCore16QuickNodeFactory4TypeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DCore::QuickNodeFactory::Type, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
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
      Qt3DCore::QuickNodeFactory::Type::quickName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DCore::QuickNodeFactory::Type. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      Qt3DCore::QuickNodeFactory::Type::quickName
      address = self.uglySide.call(
          'ritual_get_8Qt3DCore16QuickNodeFactory4Type9quickName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @t.GET
    def _getT(self) -> QQmlType:
      """
      Reads Qt's data member 'QQmlType Qt3DCore::QuickNodeFactory::Type::t'
      in place: what it gives stands for the member itself, and a change made
      through it changes this Qt3DCore::QuickNodeFactory::Type. It keeps this
      object alive while it is held.
      """
      #  reads the data member QQmlType Qt3DCore::QuickNodeFactory::Type::t
      address = self.uglySide.call(
          'ritual_get_8Qt3DCore16QuickNodeFactory4Type1t',
      )
      from ..QtQml import QQmlType
      return QQmlType._cuteInside(address, self)

    @resolved.GET
    def _getResolved(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DCore::QuickNodeFactory::Type::resolved'.
      """
      #  reads the data member bool
      #      Qt3DCore::QuickNodeFactory::Type::resolved
      return self.uglySide.call(
          'ritual_get_8Qt3DCore16QuickNodeFactory4Type8resolved',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @quickName.SET
    def _setQuickName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      Qt3DCore::QuickNodeFactory::Type::quickName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('quickName', value, QByteArray)
      #  writes the data member QByteArray
      #      Qt3DCore::QuickNodeFactory::Type::quickName
      self.uglySide.call(
          'ritual_set_8Qt3DCore16QuickNodeFactory4Type9quickName',
          self._valueOf(value),
      )

    @t.SET
    def _setT(self, value: QQmlType) -> None:
      """
      Writes Qt's data member 'QQmlType Qt3DCore::QuickNodeFactory::Type::t'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtQml import QQmlType
      if not isinstance(value, QQmlType):
        raise TypeException('t', value, QQmlType)
      #  writes the data member QQmlType Qt3DCore::QuickNodeFactory::Type::t
      self.uglySide.call(
          'ritual_set_8Qt3DCore16QuickNodeFactory4Type1t',
          self._valueOf(value),
      )

    @resolved.SET
    def _setResolved(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DCore::QuickNodeFactory::Type::resolved'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('resolved', value, bool)
      #  writes the data member bool
      #      Qt3DCore::QuickNodeFactory::Type::resolved
      self.uglySide.call(
          'ritual_set_8Qt3DCore16QuickNodeFactory4Type8resolved', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Type:
      """
      Gives a new Qt3DCore::QuickNodeFactory::Type made by Qt's copy
      constructor: a C++ Qt3DCore::QuickNodeFactory::Type of its own, which
      Python owns, holding what this one holds.
      """
      return QuickNodeFactory.Type(self)

    def __deepcopy__(self, memo: dict) -> Type:
      """As '__copy__': C++ copies a Qt3DCore::QuickNodeFactory::Type whole."""
      return QuickNodeFactory.Type(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DCore::QuickNodeFactory::Type::Type()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-quicknodefactory-type.html#Type
      """
      #  Qt3DCore::QuickNodeFactory::Type::Type()
      self._noteCreation(QuickNodeFactory.Type, lambda: Rituals.callFrom(
          'Qt3DQuick', 'ritual_ZN8Qt3DCore16QuickNodeFactory4TypeC1Ev',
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
      'Qt3DCore::QuickNodeFactory::Type::Type(const char *quickName, int
      major, int minor)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-quicknodefactory-type.html#Type

      Parameters
      ----------

      quickName : Optional[str]
        Passed on as the bytes of the text. None is passed on as no text.

      major : int
        Passed on as it is.

      minor : int
        Passed on as it is.
      """
      #  Qt3DCore::QuickNodeFactory::Type::Type(const char *quickName, int
      #      major, int minor)
      self._noteCreation(QuickNodeFactory.Type, lambda: Rituals.callFrom(
          'Qt3DQuick', 'ritual_ZN8Qt3DCore16QuickNodeFactory4TypeC1EPKcii',
          self._bytesOf(quickName), major, minor,
      ))

    @overload(THIS)
    def __init__(self, other: QuickNodeFactory.Type) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DCore::QuickNodeFactory::Type::Type(const
      Qt3DCore::QuickNodeFactory::Type &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-quicknodefactory-type.html#Type

      Parameters
      ----------

      other : QuickNodeFactory.Type
        Passed on as a value: Qt reads the C++
        Qt3DCore::QuickNodeFactory::Type, which stays Python's own.
      """
      #  Qt3DCore::QuickNodeFactory::Type::Type(const
      #      Qt3DCore::QuickNodeFactory::Type &other)
      self._noteCreation(QuickNodeFactory.Type, lambda: Rituals.callFrom(
          'Qt3DQuick', 'ritual_ZN8Qt3DCore16QuickNodeFactory4TypeC1ERKS1_',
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
  __qt_class__ = 'Qt3DCore::QuickNodeFactory'

  #  Qt's '~Qt3DCore::QuickNodeFactory()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DCore::QuickNodeFactory behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore16QuickNodeFactoryD1Ev'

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

  def __copy__(self) -> QuickNodeFactory:
    """
    Gives a new Qt3DCore::QuickNodeFactory made by Qt's copy constructor: a
    C++ Qt3DCore::QuickNodeFactory of its own, which Python owns, holding
    what this one holds.
    """
    return QuickNodeFactory(self)

  def __deepcopy__(self, memo: dict) -> QuickNodeFactory:
    """As '__copy__': C++ copies a Qt3DCore::QuickNodeFactory whole."""
    return QuickNodeFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QuickNodeFactory::QuickNodeFactory()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quicknodefactory.html#QuickNodeFactory
    """
    #  Qt3DCore::QuickNodeFactory::QuickNodeFactory()
    self._noteCreation(QuickNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuick', 'ritual_ZN8Qt3DCore16QuickNodeFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QuickNodeFactory) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QuickNodeFactory::QuickNodeFactory(const
    Qt3DCore::QuickNodeFactory &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quicknodefactory.html#QuickNodeFactory

    Parameters
    ----------

    other : QuickNodeFactory
      Passed on as a value: Qt reads the C++ Qt3DCore::QuickNodeFactory,
      which stays Python's own.
    """
    #  Qt3DCore::QuickNodeFactory::QuickNodeFactory(const
    #      Qt3DCore::QuickNodeFactory &other)
    self._noteCreation(QuickNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuick', 'ritual_ZN8Qt3DCore16QuickNodeFactoryC1ERKS0_',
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
    Calls Qt's 'QNode *Qt3DCore::QuickNodeFactory::createNode(const char
    *type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quicknodefactory.html#createNode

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
    #  QNode *Qt3DCore::QuickNodeFactory::createNode(const char *type)
    ritual = 'ritual_ZN8Qt3DCore16QuickNodeFactory10createNodeEPKc'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore16QuickNodeFactory10createNodeEPKc'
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
    Calls Qt's 'void Qt3DCore::QuickNodeFactory::registerType(const char
    *className, const char *quickName, int major, int minor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quicknodefactory.html#registerType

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
    #  void Qt3DCore::QuickNodeFactory::registerType(const char *className,
    #      const char *quickName, int major, int minor)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore16QuickNodeFactory12registerTypeEPKcS2_ii',
        self._bytesOf(className), self._bytesOf(quickName), major, minor,
    )

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QuickNodeFactory *Qt3DCore::QuickNodeFactory::instance()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'quick_node_factory';
    did you mean 'QuickNodeFactory'?.
    """
    raise NotImplementedError(
        "'Qt3DCore.QuickNodeFactory.instance' has no cute function yet. "
        "Qt's 'QuickNodeFactory *Qt3DCore::QuickNodeFactory::instance()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'quick_node_factory'; did you mean 'QuickNodeFactory'?.")
