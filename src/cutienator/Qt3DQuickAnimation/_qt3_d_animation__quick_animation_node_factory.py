"""
Qt3DAnimation::QuickAnimationNodeFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationnodefactory_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QuickAnimationNodeFactory to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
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


class QuickAnimationNodeFactory(Qt3DCore.QAbstractNodeFactory):
  """
  The cute side of Qt's Qt3DAnimation::QuickAnimationNodeFactory: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QuickAnimationNodeFactory.

  It is built on the cute 'Qt3DCore::QAbstractNodeFactory', as Qt's
  Qt3DAnimation::QuickAnimationNodeFactory is built on Qt's
  Qt3DCore::QAbstractNodeFactory, and has everything that class has.

  C++ hands a Qt3DAnimation::QuickAnimationNodeFactory around as a copy, so
  every C++ Qt3DAnimation::QuickAnimationNodeFactory behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QuickAnimationNodeFactory that has a
  ritual and that Python can call so far, 2 names in all: 'createNode',
  'registerType'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::QuickAnimationNodeFactory::~QuickAnimationNodeFactory()':
    the destructor: Python removes its C++
    Qt3DAnimation::QuickAnimationNodeFactory by it, and has no other use for
    it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QuickAnimationNodeFactory is created at the first
    use, not by 'Qt3DAnimation::QuickAnimationNodeFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QuickAnimationNodeFactory back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::QuickAnimationNodeFactory.
  - Each name of Qt's Qt3DAnimation::QuickAnimationNodeFactory that has no
    cute function yet, 'instance', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DAnimation::QuickAnimationNodeFactory,
  #  each a class in here as in C++.

  class Type(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::QuickAnimationNodeFactory::Type: a
    plain Python object standing in front of one C++
    Qt3DAnimation::QuickAnimationNodeFactory::Type.

    C++ hands a Qt3DAnimation::QuickAnimationNodeFactory::Type around as a
    copy, so every C++ Qt3DAnimation::QuickAnimationNodeFactory::Type behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DAnimation::QuickAnimationNodeFactory::Type yet.
    It can be made from Python, in 3 ways; see '__init__'. The data members
    of Qt's Qt3DAnimation::QuickAnimationNodeFactory::Type that Python can
    read are attributes, 3 in all: 'quickName', 't', 'resolved'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DAnimation::QuickAnimationNodeFactory::Type::~Type()': the
      destructor: Python removes its C++
      Qt3DAnimation::QuickAnimationNodeFactory::Type by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DAnimation::QuickAnimationNodeFactory::Type is created at
      the first use, not by
      'Qt3DAnimation::QuickAnimationNodeFactory::Type(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DAnimation::QuickAnimationNodeFactory::Type back
      gives a copy the ritual made for Python, in a new cute
      Qt3DAnimation::QuickAnimationNodeFactory::Type.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DAnimation::QuickAnimationNodeFactory::Type'

    #  Qt's '~Qt3DAnimation::QuickAnimationNodeFactory::Type()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DAnimation::QuickAnimationNodeFactory::Type behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory4TypeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DAnimation::QuickAnimationNodeFactory::Type, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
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
      Qt3DAnimation::QuickAnimationNodeFactory::Type::quickName' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DAnimation::QuickAnimationNodeFactory::Type. It
      keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      Qt3DAnimation::QuickAnimationNodeFactory::Type::quickName
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation25QuickAnimationNodeFactory4Type9quick'
          'Name',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @t.GET
    def _getT(self) -> QQmlType:
      """
      Reads Qt's data member 'QQmlType
      Qt3DAnimation::QuickAnimationNodeFactory::Type::t' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DAnimation::QuickAnimationNodeFactory::Type. It keeps
      this object alive while it is held.
      """
      #  reads the data member QQmlType
      #      Qt3DAnimation::QuickAnimationNodeFactory::Type::t
      address = self.uglySide.call(
          'ritual_get_13Qt3DAnimation25QuickAnimationNodeFactory4Type1t',
      )
      from ..QtQml import QQmlType
      return QQmlType._cuteInside(address, self)

    @resolved.GET
    def _getResolved(self) -> bool:
      """
      Reads Qt's data member 'bool
      Qt3DAnimation::QuickAnimationNodeFactory::Type::resolved'.
      """
      #  reads the data member bool
      #      Qt3DAnimation::QuickAnimationNodeFactory::Type::resolved
      return self.uglySide.call(
          'ritual_get_13Qt3DAnimation25QuickAnimationNodeFactory4Type8resol'
          'ved',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @quickName.SET
    def _setQuickName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      Qt3DAnimation::QuickAnimationNodeFactory::Type::quickName'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('quickName', value, QByteArray)
      #  writes the data member QByteArray
      #      Qt3DAnimation::QuickAnimationNodeFactory::Type::quickName
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation25QuickAnimationNodeFactory4Type9quick'
          'Name',
          self._valueOf(value),
      )

    @t.SET
    def _setT(self, value: QQmlType) -> None:
      """
      Writes Qt's data member 'QQmlType
      Qt3DAnimation::QuickAnimationNodeFactory::Type::t'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtQml import QQmlType
      if not isinstance(value, QQmlType):
        raise TypeException('t', value, QQmlType)
      #  writes the data member QQmlType
      #      Qt3DAnimation::QuickAnimationNodeFactory::Type::t
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation25QuickAnimationNodeFactory4Type1t',
          self._valueOf(value),
      )

    @resolved.SET
    def _setResolved(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      Qt3DAnimation::QuickAnimationNodeFactory::Type::resolved'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('resolved', value, bool)
      #  writes the data member bool
      #      Qt3DAnimation::QuickAnimationNodeFactory::Type::resolved
      self.uglySide.call(
          'ritual_set_13Qt3DAnimation25QuickAnimationNodeFactory4Type8resol'
          'ved',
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
      Gives a new Qt3DAnimation::QuickAnimationNodeFactory::Type made by Qt's
      copy constructor: a C++ Qt3DAnimation::QuickAnimationNodeFactory::Type
      of its own, which Python owns, holding what this one holds.
      """
      return QuickAnimationNodeFactory.Type(self)

    def __deepcopy__(self, memo: dict) -> Type:
      """As '__copy__': C++ copies a Qt3DAnimation::QuickAnimationNodeFactory::Type whole."""
      return QuickAnimationNodeFactory.Type(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::QuickAnimationNodeFactory::Type::Type()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-quickanimationnodefactory-type.html
      """
      #  Qt3DAnimation::QuickAnimationNodeFactory::Type::Type()
      self._noteCreation(
          QuickAnimationNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickAnimation',
              'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory4TypeC1Ev',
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
      'Qt3DAnimation::QuickAnimationNodeFactory::Type::Type(const char
      *quickName, int major, int minor)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-quickanimationnodefactory-type.html

      Parameters
      ----------

      quickName : Optional[str]
        Passed on as the bytes of the text. None is passed on as no text.

      major : int
        Passed on as it is.

      minor : int
        Passed on as it is.
      """
      #  Qt3DAnimation::QuickAnimationNodeFactory::Type::Type(const char
      #      *quickName, int major, int minor)
      self._noteCreation(
          QuickAnimationNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickAnimation',
              'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory4TypeC1EP'
              'Kcii',
              self._bytesOf(quickName), major, minor,
          ))

    @overload(THIS)
    def __init__(self, other: QuickAnimationNodeFactory.Type) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DAnimation::QuickAnimationNodeFactory::Type::Type(const
      Qt3DAnimation::QuickAnimationNodeFactory::Type &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3danimation-quickanimationnodefactory-type.html

      Parameters
      ----------

      other : QuickAnimationNodeFactory.Type
        Passed on as a value: Qt reads the C++
        Qt3DAnimation::QuickAnimationNodeFactory::Type, which stays Python's
        own.
      """
      #  Qt3DAnimation::QuickAnimationNodeFactory::Type::Type(const
      #      Qt3DAnimation::QuickAnimationNodeFactory::Type &other)
      self._noteCreation(
          QuickAnimationNodeFactory.Type, lambda: Rituals.callFrom(
              'Qt3DQuickAnimation',
              'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory4TypeC1ER'
              'KS1_',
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
  __qt_class__ = 'Qt3DAnimation::QuickAnimationNodeFactory'

  #  Qt's '~Qt3DAnimation::QuickAnimationNodeFactory()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DAnimation::QuickAnimationNodeFactory behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactoryD1Ev')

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

  def __copy__(self) -> QuickAnimationNodeFactory:
    """
    Gives a new Qt3DAnimation::QuickAnimationNodeFactory made by Qt's copy
    constructor: a C++ Qt3DAnimation::QuickAnimationNodeFactory of its own,
    which Python owns, holding what this one holds.
    """
    return QuickAnimationNodeFactory(self)

  def __deepcopy__(self, memo: dict) -> QuickAnimationNodeFactory:
    """As '__copy__': C++ copies a Qt3DAnimation::QuickAnimationNodeFactory whole."""
    return QuickAnimationNodeFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QuickAnimationNodeFactory::QuickAnimationNodeFactory()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-quickanimationnodefactory.html
    """
    #  Qt3DAnimation::QuickAnimationNodeFactory::QuickAnimationNodeFactory()
    self._noteCreation(QuickAnimationNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation',
        'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QuickAnimationNodeFactory) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QuickAnimationNodeFactory::QuickAnimationNodeFactory(
    const Qt3DAnimation::QuickAnimationNodeFactory &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-quickanimationnodefactory.html

    Parameters
    ----------

    other : QuickAnimationNodeFactory
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QuickAnimationNodeFactory, which stays Python's own.
    """
    #  Qt3DAnimation::QuickAnimationNodeFactory::
    #      QuickAnimationNodeFactory(const
    #      Qt3DAnimation::QuickAnimationNodeFactory &other)
    self._noteCreation(QuickAnimationNodeFactory, lambda: Rituals.callFrom(
        'Qt3DQuickAnimation',
        'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactoryC1ERKS0_',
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
    *Qt3DAnimation::QuickAnimationNodeFactory::createNode(const char *type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-quickanimationnodefactory.html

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
    #  Qt3DCore::QNode
    #      *Qt3DAnimation::QuickAnimationNodeFactory::createNode(const char
    #      *type)
    ritual = (
        'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory10createNodeEPK'
        'c')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13Qt3DAnimation25QuickAnimationNodeFactory10createN'
          'odeEPKc')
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
    Calls Qt's 'void
    Qt3DAnimation::QuickAnimationNodeFactory::registerType(const char
    *className, const char *quickName, int major, int minor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-quickanimationnodefactory.html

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
    #  void Qt3DAnimation::QuickAnimationNodeFactory::registerType(const char
    #      *className, const char *quickName, int major, int minor)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory12registerTypeE'
        'PKcS2_ii',
        self._bytesOf(className), self._bytesOf(quickName), major, minor,
    )

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    Qt's 'QuickAnimationNodeFactory
    *Qt3DAnimation::QuickAnimationNodeFactory::instance()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'quick_animation_node_factory';
    did you mean 'QuickAnimationNodeFactory'?.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.QuickAnimationNodeFactory.instance' has no cute "
        "function yet. Qt's 'QuickAnimationNodeFactory "
        "*Qt3DAnimation::QuickAnimationNodeFactory::instance()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'quick_animation_node_factory'; did you mean "
        "'QuickAnimationNodeFactory'?.")
