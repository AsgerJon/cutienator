"""
Qt3DExtras::QExtrudedTextGeometryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qextrudedtextgeometry_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QExtrudedTextGeometryPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..Qt3DCore import Qt3DCore
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QExtrudedTextGeometryPrivate(Qt3DCore.QGeometryPrivate):
  """
  The cute side of Qt's Qt3DExtras::QExtrudedTextGeometryPrivate: a plain
  Python object standing in front of one C++
  Qt3DExtras::QExtrudedTextGeometryPrivate.

  It is built on the cute 'Qt3DCore::QGeometryPrivate', as Qt's
  Qt3DExtras::QExtrudedTextGeometryPrivate is built on Qt's
  Qt3DCore::QGeometryPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QExtrudedTextGeometryPrivate that has a
  ritual and that Python can call so far, 3 names in all: 'init', 'update',
  'q_func'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  Qt3DExtras::QExtrudedTextGeometryPrivate that Python can read are
  attributes, 9 in all: 'm_text', 'm_font', 'm_depth', 'm_edgeSplitAngle',
  'm_positionAttribute', 'm_normalAttribute', 'm_indexAttribute',
  'm_vertexBuffer', 'm_indexBuffer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QExtrudedTextGeometry
    *Qt3DExtras::QExtrudedTextGeometryPrivate::q_func() const': takes in
    Python what 'QExtrudedTextGeometry
    *Qt3DExtras::QExtrudedTextGeometryPrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on 'Qt3DExtras.

  What to expect
  --------------

  - The C++ Qt3DExtras::QExtrudedTextGeometryPrivate is created at the first
    use, not by 'Qt3DExtras::QExtrudedTextGeometryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QExtrudedTextGeometryPrivate.
  - Each name of Qt's Qt3DExtras::QExtrudedTextGeometryPrivate that has no
    cute function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'Qt3DExtras::QExtrudedTextGeometryPrivate'

  #  A C++ Qt3DExtras::QExtrudedTextGeometryPrivate Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QExtrudedTextGeometryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QExtrudedTextGeometryPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_text = Field()
  m_font = Field()
  m_depth = Field()
  m_edgeSplitAngle = Field()
  m_positionAttribute = Field()
  m_normalAttribute = Field()
  m_indexAttribute = Field()
  m_vertexBuffer = Field()
  m_indexBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_text'.
    """
    #  reads the data member QString
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_text
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_text',
    )

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_font' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DExtras::QExtrudedTextGeometryPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_font
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_depth.GET
  def _getM_depth(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_depth'.
    """
    #  reads the data member float
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_depth
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate7m_depth',
    )

  @m_edgeSplitAngle.GET
  def _getM_edgeSplitAngle(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_edgeSplitAngle'.
    """
    #  reads the data member float
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_edgeSplitAngle
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_edgeSplit'
        'Angle',
    )

  @m_positionAttribute.GET
  def _getM_positionAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_positionAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_positionAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate19m_positionA'
        'ttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_normalAttribute.GET
  def _getM_normalAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_normalAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_normalAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate17m_normalAtt'
        'ribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_indexAttribute.GET
  def _getM_indexAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_indexAttr'
        'ibute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_vertexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_vertexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate14m_vertexBuf'
        'fer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras28QExtrudedTextGeometryPrivate13m_indexBuff'
        'er',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_text'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_text
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_text',
        value,
    )

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_font'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_font
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate6m_font',
        self._valueOf(value),
    )

  @m_depth.SET
  def _setM_depth(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_depth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_depth', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_depth
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate7m_depth',
        value,
    )

  @m_edgeSplitAngle.SET
  def _setM_edgeSplitAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_edgeSplitAngle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_edgeSplitAngle', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_edgeSplitAngle
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_edgeSplit'
        'Angle',
        value,
    )

  @m_positionAttribute.SET
  def _setM_positionAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_positionAttribute'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_positionAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_positionAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate19m_positionA'
        'ttribute',
        self._addressOf(value),
    )

  @m_normalAttribute.SET
  def _setM_normalAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_normalAttribute'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_normalAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_normalAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate17m_normalAtt'
        'ribute',
        self._addressOf(value),
    )

  @m_indexAttribute.SET
  def _setM_indexAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_indexAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate16m_indexAttr'
        'ibute',
        self._addressOf(value),
    )

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_vertexBuffer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException(
          'm_vertexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate14m_vertexBuf'
        'fer',
        self._addressOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexBuffer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException('m_indexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QExtrudedTextGeometryPrivate::m_indexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras28QExtrudedTextGeometryPrivate13m_indexBuff'
        'er',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'Qt3DExtras::QExtrudedTextGeometryPrivate::QExtrudedTextGeometryPrivate(
    )': leans on 'Qt3DExtras::QExtrudedTextGeometryPrivate::update()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QExtrudedTextGeometryPrivate.__init__' has no cute "
        "function yet. Qt's "
        "'Qt3DExtras::QExtrudedTextGeometryPrivate::QExtrudedTextGeometryPri"
        "vate()': leans on "
        "'Qt3DExtras::QExtrudedTextGeometryPrivate::update()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  def init(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QExtrudedTextGeometryPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qextrudedtextgeometryprivate.html#init
    """
    #  void Qt3DExtras::QExtrudedTextGeometryPrivate::init()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras28QExtrudedTextGeometryPrivate4initEv',
    )

  def update(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QExtrudedTextGeometryPrivate::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qextrudedtextgeometryprivate.html
    """
    #  void Qt3DExtras::QExtrudedTextGeometryPrivate::update()
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras28QExtrudedTextGeometryPrivate6updateEv',
    )

  def q_func(self) -> Optional[Qt3DExtras.QExtrudedTextGeometry]:
    """
    Calls Qt's 'QExtrudedTextGeometry
    *Qt3DExtras::QExtrudedTextGeometryPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qextrudedtextgeometryprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QExtrudedTextGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QExtrudedTextGeometry
    #      *Qt3DExtras::QExtrudedTextGeometryPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras28QExtrudedTextGeometryPrivate6q_funcEv',
    )
    return Qt3DExtras.QExtrudedTextGeometry._cuteAt(address)
