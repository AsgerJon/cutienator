"""
QQuick3DRenderPassTargetBlend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DRenderPassTargetBlend to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiGraphicsPipeline


class QQuick3DRenderPassTargetBlend(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DRenderPassTargetBlend: a plain Python object
  standing in front of one C++ QQuick3DRenderPassTargetBlend.

  C++ hands a QQuick3DRenderPassTargetBlend around as a copy, so every C++
  QQuick3DRenderPassTargetBlend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuick3DRenderPassTargetBlend that has a ritual and
  that Python can call so far, 2 names in all: '__eq__', 'toRhiTargetBlend'.
  It can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QQuick3DRenderPassTargetBlend that Python can read are attributes, 8
  in all: 'colorWrite', 'enable', 'srcColor', 'dstColor', 'opColor',
  'srcAlpha', 'dstAlpha', 'opAlpha'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DRenderPassTargetBlend::~QQuick3DRenderPassTargetBlend()':
    the destructor: Python removes its C++ QQuick3DRenderPassTargetBlend by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DRenderPassTargetBlend is created at the first use, not by
    'QQuick3DRenderPassTargetBlend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DRenderPassTargetBlend back gives a copy the
    ritual made for Python, in a new cute QQuick3DRenderPassTargetBlend.
  """

  #  The enums Qt writes inside QQuick3DRenderPassTargetBlend, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class BlendFactor(CuteNum, scoped=True):
    """
    The enum 'QQuick3DRenderPassTargetBlend::BlendFactor' of Qt, with the 19
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Zero = Kee[int](0)
    One = Kee[int](1)
    SrcColor = Kee[int](2)
    OneMinusSrcColor = Kee[int](3)
    DstColor = Kee[int](4)
    OneMinusDstColor = Kee[int](5)
    SrcAlpha = Kee[int](6)
    OneMinusSrcAlpha = Kee[int](7)
    DstAlpha = Kee[int](8)
    OneMinusDstAlpha = Kee[int](9)
    ConstantColor = Kee[int](10)
    OneMinusConstantColor = Kee[int](11)
    ConstantAlpha = Kee[int](12)
    OneMinusConstantAlpha = Kee[int](13)
    SrcAlphaSaturate = Kee[int](14)
    Src1Color = Kee[int](15)
    OneMinusSrc1Color = Kee[int](16)
    Src1Alpha = Kee[int](17)
    OneMinusSrc1Alpha = Kee[int](18)

  class BlendOperation(CuteNum, scoped=True):
    """
    The enum 'QQuick3DRenderPassTargetBlend::BlendOperation' of Qt, with the
    5 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    Add = Kee[int](0)
    Subtract = Kee[int](1)
    ReverseSubtract = Kee[int](2)
    Min = Kee[int](3)
    Max = Kee[int](4)

  class ColorMaskComponent(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QQuick3DRenderPassTargetBlend::ColorMaskComponent' of Qt,
    with the 4 names Qt gives in it. Qt names the type of its combinations
    'QQuick3DRenderPassTargetBlend::ColorMask'.
    """

    R = 0x1
    G = 0x2
    B = 0x4
    A = 0x8

  ColorMask = ColorMaskComponent

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DRenderPassTargetBlend'

  #  What C++ makes a QQuick3DRenderPassTargetBlend of, unasked, where a
  #  QQuick3DRenderPassTargetBlend is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuick3DRenderPassTargetBlend is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRhiGraphicsPipeline.TargetBlend',)

  #  Qt's '~QQuick3DRenderPassTargetBlend()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DRenderPassTargetBlend behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQuick3DRenderPassTargetBlendD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DRenderPassTargetBlend, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  colorWrite = Field()
  enable = Field()
  srcColor = Field()
  dstColor = Field()
  opColor = Field()
  srcAlpha = Field()
  dstAlpha = Field()
  opAlpha = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @colorWrite.GET
  def _getColorWrite(self) -> ColorMask:
    """
    Reads Qt's data member 'QQuick3DRenderPassTargetBlend::ColorMask
    QQuick3DRenderPassTargetBlend::colorWrite'.
    """
    #  reads the data member ColorMask
    #      QQuick3DRenderPassTargetBlend::colorWrite
    return QQuick3DRenderPassTargetBlend.ColorMask(self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend10colorWrite',
    ))

  @enable.GET
  def _getEnable(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DRenderPassTargetBlend::enable'.
    """
    #  reads the data member bool QQuick3DRenderPassTargetBlend::enable
    return self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend6enable',
    )

  @srcColor.GET
  def _getSrcColor(self) -> BlendFactor:
    """
    Reads Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::srcColor'.
    """
    #  reads the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::srcColor
    return QQuick3DRenderPassTargetBlend.BlendFactor(self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend8srcColor',
    ))

  @dstColor.GET
  def _getDstColor(self) -> BlendFactor:
    """
    Reads Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::dstColor'.
    """
    #  reads the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::dstColor
    return QQuick3DRenderPassTargetBlend.BlendFactor(self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend8dstColor',
    ))

  @opColor.GET
  def _getOpColor(self) -> BlendOperation:
    """
    Reads Qt's data member 'QQuick3DRenderPassTargetBlend::BlendOperation
    QQuick3DRenderPassTargetBlend::opColor'.
    """
    #  reads the data member BlendOperation
    #      QQuick3DRenderPassTargetBlend::opColor
    return QQuick3DRenderPassTargetBlend.BlendOperation(self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend7opColor',
    ))

  @srcAlpha.GET
  def _getSrcAlpha(self) -> BlendFactor:
    """
    Reads Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::srcAlpha'.
    """
    #  reads the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::srcAlpha
    return QQuick3DRenderPassTargetBlend.BlendFactor(self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend8srcAlpha',
    ))

  @dstAlpha.GET
  def _getDstAlpha(self) -> BlendFactor:
    """
    Reads Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::dstAlpha'.
    """
    #  reads the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::dstAlpha
    return QQuick3DRenderPassTargetBlend.BlendFactor(self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend8dstAlpha',
    ))

  @opAlpha.GET
  def _getOpAlpha(self) -> BlendOperation:
    """
    Reads Qt's data member 'QQuick3DRenderPassTargetBlend::BlendOperation
    QQuick3DRenderPassTargetBlend::opAlpha'.
    """
    #  reads the data member BlendOperation
    #      QQuick3DRenderPassTargetBlend::opAlpha
    return QQuick3DRenderPassTargetBlend.BlendOperation(self.uglySide.call(
        'ritual_get_29QQuick3DRenderPassTargetBlend7opAlpha',
    ))

  def toRhiTargetBlend(self) -> QRhiGraphicsPipeline.TargetBlend:
    """
    Calls Qt's 'QRhiGraphicsPipeline::TargetBlend
    QQuick3DRenderPassTargetBlend::toRhiTargetBlend() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderpasstargetblend.html

    Returns
    -------

    QRhiGraphicsPipeline.TargetBlend
      A new cute QRhiGraphicsPipeline::TargetBlend around the copy Qt gave
      back. Python owns it.
    """
    #  QRhiGraphicsPipeline::TargetBlend
    #      QQuick3DRenderPassTargetBlend::toRhiTargetBlend() const
    address = self.uglySide.call(
        'ritual_ZNK29QQuick3DRenderPassTargetBlend16toRhiTargetBlendEv',
    )
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @colorWrite.SET
  def _setColorWrite(self, value: ColorMask) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderPassTargetBlend::ColorMask
    QQuick3DRenderPassTargetBlend::colorWrite'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRenderPassTargetBlend.ColorMask):
      raise TypeException(
          'colorWrite', value, QQuick3DRenderPassTargetBlend.ColorMask)
    #  writes the data member ColorMask
    #      QQuick3DRenderPassTargetBlend::colorWrite
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend10colorWrite',
        value.value,
    )

  @enable.SET
  def _setEnable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DRenderPassTargetBlend::enable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enable', value, bool)
    #  writes the data member bool QQuick3DRenderPassTargetBlend::enable
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend6enable', value,
    )

  @srcColor.SET
  def _setSrcColor(self, value: BlendFactor) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::srcColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRenderPassTargetBlend.BlendFactor):
      raise TypeException(
          'srcColor', value, QQuick3DRenderPassTargetBlend.BlendFactor)
    #  writes the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::srcColor
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend8srcColor', value.value,
    )

  @dstColor.SET
  def _setDstColor(self, value: BlendFactor) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::dstColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRenderPassTargetBlend.BlendFactor):
      raise TypeException(
          'dstColor', value, QQuick3DRenderPassTargetBlend.BlendFactor)
    #  writes the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::dstColor
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend8dstColor', value.value,
    )

  @opColor.SET
  def _setOpColor(self, value: BlendOperation) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderPassTargetBlend::BlendOperation
    QQuick3DRenderPassTargetBlend::opColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRenderPassTargetBlend.BlendOperation):
      raise TypeException(
          'opColor', value, QQuick3DRenderPassTargetBlend.BlendOperation)
    #  writes the data member BlendOperation
    #      QQuick3DRenderPassTargetBlend::opColor
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend7opColor', value.value,
    )

  @srcAlpha.SET
  def _setSrcAlpha(self, value: BlendFactor) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::srcAlpha'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRenderPassTargetBlend.BlendFactor):
      raise TypeException(
          'srcAlpha', value, QQuick3DRenderPassTargetBlend.BlendFactor)
    #  writes the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::srcAlpha
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend8srcAlpha', value.value,
    )

  @dstAlpha.SET
  def _setDstAlpha(self, value: BlendFactor) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderPassTargetBlend::BlendFactor
    QQuick3DRenderPassTargetBlend::dstAlpha'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRenderPassTargetBlend.BlendFactor):
      raise TypeException(
          'dstAlpha', value, QQuick3DRenderPassTargetBlend.BlendFactor)
    #  writes the data member BlendFactor
    #      QQuick3DRenderPassTargetBlend::dstAlpha
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend8dstAlpha', value.value,
    )

  @opAlpha.SET
  def _setOpAlpha(self, value: BlendOperation) -> None:
    """
    Writes Qt's data member 'QQuick3DRenderPassTargetBlend::BlendOperation
    QQuick3DRenderPassTargetBlend::opAlpha'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRenderPassTargetBlend.BlendOperation):
      raise TypeException(
          'opAlpha', value, QQuick3DRenderPassTargetBlend.BlendOperation)
    #  writes the data member BlendOperation
    #      QQuick3DRenderPassTargetBlend::opAlpha
    self.uglySide.call(
        'ritual_set_29QQuick3DRenderPassTargetBlend7opAlpha', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DRenderPassTargetBlend:
    """
    Gives a new QQuick3DRenderPassTargetBlend made by Qt's copy constructor:
    a C++ QQuick3DRenderPassTargetBlend of its own, which Python owns,
    holding what this one holds.
    """
    return QQuick3DRenderPassTargetBlend(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DRenderPassTargetBlend:
    """As '__copy__': C++ copies a QQuick3DRenderPassTargetBlend whole."""
    return QQuick3DRenderPassTargetBlend(self)

  @overload(THIS)
  def __eq__(self, other: QQuick3DRenderPassTargetBlend) -> bool:
    """
    Calls Qt's 'bool QQuick3DRenderPassTargetBlend::operator==(const
    QQuick3DRenderPassTargetBlend &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderpasstargetblend.html#operator==

    Parameters
    ----------

    other : QQuick3DRenderPassTargetBlend
      Passed on as a value: Qt reads the C++ QQuick3DRenderPassTargetBlend,
      which stays Python's own.
    """
    #  bool QQuick3DRenderPassTargetBlend::operator==(const
    #      QQuick3DRenderPassTargetBlend &other) const
    return self.uglySide.call(
        'ritual_ZNK29QQuick3DRenderPassTargetBlendeqERKS_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderpasstargetblend.html
    """
    #  QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend()
    self._noteCreation(
        QQuick3DRenderPassTargetBlend, lambda: Rituals.callFrom(
            'QtQuick3D', 'ritual_ZN29QQuick3DRenderPassTargetBlendC1Ev',
        ))

  @overload(QRhiGraphicsPipeline.TargetBlend)
  def __init__(self, targetBlend: QRhiGraphicsPipeline.TargetBlend) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend(
    QRhiGraphicsPipeline::TargetBlend targetBlend)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderpasstargetblend.html

    Parameters
    ----------

    targetBlend : QRhiGraphicsPipeline.TargetBlend
      Passed on as a value: Qt reads the C++
      QRhiGraphicsPipeline::TargetBlend, which stays Python's own.
    """
    #  QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend(
    #      QRhiGraphicsPipeline::TargetBlend targetBlend)
    self._noteCreation(
        QQuick3DRenderPassTargetBlend, lambda: Rituals.callFrom(
            'QtQuick3D',
            'ritual_ZN29QQuick3DRenderPassTargetBlendC1EN20QRhiGraphicsPipe'
            'line11TargetBlendE',
            self._valueOf(targetBlend),
        ))

  @overload(THIS)
  def __init__(self, other: QQuick3DRenderPassTargetBlend) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend(const
    QQuick3DRenderPassTargetBlend &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderpasstargetblend.html

    Parameters
    ----------

    other : QQuick3DRenderPassTargetBlend
      Passed on as a value: Qt reads the C++ QQuick3DRenderPassTargetBlend,
      which stays Python's own.
    """
    #  QQuick3DRenderPassTargetBlend::QQuick3DRenderPassTargetBlend(const
    #      QQuick3DRenderPassTargetBlend &other)
    self._noteCreation(
        QQuick3DRenderPassTargetBlend, lambda: Rituals.callFrom(
            'QtQuick3D', 'ritual_ZN29QQuick3DRenderPassTargetBlendC1ERKS_',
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
