"""
QtFontStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtFontStyle to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QtFontSize

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtFontStyle(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtFontStyle: a plain Python object standing in front
  of one C++ QtFontStyle.

  C++ hands a QtFontStyle around as a copy, so every C++ QtFontStyle behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtFontStyle that has a ritual and that Python can
  call so far, 1 name in all: 'pixelSize'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QtFontStyle that Python can
  read are attributes, 7 in all: 'key', 'bitmapScalable', 'smoothScalable',
  'count', 'pixelSizes', 'styleName', 'antialiased'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtFontStyle::~QtFontStyle()': the destructor: Python removes its
    C++ QtFontStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QtFontStyle is created at the first use, not by
    'QtFontStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtFontStyle back gives a copy the ritual made for
    Python, in a new cute QtFontStyle.
  """

  #  The classes Qt writes inside QtFontStyle, each a class in here as in
  #  C++.

  class Key(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtFontStyle::Key: a plain Python object standing in
    front of one C++ QtFontStyle::Key.

    C++ hands a QtFontStyle::Key around as a copy, so every C++
    QtFontStyle::Key behind a cute one is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QtFontStyle::Key that has a ritual and that Python
    can call so far, 2 names in all: '__eq__', '__ne__'. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QtFontStyle::Key that Python can read are attributes, 3 in all: 'style',
    'weight', 'stretch'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtFontStyle::Key::~Key()': the destructor: Python removes its C++
      QtFontStyle::Key by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QtFontStyle::Key is created at the first use, not by
      'QtFontStyle::Key(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtFontStyle::Key back gives a copy the ritual made
      for Python, in a new cute QtFontStyle::Key.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtFontStyle::Key'

    #  What C++ makes a QtFontStyle::Key of, unasked, where a
    #  QtFontStyle::Key is taken: the one argument of each constructor Qt
    #  does not declare 'explicit'. A call given one of these where a
    #  QtFontStyle::Key is taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('str',)

    #  Qt's '~QtFontStyle::Key()'. Naming it makes this a value class: Python
    #  owns every C++ QtFontStyle::Key behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN11QtFontStyle3KeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QtFontStyle::Key, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    style = Field()
    weight = Field()
    stretch = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @style.GET
    def _getStyle(self) -> int:
      """
      Reads Qt's data member 'uint QtFontStyle::Key::style'.
      """
      #  reads the data member uint QtFontStyle::Key::style
      return self.uglySide.call('ritual_get_11QtFontStyle3Key5style')

    @weight.GET
    def _getWeight(self) -> int:
      """
      Reads Qt's data member 'uint QtFontStyle::Key::weight'.
      """
      #  reads the data member uint QtFontStyle::Key::weight
      return self.uglySide.call('ritual_get_11QtFontStyle3Key6weight')

    @stretch.GET
    def _getStretch(self) -> int:
      """
      Reads Qt's data member 'int QtFontStyle::Key::stretch'.
      """
      #  reads the data member int QtFontStyle::Key::stretch
      return self.uglySide.call('ritual_get_11QtFontStyle3Key7stretch')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @style.SET
    def _setStyle(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QtFontStyle::Key::style'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('style', value, int)
      #  writes the data member uint QtFontStyle::Key::style
      self.uglySide.call('ritual_set_11QtFontStyle3Key5style', value)

    @weight.SET
    def _setWeight(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QtFontStyle::Key::weight'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('weight', value, int)
      #  writes the data member uint QtFontStyle::Key::weight
      self.uglySide.call('ritual_set_11QtFontStyle3Key6weight', value)

    @stretch.SET
    def _setStretch(self, value: int) -> None:
      """
      Writes Qt's data member 'int QtFontStyle::Key::stretch'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stretch', value, int)
      #  writes the data member int QtFontStyle::Key::stretch
      self.uglySide.call('ritual_set_11QtFontStyle3Key7stretch', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Key:
      """
      Gives a new QtFontStyle::Key made by Qt's copy constructor: a C++
      QtFontStyle::Key of its own, which Python owns, holding what this one
      holds.
      """
      return QtFontStyle.Key(self)

    def __deepcopy__(self, memo: dict) -> Key:
      """As '__copy__': C++ copies a QtFontStyle::Key whole."""
      return QtFontStyle.Key(self)

    @overload(THIS)
    def __eq__(self, other: QtFontStyle.Key) -> bool:
      """
      Calls Qt's 'bool QtFontStyle::Key::operator==(const Key &other) const'.

      Qt's own words: https://doc.qt.io/qt-6/qtfontstyle-key.html#operator==

      Parameters
      ----------

      other : QtFontStyle.Key
        Passed on as a value: Qt reads the C++ QtFontStyle::Key, which stays
        Python's own.
      """
      #  bool QtFontStyle::Key::operator==(const Key &other) const
      return self.uglySide.call(
          'ritual_ZNK11QtFontStyle3KeyeqERKS0_', self._valueOf(other),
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
    def __ne__(self, other: QtFontStyle.Key) -> bool:
      """
      Calls Qt's 'bool QtFontStyle::Key::operator!=(const Key &other) const'.

      Qt's own words: https://doc.qt.io/qt-6/qtfontstyle-key.html#operator!=

      Parameters
      ----------

      other : QtFontStyle.Key
        Passed on as a value: Qt reads the C++ QtFontStyle::Key, which stays
        Python's own.
      """
      #  bool QtFontStyle::Key::operator!=(const Key &other) const
      return self.uglySide.call(
          'ritual_ZNK11QtFontStyle3KeyneERKS0_', self._valueOf(other),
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

    @overload(str)
    def __init__(self, styleString: str) -> None:
      """
      Notes what was given, for Qt's 'QtFontStyle::Key::Key(const QString
      &styleString)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtfontstyle-key.html#Key

      Parameters
      ----------

      styleString : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QtFontStyle::Key::Key(const QString &styleString)
      self._noteCreation(QtFontStyle.Key, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QtFontStyle3KeyC1ERK7QString', styleString,
      ))

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QtFontStyle::Key::Key()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtfontstyle-key.html#Key
      """
      #  QtFontStyle::Key::Key()
      self._noteCreation(QtFontStyle.Key, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QtFontStyle3KeyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, o: QtFontStyle.Key) -> None:
      """
      Notes what was given, for Qt's 'QtFontStyle::Key::Key(const Key &o)',
      which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtfontstyle-key.html#Key

      Parameters
      ----------

      o : QtFontStyle.Key
        Passed on as a value: Qt reads the C++ QtFontStyle::Key, which stays
        Python's own.
      """
      #  QtFontStyle::Key::Key(const Key &o)
      self._noteCreation(QtFontStyle.Key, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QtFontStyle3KeyC1ERKS0_', self._valueOf(o),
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
  __qt_class__ = 'QtFontStyle'

  #  What C++ makes a QtFontStyle of, unasked, where a QtFontStyle is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QtFontStyle is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QtFontStyle.Key',)

  #  Qt's '~QtFontStyle()'. Naming it makes this a value class: Python owns
  #  every C++ QtFontStyle behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QtFontStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtFontStyle, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  key = Field()
  bitmapScalable = Field()
  smoothScalable = Field()
  count = Field()
  pixelSizes = Field()
  styleName = Field()
  antialiased = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @key.GET
  def _getKey(self) -> Key:
    """
    Reads Qt's data member 'QtFontStyle::Key QtFontStyle::key' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QtFontStyle. It keeps this object alive while it is held.
    """
    #  reads the data member Key QtFontStyle::key
    address = self.uglySide.call('ritual_get_11QtFontStyle3key')
    return QtFontStyle.Key._cuteInside(address, self)

  @bitmapScalable.GET
  def _getBitmapScalable(self) -> bool:
    """
    Reads Qt's data member 'bool QtFontStyle::bitmapScalable'.
    """
    #  reads the data member bool QtFontStyle::bitmapScalable
    return self.uglySide.call('ritual_get_11QtFontStyle14bitmapScalable')

  @smoothScalable.GET
  def _getSmoothScalable(self) -> bool:
    """
    Reads Qt's data member 'bool QtFontStyle::smoothScalable'.
    """
    #  reads the data member bool QtFontStyle::smoothScalable
    return self.uglySide.call('ritual_get_11QtFontStyle14smoothScalable')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QtFontStyle::count'.
    """
    #  reads the data member int QtFontStyle::count
    return self.uglySide.call('ritual_get_11QtFontStyle5count')

  @pixelSizes.GET
  def _getPixelSizes(self) -> Optional[QtFontSize]:
    """
    Reads Qt's data member 'QtFontSize * QtFontStyle::pixelSizes'.
    """
    #  reads the data member QtFontSize * QtFontStyle::pixelSizes
    address = self.uglySide.call('ritual_get_11QtFontStyle10pixelSizes')
    from . import QtFontSize
    return QtFontSize._cuteAt(address)

  @styleName.GET
  def _getStyleName(self) -> str:
    """
    Reads Qt's data member 'QString QtFontStyle::styleName'.
    """
    #  reads the data member QString QtFontStyle::styleName
    return self.uglySide.call('ritual_get_11QtFontStyle9styleName')

  @antialiased.GET
  def _getAntialiased(self) -> bool:
    """
    Reads Qt's data member 'bool QtFontStyle::antialiased'.
    """
    #  reads the data member bool QtFontStyle::antialiased
    return self.uglySide.call('ritual_get_11QtFontStyle11antialiased')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @key.SET
  def _setKey(self, value: Key) -> None:
    """
    Writes Qt's data member 'QtFontStyle::Key QtFontStyle::key'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtFontStyle.Key):
      raise TypeException('key', value, QtFontStyle.Key)
    #  writes the data member Key QtFontStyle::key
    self.uglySide.call('ritual_set_11QtFontStyle3key', self._valueOf(value))

  @bitmapScalable.SET
  def _setBitmapScalable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtFontStyle::bitmapScalable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bitmapScalable', value, bool)
    #  writes the data member bool QtFontStyle::bitmapScalable
    self.uglySide.call('ritual_set_11QtFontStyle14bitmapScalable', value)

  @smoothScalable.SET
  def _setSmoothScalable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtFontStyle::smoothScalable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('smoothScalable', value, bool)
    #  writes the data member bool QtFontStyle::smoothScalable
    self.uglySide.call('ritual_set_11QtFontStyle14smoothScalable', value)

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtFontStyle::count'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QtFontStyle::count
    self.uglySide.call('ritual_set_11QtFontStyle5count', value)

  @pixelSizes.SET
  def _setPixelSizes(self, value: QtFontSize) -> None:
    """
    Writes Qt's data member 'QtFontSize * QtFontStyle::pixelSizes'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QtFontSize
    if not isinstance(value, (QtFontSize, NoneType)):
      raise TypeException('pixelSizes', value, QtFontSize, NoneType)
    #  writes the data member QtFontSize * QtFontStyle::pixelSizes
    self.uglySide.call(
        'ritual_set_11QtFontStyle10pixelSizes', self._addressOf(value),
    )

  @styleName.SET
  def _setStyleName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QtFontStyle::styleName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('styleName', value, str)
    #  writes the data member QString QtFontStyle::styleName
    self.uglySide.call('ritual_set_11QtFontStyle9styleName', value)

  @antialiased.SET
  def _setAntialiased(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtFontStyle::antialiased'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('antialiased', value, bool)
    #  writes the data member bool QtFontStyle::antialiased
    self.uglySide.call('ritual_set_11QtFontStyle11antialiased', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtFontStyle:
    """
    Gives a new QtFontStyle made by Qt's copy constructor: a C++ QtFontStyle
    of its own, which Python owns, holding what this one holds.
    """
    return QtFontStyle(self)

  def __deepcopy__(self, memo: dict) -> QtFontStyle:
    """As '__copy__': C++ copies a QtFontStyle whole."""
    return QtFontStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Key)
  def __init__(self, k: Key) -> None:
    """
    Notes what was given, for Qt's 'QtFontStyle::QtFontStyle(const Key &k)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontstyle.html#QtFontStyle

    Parameters
    ----------

    k : Key
      Passed on as a value: Qt reads the C++ QtFontStyle::Key, which stays
      Python's own.
    """
    #  QtFontStyle::QtFontStyle(const Key &k)
    self._noteCreation(QtFontStyle, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QtFontStyleC1ERKNS_3KeyE', self._valueOf(k),
    ))

  @overload(THIS)
  def __init__(self, other: QtFontStyle) -> None:
    """
    Notes what was given, for Qt's 'QtFontStyle::QtFontStyle(const
    QtFontStyle &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontstyle.html#QtFontStyle

    Parameters
    ----------

    other : QtFontStyle
      Passed on as a value: Qt reads the C++ QtFontStyle, which stays
      Python's own.
    """
    #  QtFontStyle::QtFontStyle(const QtFontStyle &other)
    self._noteCreation(QtFontStyle, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QtFontStyleC1ERKS_', self._valueOf(other),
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

  @overload(int)
  @overload(int, bool)
  def pixelSize(self, size: int, add: bool = False) -> Optional[QtFontSize]:
    """
    Calls Qt's 'QtFontSize *QtFontStyle::pixelSize(unsigned short size, bool
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qtfontstyle.html#pixelSize

    Parameters
    ----------

    size : int
      Passed on as it is.

    add : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QtFontSize]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtFontSize *QtFontStyle::pixelSize(unsigned short size, bool a1)
    address = self.uglySide.call(
        'ritual_ZN11QtFontStyle9pixelSizeEtb', size, add,
    )
    from . import QtFontSize
    return QtFontSize._cuteAt(address)
