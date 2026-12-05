"""
QRhiReadbackDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from . import QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiReadbackDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiReadbackDescription: a plain Python object
  standing in front of one C++ QRhiReadbackDescription.

  C++ hands a QRhiReadbackDescription around as a copy, so every C++
  QRhiReadbackDescription behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiReadbackDescription that has a ritual and that
  Python can call so far, 8 names in all: 'texture', 'setTexture', 'layer',
  'setLayer', 'level', 'setLevel', 'rect', 'setRect'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QRhiReadbackDescription that Python can read are attributes, 4 in all:
  'm_texture', 'm_layer', 'm_level', 'm_rect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiReadbackDescription::~QRhiReadbackDescription()': the
    destructor: Python removes its C++ QRhiReadbackDescription by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QRhiReadbackDescription is created at the first use, not by
    'QRhiReadbackDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiReadbackDescription back gives a copy the ritual
    made for Python, in a new cute QRhiReadbackDescription.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiReadbackDescription'

  #  What C++ makes a QRhiReadbackDescription of, unasked, where a
  #  QRhiReadbackDescription is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QRhiReadbackDescription is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiTexture',)

  #  Qt's '~QRhiReadbackDescription()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiReadbackDescription behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QRhiReadbackDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiReadbackDescription, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_layer = Field()
  m_level = Field()
  m_rect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QRhiReadbackDescription::m_texture'.
    """
    #  reads the data member QRhiTexture * QRhiReadbackDescription::m_texture
    address = self.uglySide.call(
        'ritual_get_23QRhiReadbackDescription9m_texture',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int QRhiReadbackDescription::m_layer'.
    """
    #  reads the data member int QRhiReadbackDescription::m_layer
    return self.uglySide.call('ritual_get_23QRhiReadbackDescription7m_layer')

  @m_level.GET
  def _getM_level(self) -> int:
    """
    Reads Qt's data member 'int QRhiReadbackDescription::m_level'.
    """
    #  reads the data member int QRhiReadbackDescription::m_level
    return self.uglySide.call('ritual_get_23QRhiReadbackDescription7m_level')

  @m_rect.GET
  def _getM_rect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QRhiReadbackDescription::m_rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRhiReadbackDescription. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRect QRhiReadbackDescription::m_rect
    address = self.uglySide.call(
        'ritual_get_23QRhiReadbackDescription6m_rect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QRhiReadbackDescription::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html#texture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QRhiReadbackDescription::texture() const
    address = self.uglySide.call(
        'ritual_ZNK23QRhiReadbackDescription7textureEv',
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def layer(self) -> int:
    """
    Calls Qt's 'int QRhiReadbackDescription::layer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhireadbackdescription.html#layer
    """
    #  int QRhiReadbackDescription::layer() const
    return self.uglySide.call('ritual_ZNK23QRhiReadbackDescription5layerEv')

  def level(self) -> int:
    """
    Calls Qt's 'int QRhiReadbackDescription::level() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhireadbackdescription.html#level
    """
    #  int QRhiReadbackDescription::level() const
    return self.uglySide.call('ritual_ZNK23QRhiReadbackDescription5levelEv')

  def rect(self) -> QRect:
    """
    Calls Qt's 'QRect QRhiReadbackDescription::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhireadbackdescription.html#rect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QRhiReadbackDescription::rect() const
    address = self.uglySide.call(
        'ritual_ZNK23QRhiReadbackDescription4rectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QRhiReadbackDescription::m_texture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QRhiReadbackDescription::m_texture
    self.uglySide.call(
        'ritual_set_23QRhiReadbackDescription9m_texture',
        self._addressOf(value),
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiReadbackDescription::m_layer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int QRhiReadbackDescription::m_layer
    self.uglySide.call('ritual_set_23QRhiReadbackDescription7m_layer', value)

  @m_level.SET
  def _setM_level(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiReadbackDescription::m_level'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_level', value, int)
    #  writes the data member int QRhiReadbackDescription::m_level
    self.uglySide.call('ritual_set_23QRhiReadbackDescription7m_level', value)

  @m_rect.SET
  def _setM_rect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QRhiReadbackDescription::m_rect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_rect', value, QRect)
    #  writes the data member QRect QRhiReadbackDescription::m_rect
    self.uglySide.call(
        'ritual_set_23QRhiReadbackDescription6m_rect', self._valueOf(value),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setTexture(self, tex: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QRhiReadbackDescription::setTexture(QRhiTexture *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html#setTexture

    Parameters
    ----------

    tex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiReadbackDescription::setTexture(QRhiTexture *tex)
    self.uglySide.call(
        'ritual_ZN23QRhiReadbackDescription10setTextureEP11QRhiTexture',
        self._addressOf(tex),
    )

  @overload(int)
  def setLayer(self, layer: int) -> None:
    """
    Calls Qt's 'void QRhiReadbackDescription::setLayer(int layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html#setLayer

    Parameters
    ----------

    layer : int
      Passed on as it is.
    """
    #  void QRhiReadbackDescription::setLayer(int layer)
    self.uglySide.call(
        'ritual_ZN23QRhiReadbackDescription8setLayerEi', layer,
    )

  @overload(int)
  def setLevel(self, level: int) -> None:
    """
    Calls Qt's 'void QRhiReadbackDescription::setLevel(int level)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html#setLevel

    Parameters
    ----------

    level : int
      Passed on as it is.
    """
    #  void QRhiReadbackDescription::setLevel(int level)
    self.uglySide.call(
        'ritual_ZN23QRhiReadbackDescription8setLevelEi', level,
    )

  @overload(QRect)
  def setRect(self, rectangle: QRect) -> None:
    """
    Calls Qt's 'void QRhiReadbackDescription::setRect(const QRect
    &rectangle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html#setRect

    Parameters
    ----------

    rectangle : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QRhiReadbackDescription::setRect(const QRect &rectangle)
    self.uglySide.call(
        'ritual_ZN23QRhiReadbackDescription7setRectERK5QRect',
        self._valueOf(rectangle),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiReadbackDescription:
    """
    Gives a new QRhiReadbackDescription made by Qt's copy constructor: a C++
    QRhiReadbackDescription of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiReadbackDescription(self)

  def __deepcopy__(self, memo: dict) -> QRhiReadbackDescription:
    """As '__copy__': C++ copies a QRhiReadbackDescription whole."""
    return QRhiReadbackDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackDescription::QRhiReadbackDescription()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html
    """
    #  QRhiReadbackDescription::QRhiReadbackDescription()
    self._noteCreation(QRhiReadbackDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiReadbackDescriptionC1Ev',
    ))

  @overload(QRhiTexture)
  @overload(NoneType)
  def __init__(self, texture: Optional[QRhiTexture]) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackDescription::QRhiReadbackDescription(QRhiTexture *texture)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiReadbackDescription::QRhiReadbackDescription(QRhiTexture *texture)
    self._noteCreation(QRhiReadbackDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiReadbackDescriptionC1EP11QRhiTexture',
        self._addressOf(texture),
    ))

  @overload(THIS)
  def __init__(self, other: QRhiReadbackDescription) -> None:
    """
    Notes what was given, for Qt's
    'QRhiReadbackDescription::QRhiReadbackDescription(const
    QRhiReadbackDescription &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhireadbackdescription.html

    Parameters
    ----------

    other : QRhiReadbackDescription
      Passed on as a value: Qt reads the C++ QRhiReadbackDescription, which
      stays Python's own.
    """
    #  QRhiReadbackDescription::QRhiReadbackDescription(const
    #      QRhiReadbackDescription &other)
    self._noteCreation(QRhiReadbackDescription, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QRhiReadbackDescriptionC1ERKS_',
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
