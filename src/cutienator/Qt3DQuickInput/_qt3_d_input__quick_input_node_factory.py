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

from ..cute import WAIT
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
    self._noteCreation(QuickInputNodeFactory, lambda: Rituals.call(
        'ritual_ZN9Qt3DInput21QuickInputNodeFactoryC1Ev',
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
    self._noteCreation(QuickInputNodeFactory, lambda: Rituals.call(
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
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput21QuickInputNodeFactory10createNodeEPKc',
        self._bytesOf(type),
    )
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
