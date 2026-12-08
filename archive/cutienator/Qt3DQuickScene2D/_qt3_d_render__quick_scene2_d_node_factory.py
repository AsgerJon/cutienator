"""
Qt3DRender::QuickScene2DNodeFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qt3dquickscene2dnodefactory_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::QuickScene2DNodeFactory to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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


class QuickScene2DNodeFactory(Qt3DCore.QAbstractNodeFactory):
  """
  The cute side of Qt's Qt3DRender::QuickScene2DNodeFactory: a plain Python
  object standing in front of one C++ Qt3DRender::QuickScene2DNodeFactory.

  It is built on the cute 'Qt3DCore::QAbstractNodeFactory', as Qt's
  Qt3DRender::QuickScene2DNodeFactory is built on Qt's
  Qt3DCore::QAbstractNodeFactory, and has everything that class has.

  C++ hands a Qt3DRender::QuickScene2DNodeFactory around as a copy, so every
  C++ Qt3DRender::QuickScene2DNodeFactory behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QuickScene2DNodeFactory that has a
  ritual and that Python can call so far, 2 names in all: 'createNode',
  'registerType'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QuickScene2DNodeFactory::~QuickScene2DNodeFactory()':
    the destructor: Python removes its C++
    Qt3DRender::QuickScene2DNodeFactory by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ Qt3DRender::QuickScene2DNodeFactory is created at the first use,
    not by 'Qt3DRender::QuickScene2DNodeFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QuickScene2DNodeFactory back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::QuickScene2DNodeFactory.
  - Each name of Qt's Qt3DRender::QuickScene2DNodeFactory that has no cute
    function yet, 'instance', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DRender::QuickScene2DNodeFactory, each a
  #  class in here as in C++.

  class Type(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::QuickScene2DNodeFactory::Type: a plain
    Python object standing in front of one C++
    Qt3DRender::QuickScene2DNodeFactory::Type.

    C++ hands a Qt3DRender::QuickScene2DNodeFactory::Type around as a copy,
    so every C++ Qt3DRender::QuickScene2DNodeFactory::Type behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::QuickScene2DNodeFactory::Type yet. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    Qt3DRender::QuickScene2DNodeFactory::Type that Python can read are
    attributes, 3 in all: 'quickName', 't', 'resolved'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::QuickScene2DNodeFactory::Type::~Type()': the
      destructor: Python removes its C++
      Qt3DRender::QuickScene2DNodeFactory::Type by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ Qt3DRender::QuickScene2DNodeFactory::Type is created at the
      first use, not by 'Qt3DRender::QuickScene2DNodeFactory::Type(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::QuickScene2DNodeFactory::Type back
      gives a copy the ritual made for Python, in a new cute
      Qt3DRender::QuickScene2DNodeFactory::Type.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::QuickScene2DNodeFactory::Type'

    #  Qt's '~Qt3DRender::QuickScene2DNodeFactory::Type()'. Naming it makes
    #  this a value class: Python owns every C++
    #  Qt3DRender::QuickScene2DNodeFactory::Type behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender23QuickScene2DNodeFactory4TypeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::QuickScene2DNodeFactory::Type,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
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
      Qt3DRender::QuickScene2DNodeFactory::Type::quickName' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::QuickScene2DNodeFactory::Type. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      Qt3DRender::QuickScene2DNodeFactory::Type::quickName
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender23QuickScene2DNodeFactory4Type9quickName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @t.GET
    def _getT(self) -> QQmlType:
      """
      Reads Qt's data member 'QQmlType
      Qt3DRender::QuickScene2DNodeFactory::Type::t' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DRender::QuickScene2DNodeFactory::Type. It keeps this object alive
      while it is held.
      """
      #  reads the data member QQmlType
      #      Qt3DRender::QuickScene2DNodeFactory::Type::t
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender23QuickScene2DNodeFactory4Type1t',
      )
      from ..QtQml import QQmlType
      return QQmlType._cuteInside(address, self)

    @resolved.GET
    def _getResolved(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DRender::QuickScene2DNodeFactory::Type::resolved'.
      """
      #  reads the data member bool
      #      Qt3DRender::QuickScene2DNodeFactory::Type::resolved
      return self.uglySide.call(
          'ritual_get_10Qt3DRender23QuickScene2DNodeFactory4Type8resolved',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @quickName.SET
    def _setQuickName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      Qt3DRender::QuickScene2DNodeFactory::Type::quickName'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('quickName', value, QByteArray)
      #  writes the data member QByteArray
      #      Qt3DRender::QuickScene2DNodeFactory::Type::quickName
      self.uglySide.call(
          'ritual_set_10Qt3DRender23QuickScene2DNodeFactory4Type9quickName',
          self._valueOf(value),
      )

    @t.SET
    def _setT(self, value: QQmlType) -> None:
      """
      Writes Qt's data member 'QQmlType
      Qt3DRender::QuickScene2DNodeFactory::Type::t'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtQml import QQmlType
      if not isinstance(value, QQmlType):
        raise TypeException('t', value, QQmlType)
      #  writes the data member QQmlType
      #      Qt3DRender::QuickScene2DNodeFactory::Type::t
      self.uglySide.call(
          'ritual_set_10Qt3DRender23QuickScene2DNodeFactory4Type1t',
          self._valueOf(value),
      )

    @resolved.SET
    def _setResolved(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DRender::QuickScene2DNodeFactory::Type::resolved'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('resolved', value, bool)
      #  writes the data member bool
      #      Qt3DRender::QuickScene2DNodeFactory::Type::resolved
      self.uglySide.call(
          'ritual_set_10Qt3DRender23QuickScene2DNodeFactory4Type8resolved',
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
      Gives a new Qt3DRender::QuickScene2DNodeFactory::Type made by Qt's copy
      constructor: a C++ Qt3DRender::QuickScene2DNodeFactory::Type of its
      own, which Python owns, holding what this one holds.
      """
      return QuickScene2DNodeFactory.Type(self)

    def __deepcopy__(self, memo: dict) -> Type:
      """As '__copy__': C++ copies a Qt3DRender::QuickScene2DNodeFactory::Type whole."""
      return QuickScene2DNodeFactory.Type(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::QuickScene2DNodeFactory::Type::Type()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-quickscene2dnodefactory-type.html
      """
      #  Qt3DRender::QuickScene2DNodeFactory::Type::Type()
      self._noteCreation(
          QuickScene2DNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickScene2D',
              'ritual_ZN10Qt3DRender23QuickScene2DNodeFactory4TypeC1Ev',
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
      'Qt3DRender::QuickScene2DNodeFactory::Type::Type(const char *quickName,
      int major, int minor)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-quickscene2dnodefactory-type.html

      Parameters
      ----------

      quickName : Optional[str]
        Passed on as the bytes of the text. None is passed on as no text.

      major : int
        Passed on as it is.

      minor : int
        Passed on as it is.
      """
      #  Qt3DRender::QuickScene2DNodeFactory::Type::Type(const char
      #      *quickName, int major, int minor)
      self._noteCreation(
          QuickScene2DNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickScene2D',
              'ritual_ZN10Qt3DRender23QuickScene2DNodeFactory4TypeC1EPKcii',
              self._bytesOf(quickName), major, minor,
          ))

    @overload(THIS)
    def __init__(self, other: QuickScene2DNodeFactory.Type) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::QuickScene2DNodeFactory::Type::Type(const
      Qt3DRender::QuickScene2DNodeFactory::Type &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-quickscene2dnodefactory-type.html

      Parameters
      ----------

      other : QuickScene2DNodeFactory.Type
        Passed on as a value: Qt reads the C++
        Qt3DRender::QuickScene2DNodeFactory::Type, which stays Python's own.
      """
      #  Qt3DRender::QuickScene2DNodeFactory::Type::Type(const
      #      Qt3DRender::QuickScene2DNodeFactory::Type &other)
      self._noteCreation(
          QuickScene2DNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickScene2D',
              'ritual_ZN10Qt3DRender23QuickScene2DNodeFactory4TypeC1ERKS1_',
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
  __qt_class__ = 'Qt3DRender::QuickScene2DNodeFactory'

  #  Qt's '~Qt3DRender::QuickScene2DNodeFactory()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QuickScene2DNodeFactory
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender23QuickScene2DNodeFactoryD1Ev'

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

  def __copy__(self) -> QuickScene2DNodeFactory:
    """
    Gives a new Qt3DRender::QuickScene2DNodeFactory made by Qt's copy
    constructor: a C++ Qt3DRender::QuickScene2DNodeFactory of its own, which
    Python owns, holding what this one holds.
    """
    return QuickScene2DNodeFactory(self)

  def __deepcopy__(self, memo: dict) -> QuickScene2DNodeFactory:
    """As '__copy__': C++ copies a Qt3DRender::QuickScene2DNodeFactory whole."""
    return QuickScene2DNodeFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QuickScene2DNodeFactory::QuickScene2DNodeFactory()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quickscene2dnodefactory.html
    """
    #  Qt3DRender::QuickScene2DNodeFactory::QuickScene2DNodeFactory()
    self._noteCreation(QuickScene2DNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D',
        'ritual_ZN10Qt3DRender23QuickScene2DNodeFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QuickScene2DNodeFactory) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QuickScene2DNodeFactory::QuickScene2DNodeFactory(const
    Qt3DRender::QuickScene2DNodeFactory &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quickscene2dnodefactory.html

    Parameters
    ----------

    other : QuickScene2DNodeFactory
      Passed on as a value: Qt reads the C++
      Qt3DRender::QuickScene2DNodeFactory, which stays Python's own.
    """
    #  Qt3DRender::QuickScene2DNodeFactory::QuickScene2DNodeFactory(const
    #      Qt3DRender::QuickScene2DNodeFactory &other)
    self._noteCreation(QuickScene2DNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D',
        'ritual_ZN10Qt3DRender23QuickScene2DNodeFactoryC1ERKS0_',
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
    *Qt3DRender::QuickScene2DNodeFactory::createNode(const char *type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quickscene2dnodefactory.html#createNode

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
    #  Qt3DCore::QNode *Qt3DRender::QuickScene2DNodeFactory::createNode(const
    #      char *type)
    ritual = 'ritual_ZN10Qt3DRender23QuickScene2DNodeFactory10createNodeEPKc'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender23QuickScene2DNodeFactory10createNodeEP'
          'Kc')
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
    Calls Qt's 'void Qt3DRender::QuickScene2DNodeFactory::registerType(const
    char *className, const char *quickName, int major, int minor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quickscene2dnodefactory.html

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
    #  void Qt3DRender::QuickScene2DNodeFactory::registerType(const char
    #      *className, const char *quickName, int major, int minor)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender23QuickScene2DNodeFactory12registerTypeEPKcS2'
        '_ii',
        self._bytesOf(className), self._bytesOf(quickName), major, minor,
    )

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QuickScene2DNodeFactory
    *Qt3DRender::QuickScene2DNodeFactory::instance()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'quick_scene2d_node_factory'; did you
    mean 'QuickScene2DNodeFactory'?.
    """
    raise NotImplementedError(
        "'Qt3DRender.QuickScene2DNodeFactory.instance' has no cute function "
        "yet. Qt's 'QuickScene2DNodeFactory "
        "*Qt3DRender::QuickScene2DNodeFactory::instance()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'quick_scene2d_node_factory'; did you mean "
        "'QuickScene2DNodeFactory'?.")
