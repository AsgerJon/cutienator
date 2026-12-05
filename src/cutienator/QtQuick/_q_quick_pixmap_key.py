"""
QQuickPixmapKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpixmapcache_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickPixmapKey to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPixmapKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickPixmapKey: a plain Python object standing in
  front of one C++ QQuickPixmapKey.

  C++ hands a QQuickPixmapKey around as a copy, so every C++ QQuickPixmapKey
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickPixmapKey yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQuickPixmapKey that Python
  can read are attributes, 5 in all: 'url', 'region', 'size', 'frame',
  'options'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickPixmapKey::~QQuickPixmapKey()': the destructor: Python
    removes its C++ QQuickPixmapKey by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickPixmapKey is created at the first use, not by
    'QQuickPixmapKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickPixmapKey back gives a copy the ritual made for
    Python, in a new cute QQuickPixmapKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPixmapKey'

  #  Qt's '~QQuickPixmapKey()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickPixmapKey behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QQuickPixmapKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPixmapKey, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  url = Field()
  region = Field()
  size = Field()
  frame = Field()
  options = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.GET
  def _getUrl(self) -> Optional[QUrl]:
    """
    Reads Qt's data member 'const QUrl * QQuickPixmapKey::url'.
    """
    #  reads the data member const QUrl * QQuickPixmapKey::url
    address = self.uglySide.call('ritual_get_15QQuickPixmapKey3url')
    from ..QtCore import QUrl
    return QUrl._cuteAt(address)

  @region.GET
  def _getRegion(self) -> Optional[QRect]:
    """
    Reads Qt's data member 'const QRect * QQuickPixmapKey::region'.
    """
    #  reads the data member const QRect * QQuickPixmapKey::region
    address = self.uglySide.call('ritual_get_15QQuickPixmapKey6region')
    from ..QtCore import QRect
    return QRect._cuteAt(address)

  @size.GET
  def _getSize(self) -> Optional[QSize]:
    """
    Reads Qt's data member 'const QSize * QQuickPixmapKey::size'.
    """
    #  reads the data member const QSize * QQuickPixmapKey::size
    address = self.uglySide.call('ritual_get_15QQuickPixmapKey4size')
    from ..QtCore import QSize
    return QSize._cuteAt(address)

  @frame.GET
  def _getFrame(self) -> int:
    """
    Reads Qt's data member 'int QQuickPixmapKey::frame'.
    """
    #  reads the data member int QQuickPixmapKey::frame
    return self.uglySide.call('ritual_get_15QQuickPixmapKey5frame')

  @options.GET
  def _getOptions(self) -> QQuickImageProviderOptions:
    """
    Reads Qt's data member 'QQuickImageProviderOptions
    QQuickPixmapKey::options' in place: what it gives stands for the member
    itself, and a change made through it changes this QQuickPixmapKey. It
    keeps this object alive while it is held.
    """
    #  reads the data member QQuickImageProviderOptions
    #      QQuickPixmapKey::options
    address = self.uglySide.call('ritual_get_15QQuickPixmapKey7options')
    from . import QQuickImageProviderOptions
    return QQuickImageProviderOptions._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'const QUrl * QQuickPixmapKey::url'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, (QUrl, NoneType)):
      raise TypeException('url', value, QUrl, NoneType)
    #  writes the data member const QUrl * QQuickPixmapKey::url
    self.uglySide.call(
        'ritual_set_15QQuickPixmapKey3url', self._addressOf(value),
    )

  @region.SET
  def _setRegion(self, value: QRect) -> None:
    """
    Writes Qt's data member 'const QRect * QQuickPixmapKey::region'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, (QRect, NoneType)):
      raise TypeException('region', value, QRect, NoneType)
    #  writes the data member const QRect * QQuickPixmapKey::region
    self.uglySide.call(
        'ritual_set_15QQuickPixmapKey6region', self._addressOf(value),
    )

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'const QSize * QQuickPixmapKey::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, (QSize, NoneType)):
      raise TypeException('size', value, QSize, NoneType)
    #  writes the data member const QSize * QQuickPixmapKey::size
    self.uglySide.call(
        'ritual_set_15QQuickPixmapKey4size', self._addressOf(value),
    )

  @frame.SET
  def _setFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPixmapKey::frame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frame', value, int)
    #  writes the data member int QQuickPixmapKey::frame
    self.uglySide.call('ritual_set_15QQuickPixmapKey5frame', value)

  @options.SET
  def _setOptions(self, value: QQuickImageProviderOptions) -> None:
    """
    Writes Qt's data member 'QQuickImageProviderOptions
    QQuickPixmapKey::options'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQuickImageProviderOptions
    if not isinstance(value, QQuickImageProviderOptions):
      raise TypeException('options', value, QQuickImageProviderOptions)
    #  writes the data member QQuickImageProviderOptions
    #      QQuickPixmapKey::options
    self.uglySide.call(
        'ritual_set_15QQuickPixmapKey7options', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickPixmapKey:
    """
    Gives a new QQuickPixmapKey made by Qt's copy constructor: a C++
    QQuickPixmapKey of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickPixmapKey(self)

  def __deepcopy__(self, memo: dict) -> QQuickPixmapKey:
    """As '__copy__': C++ copies a QQuickPixmapKey whole."""
    return QQuickPixmapKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickPixmapKey::QQuickPixmapKey()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpixmapkey.html#QQuickPixmapKey
    """
    #  QQuickPixmapKey::QQuickPixmapKey()
    self._noteCreation(QQuickPixmapKey, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QQuickPixmapKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickPixmapKey) -> None:
    """
    Notes what was given, for Qt's 'QQuickPixmapKey::QQuickPixmapKey(const
    QQuickPixmapKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpixmapkey.html#QQuickPixmapKey

    Parameters
    ----------

    other : QQuickPixmapKey
      Passed on as a value: Qt reads the C++ QQuickPixmapKey, which stays
      Python's own.
    """
    #  QQuickPixmapKey::QQuickPixmapKey(const QQuickPixmapKey &other)
    self._noteCreation(QQuickPixmapKey, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QQuickPixmapKeyC1ERKS_', self._valueOf(other),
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
