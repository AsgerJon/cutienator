"""
QSGBasicInternalImageNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbasicinternalimagenode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGBasicInternalImageNode to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QSGInternalImageNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF, QSize
  from . import QSGGeometry, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']
  QSGGeometry = WAIT['QSGGeometry']
  QSGTexture = WAIT['QSGTexture']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGBasicInternalImageNode(QSGInternalImageNode):
  """
  The cute side of Qt's QSGBasicInternalImageNode: a plain Python object
  standing in front of one C++ QSGBasicInternalImageNode.

  It is built on the cute 'QSGInternalImageNode', as Qt's
  QSGBasicInternalImageNode is built on Qt's QSGInternalImageNode, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSGBasicInternalImageNode that has a ritual and that
  Python can call so far, 15 names in all: 'setTargetRect',
  'setInnerTargetRect', 'setInnerSourceRect', 'setSubSourceRect',
  'setTexture', 'setAntialiasing', 'setMirror', 'update', 'preprocess',
  'updateGeometry', 'updateMaterialAntialiasing', 'setMaterialTexture',
  'materialTexture', 'updateMaterialBlending', 'supportsWrap'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSGBasicInternalImageNode that Python can read are attributes, 11 in all:
  'm_targetRect', 'm_innerTargetRect', 'm_innerSourceRect',
  'm_subSourceRect', 'm_antialiasing', 'm_mirrorHorizontally',
  'm_mirrorVertically', 'm_dirtyGeometry', 'm_dynamicTexture',
  'm_dynamicTextureSize', 'm_dynamicTextureSubRect'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSGBasicInternalImageNode is created at the first use, not by
    'QSGBasicInternalImageNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGBasicInternalImageNode.
  - Qt's QSGBasicInternalImageNode has static functions beside functions of
    the object at 'updateGeometry'. Through an object, as in C++, a call only
    a static function takes is handed to it, through the class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, NoneType)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry, bool)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, NoneType, bool)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry, bool, bool)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, NoneType, bool, bool)
  @overload(
      QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry, bool, bool, bool,
  )
  @overload(
      QRectF, QRectF, QRectF, QRectF, QRectF, NoneType, bool, bool, bool,
  )
  def updateGeometry(
      targetRect: QRectF,
      innerTargetRect: QRectF,
      sourceRect: QRectF,
      innerSourceRect: QRectF,
      subSourceRect: QRectF,
      geometry: Optional[QSGGeometry],
      mirrorHorizontally: bool = False,
      mirrorVertically: bool = False,
      antialiasing: bool = False,
  ) -> Optional[QSGGeometry]:
    """
    Calls Qt's 'QSGGeometry *QSGBasicInternalImageNode::updateGeometry(const
    QRectF &targetRect, const QRectF &innerTargetRect, const QRectF
    &sourceRect, const QRectF &innerSourceRect, const QRectF &subSourceRect,
    QSGGeometry *geometry, bool mirrorHorizontally, bool mirrorVertically,
    bool antialiasing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#updateGeometry

    Parameters
    ----------

    targetRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    innerTargetRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    sourceRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    innerSourceRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    subSourceRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    geometry : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mirrorHorizontally : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    mirrorVertically : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    antialiasing : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QSGGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGGeometry *QSGBasicInternalImageNode::updateGeometry(const QRectF
    #      &targetRect, const QRectF &innerTargetRect, const QRectF
    #      &sourceRect, const QRectF &innerSourceRect, const QRectF
    #      &subSourceRect, QSGGeometry *geometry, bool mirrorHorizontally,
    #      bool mirrorVertically, bool antialiasing)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QSGBasicInternalImageNode14updateGeometryERK6QRectFS2_S'
        '2_S2_S2_P11QSGGeometrybbb',
        CuteMixin._valueOf(targetRect), CuteMixin._valueOf(innerTargetRect),
        CuteMixin._valueOf(sourceRect), CuteMixin._valueOf(innerSourceRect),
        CuteMixin._valueOf(subSourceRect), CuteMixin._addressOf(geometry),
        mirrorHorizontally, mirrorVertically, antialiasing,
    )
    from . import QSGGeometry
    return QSGGeometry._cuteAt(address)

  @overload()
  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#updateGeometry
    """
    #  void QSGBasicInternalImageNode::updateGeometry()
    self.uglySide.call(
        'ritual_ZN25QSGBasicInternalImageNode14updateGeometryEv',
    )

  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, NoneType)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry, bool)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, NoneType, bool)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry, bool, bool)
  @overload(QRectF, QRectF, QRectF, QRectF, QRectF, NoneType, bool, bool)
  @overload(
      QRectF, QRectF, QRectF, QRectF, QRectF, QSGGeometry, bool, bool, bool,
  )
  @overload(
      QRectF, QRectF, QRectF, QRectF, QRectF, NoneType, bool, bool, bool,
  )
  def updateGeometry(
      self,
      *args: object,
      **kwargs: object,
  ) -> Optional[QSGGeometry]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QSGBasicInternalImageNode.updateGeometry(...)', which calls Qt's 'static
    QSGGeometry *QSGBasicInternalImageNode::updateGeometry(const QRectF
    &targetRect, const QRectF &innerTargetRect, const QRectF &sourceRect,
    const QRectF &innerSourceRect, const QRectF &subSourceRect, QSGGeometry
    *geometry, bool mirrorHorizontally, bool mirrorVertically, bool
    antialiasing)'.
    """
    return QSGBasicInternalImageNode.updateGeometry(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBasicInternalImageNode'

  #  A C++ QSGBasicInternalImageNode Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGBasicInternalImageNode'

  #  The functions Qt calls itself that QSGBasicInternalImageNode is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'updateMaterialAntialiasing': (
          ('_ZN25QSGBasicInternalImageNode26updateMaterialAntialiasingEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setMaterialTexture': (
          ('_ZN25QSGBasicInternalImageNode18setMaterialTextureEP10QSGTextur'
           'e',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGTexture'),
           )),
      ),
      'materialTexture': (
          ('_ZNK25QSGBasicInternalImageNode15materialTextureEv',
           ('address', 'address', 'QtQuick:QSGTexture'),
           ()),
      ),
      'updateMaterialBlending': (
          ('_ZN25QSGBasicInternalImageNode22updateMaterialBlendingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'supportsWrap': (
          ('_ZNK25QSGBasicInternalImageNode12supportsWrapERK5QSize',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QSize'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBasicInternalImageNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_targetRect = Field()
  m_innerTargetRect = Field()
  m_innerSourceRect = Field()
  m_subSourceRect = Field()
  m_antialiasing = Field()
  m_mirrorHorizontally = Field()
  m_mirrorVertically = Field()
  m_dirtyGeometry = Field()
  m_dynamicTexture = Field()
  m_dynamicTextureSize = Field()
  m_dynamicTextureSubRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetRect.GET
  def _getM_targetRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGBasicInternalImageNode::m_targetRect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGBasicInternalImageNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QSGBasicInternalImageNode::m_targetRect
    address = self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode12m_targetRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_innerTargetRect.GET
  def _getM_innerTargetRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_innerTargetRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBasicInternalImageNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF
    #      QSGBasicInternalImageNode::m_innerTargetRect
    address = self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode17m_innerTargetRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_innerSourceRect.GET
  def _getM_innerSourceRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_innerSourceRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBasicInternalImageNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF
    #      QSGBasicInternalImageNode::m_innerSourceRect
    address = self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode17m_innerSourceRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_subSourceRect.GET
  def _getM_subSourceRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_subSourceRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBasicInternalImageNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF
    #      QSGBasicInternalImageNode::m_subSourceRect
    address = self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode15m_subSourceRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_antialiasing.GET
  def _getM_antialiasing(self) -> int:
    """
    Reads Qt's data member 'uint QSGBasicInternalImageNode::m_antialiasing'.
    """
    #  reads the data member uint QSGBasicInternalImageNode::m_antialiasing
    return self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode14m_antialiasing',
    )

  @m_mirrorHorizontally.GET
  def _getM_mirrorHorizontally(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalImageNode::m_mirrorHorizontally'.
    """
    #  reads the data member uint
    #      QSGBasicInternalImageNode::m_mirrorHorizontally
    return self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode20m_mirrorHorizontally',
    )

  @m_mirrorVertically.GET
  def _getM_mirrorVertically(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBasicInternalImageNode::m_mirrorVertically'.
    """
    #  reads the data member uint
    #      QSGBasicInternalImageNode::m_mirrorVertically
    return self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode18m_mirrorVertically',
    )

  @m_dirtyGeometry.GET
  def _getM_dirtyGeometry(self) -> int:
    """
    Reads Qt's data member 'uint QSGBasicInternalImageNode::m_dirtyGeometry'.
    """
    #  reads the data member uint QSGBasicInternalImageNode::m_dirtyGeometry
    return self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode15m_dirtyGeometry',
    )

  @m_dynamicTexture.GET
  def _getM_dynamicTexture(self) -> Optional[QSGDynamicTexture]:
    """
    Reads Qt's data member 'QSGDynamicTexture *
    QSGBasicInternalImageNode::m_dynamicTexture'.
    """
    #  reads the data member QSGDynamicTexture *
    #      QSGBasicInternalImageNode::m_dynamicTexture
    address = self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode16m_dynamicTexture',
    )
    from . import QSGDynamicTexture
    return QSGDynamicTexture._cuteAt(address)

  @m_dynamicTextureSize.GET
  def _getM_dynamicTextureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QSGBasicInternalImageNode::m_dynamicTextureSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBasicInternalImageNode. It keeps this object alive while it is held.
    """
    #  reads the data member QSize
    #      QSGBasicInternalImageNode::m_dynamicTextureSize
    address = self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode20m_dynamicTextureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_dynamicTextureSubRect.GET
  def _getM_dynamicTextureSubRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_dynamicTextureSubRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGBasicInternalImageNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      QSGBasicInternalImageNode::m_dynamicTextureSubRect
    address = self.uglySide.call(
        'ritual_get_25QSGBasicInternalImageNode23m_dynamicTextureSubRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @abstract
  def materialTexture(self) -> Optional[QSGTexture]:
    """
    Qt's 'QSGTexture *QSGBasicInternalImageNode::materialTexture() const', an
    abstract method: a class built on QSGBasicInternalImageNode writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#materialTexture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(QSize)
  @abstract
  def supportsWrap(self, size: QSize) -> bool:
    """
    Qt's 'bool QSGBasicInternalImageNode::supportsWrap(const QSize &size)
    const', an abstract method: a class built on QSGBasicInternalImageNode
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#supportsWrap

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_targetRect.SET
  def _setM_targetRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGBasicInternalImageNode::m_targetRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_targetRect', value, QRectF)
    #  writes the data member QRectF QSGBasicInternalImageNode::m_targetRect
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode12m_targetRect',
        self._valueOf(value),
    )

  @m_innerTargetRect.SET
  def _setM_innerTargetRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_innerTargetRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_innerTargetRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGBasicInternalImageNode::m_innerTargetRect
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode17m_innerTargetRect',
        self._valueOf(value),
    )

  @m_innerSourceRect.SET
  def _setM_innerSourceRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_innerSourceRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_innerSourceRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGBasicInternalImageNode::m_innerSourceRect
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode17m_innerSourceRect',
        self._valueOf(value),
    )

  @m_subSourceRect.SET
  def _setM_subSourceRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_subSourceRect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_subSourceRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGBasicInternalImageNode::m_subSourceRect
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode15m_subSourceRect',
        self._valueOf(value),
    )

  @m_antialiasing.SET
  def _setM_antialiasing(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBasicInternalImageNode::m_antialiasing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_antialiasing', value, int)
    #  writes the data member uint QSGBasicInternalImageNode::m_antialiasing
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode14m_antialiasing', value,
    )

  @m_mirrorHorizontally.SET
  def _setM_mirrorHorizontally(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalImageNode::m_mirrorHorizontally'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mirrorHorizontally', value, int)
    #  writes the data member uint
    #      QSGBasicInternalImageNode::m_mirrorHorizontally
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode20m_mirrorHorizontally',
        value,
    )

  @m_mirrorVertically.SET
  def _setM_mirrorVertically(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalImageNode::m_mirrorVertically'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mirrorVertically', value, int)
    #  writes the data member uint
    #      QSGBasicInternalImageNode::m_mirrorVertically
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode18m_mirrorVertically', value,
    )

  @m_dirtyGeometry.SET
  def _setM_dirtyGeometry(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBasicInternalImageNode::m_dirtyGeometry'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyGeometry', value, int)
    #  writes the data member uint QSGBasicInternalImageNode::m_dirtyGeometry
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode15m_dirtyGeometry', value,
    )

  @m_dynamicTexture.SET
  def _setM_dynamicTexture(self, value: QSGDynamicTexture) -> None:
    """
    Writes Qt's data member 'QSGDynamicTexture *
    QSGBasicInternalImageNode::m_dynamicTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSGDynamicTexture
    if not isinstance(value, (QSGDynamicTexture, NoneType)):
      raise TypeException(
          'm_dynamicTexture', value, QSGDynamicTexture, NoneType)
    #  writes the data member QSGDynamicTexture *
    #      QSGBasicInternalImageNode::m_dynamicTexture
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode16m_dynamicTexture',
        self._addressOf(value),
    )

  @m_dynamicTextureSize.SET
  def _setM_dynamicTextureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QSGBasicInternalImageNode::m_dynamicTextureSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_dynamicTextureSize', value, QSize)
    #  writes the data member QSize
    #      QSGBasicInternalImageNode::m_dynamicTextureSize
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode20m_dynamicTextureSize',
        self._valueOf(value),
    )

  @m_dynamicTextureSubRect.SET
  def _setM_dynamicTextureSubRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QSGBasicInternalImageNode::m_dynamicTextureSubRect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_dynamicTextureSubRect', value, QRectF)
    #  writes the data member QRectF
    #      QSGBasicInternalImageNode::m_dynamicTextureSubRect
    self.uglySide.call(
        'ritual_set_25QSGBasicInternalImageNode23m_dynamicTextureSubRect',
        self._valueOf(value),
    )

  @overload(QRectF)
  def setTargetRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::setTargetRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setTargetRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGBasicInternalImageNode::setTargetRect(const QRectF &rect)
    ritual = 'ritual_ZN25QSGBasicInternalImageNode13setTargetRectERK6QRectF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGBasicInternalImageNode13setTargetRectERK6QRect'
          'F')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def setInnerTargetRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::setInnerTargetRect(const
    QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setInnerTargetRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGBasicInternalImageNode::setInnerTargetRect(const QRectF &rect)
    ritual = (
        'ritual_ZN25QSGBasicInternalImageNode18setInnerTargetRectERK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGBasicInternalImageNode18setInnerTargetRectERK6'
          'QRectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def setInnerSourceRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::setInnerSourceRect(const
    QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setInnerSourceRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGBasicInternalImageNode::setInnerSourceRect(const QRectF &rect)
    ritual = (
        'ritual_ZN25QSGBasicInternalImageNode18setInnerSourceRectERK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGBasicInternalImageNode18setInnerSourceRectERK6'
          'QRectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QRectF)
  def setSubSourceRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::setSubSourceRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setSubSourceRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGBasicInternalImageNode::setSubSourceRect(const QRectF &rect)
    ritual = (
        'ritual_ZN25QSGBasicInternalImageNode16setSubSourceRectERK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGBasicInternalImageNode16setSubSourceRectERK6QR'
          'ectF')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QSGTexture)
  @overload(NoneType)
  def setTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::setTexture(QSGTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBasicInternalImageNode::setTexture(QSGTexture *texture)
    ritual = 'ritual_ZN25QSGBasicInternalImageNode10setTextureEP10QSGTexture'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QSGBasicInternalImageNode10setTextureEP10QSGTextu'
          're')
    self.uglySide.call(ritual, self._addressOf(texture))

  @overload(bool)
  def setAntialiasing(self, antialiasing: bool) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::setAntialiasing(bool
    antialiasing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setAntialiasing

    Parameters
    ----------

    antialiasing : bool
      Passed on as it is.
    """
    #  void QSGBasicInternalImageNode::setAntialiasing(bool antialiasing)
    ritual = 'ritual_ZN25QSGBasicInternalImageNode15setAntialiasingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSGBasicInternalImageNode15setAntialiasingEb'
    self.uglySide.call(ritual, antialiasing)

  @overload(bool, bool)
  def setMirror(
      self,
      mirrorHorizontally: bool,
      mirrorVertically: bool,
  ) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::setMirror(bool
    mirrorHorizontally, bool mirrorVertically)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setMirror

    Parameters
    ----------

    mirrorHorizontally : bool
      Passed on as it is.

    mirrorVertically : bool
      Passed on as it is.
    """
    #  void QSGBasicInternalImageNode::setMirror(bool mirrorHorizontally,
    #      bool mirrorVertically)
    ritual = 'ritual_ZN25QSGBasicInternalImageNode9setMirrorEbb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSGBasicInternalImageNode9setMirrorEbb'
    self.uglySide.call(ritual, mirrorHorizontally, mirrorVertically)

  @overload(QSGTexture)
  @overload(NoneType)
  @abstract
  def setMaterialTexture(self, texture: Optional[QSGTexture]) -> None:
    """
    Qt's 'void QSGBasicInternalImageNode::setMaterialTexture(QSGTexture
    *texture)', an abstract method: a class built on
    QSGBasicInternalImageNode writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#setMaterialTexture

    Parameters
    ----------

    texture : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBasicInternalImageNode::QSGBasicInternalImageNode()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html
    """
    #  QSGBasicInternalImageNode::QSGBasicInternalImageNode()
    self._noteCreation(QSGBasicInternalImageNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QSGBasicInternalImageNodeC1Ev',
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

  def update(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#update
    """
    #  void QSGBasicInternalImageNode::update()
    ritual = 'ritual_ZN25QSGBasicInternalImageNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSGBasicInternalImageNode6updateEv'
    self.uglySide.call(ritual)

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGBasicInternalImageNode::preprocess()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html#preprocess
    """
    #  void QSGBasicInternalImageNode::preprocess()
    ritual = 'ritual_ZN25QSGBasicInternalImageNode10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QSGBasicInternalImageNode10preprocessEv'
    self.uglySide.call(ritual)

  @abstract
  def updateMaterialAntialiasing(self) -> None:
    """
    Qt's 'void QSGBasicInternalImageNode::updateMaterialAntialiasing()', an
    abstract method: a class built on QSGBasicInternalImageNode writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html
    """

  @abstract
  def updateMaterialBlending(self) -> bool:
    """
    Qt's 'bool QSGBasicInternalImageNode::updateMaterialBlending()', an
    abstract method: a class built on QSGBasicInternalImageNode writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicinternalimagenode.html
    """
