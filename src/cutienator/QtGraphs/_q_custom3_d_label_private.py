"""
QCustom3DLabelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qcustom3dlabel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCustom3DLabelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QCustom3DItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QFont, QQuaternion, QVector3D
  from . import QCustom3DLabel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QQuaternion = WAIT['QQuaternion']
  QVector3D = WAIT['QVector3D']


class QCustom3DLabelPrivate(QCustom3DItemPrivate):
  """
  The cute side of Qt's QCustom3DLabelPrivate: a plain Python object standing
  in front of one C++ QCustom3DLabelPrivate.

  It is built on the cute 'QCustom3DItemPrivate', as Qt's
  QCustom3DLabelPrivate is built on Qt's QCustom3DItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QCustom3DLabelPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'resetDirtyBits'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCustom3DLabelPrivate that Python can read are attributes, 9 in all:
  'm_text', 'm_font', 'm_bgrColor', 'm_txtColor', 'm_background',
  'm_borders', 'm_facingCamera', 'm_customVisuals', 'm_facingCameraDirty';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCustom3DLabel *QCustom3DLabelPrivate::q_func() const': takes
    in Python what 'QCustom3DLabel *QCustom3DLabelPrivate::q_func()' takes.
  - Qt's 'QCustom3DLabelPrivate::~QCustom3DLabelPrivate()': the destructor:
    Python never removes a C++ QCustom3DLabelPrivate.

  What to expect
  --------------

  - The C++ QCustom3DLabelPrivate is created at the first use, not by
    'QCustom3DLabelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCustom3DLabelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustom3DLabelPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QCustom3DLabelPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCustom3DLabelPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCustom3DLabelPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_text = Field()
  m_font = Field()
  m_bgrColor = Field()
  m_txtColor = Field()
  m_background = Field()
  m_borders = Field()
  m_facingCamera = Field()
  m_customVisuals = Field()
  m_facingCameraDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QCustom3DLabelPrivate::m_text'.
    """
    #  reads the data member QString QCustom3DLabelPrivate::m_text
    return self.uglySide.call('ritual_get_21QCustom3DLabelPrivate6m_text')

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont QCustom3DLabelPrivate::m_font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCustom3DLabelPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFont QCustom3DLabelPrivate::m_font
    address = self.uglySide.call('ritual_get_21QCustom3DLabelPrivate6m_font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_bgrColor.GET
  def _getM_bgrColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCustom3DLabelPrivate::m_bgrColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DLabelPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QCustom3DLabelPrivate::m_bgrColor
    address = self.uglySide.call(
        'ritual_get_21QCustom3DLabelPrivate10m_bgrColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_txtColor.GET
  def _getM_txtColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCustom3DLabelPrivate::m_txtColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DLabelPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QCustom3DLabelPrivate::m_txtColor
    address = self.uglySide.call(
        'ritual_get_21QCustom3DLabelPrivate10m_txtColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_background.GET
  def _getM_background(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DLabelPrivate::m_background'.
    """
    #  reads the data member bool QCustom3DLabelPrivate::m_background
    return self.uglySide.call(
        'ritual_get_21QCustom3DLabelPrivate12m_background',
    )

  @m_borders.GET
  def _getM_borders(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DLabelPrivate::m_borders'.
    """
    #  reads the data member bool QCustom3DLabelPrivate::m_borders
    return self.uglySide.call('ritual_get_21QCustom3DLabelPrivate9m_borders')

  @m_facingCamera.GET
  def _getM_facingCamera(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DLabelPrivate::m_facingCamera'.
    """
    #  reads the data member bool QCustom3DLabelPrivate::m_facingCamera
    return self.uglySide.call(
        'ritual_get_21QCustom3DLabelPrivate14m_facingCamera',
    )

  @m_customVisuals.GET
  def _getM_customVisuals(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DLabelPrivate::m_customVisuals'.
    """
    #  reads the data member bool QCustom3DLabelPrivate::m_customVisuals
    return self.uglySide.call(
        'ritual_get_21QCustom3DLabelPrivate15m_customVisuals',
    )

  @m_facingCameraDirty.GET
  def _getM_facingCameraDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DLabelPrivate::m_facingCameraDirty'.
    """
    #  reads the data member bool QCustom3DLabelPrivate::m_facingCameraDirty
    return self.uglySide.call(
        'ritual_get_21QCustom3DLabelPrivate19m_facingCameraDirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCustom3DLabelPrivate::m_text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QCustom3DLabelPrivate::m_text
    self.uglySide.call('ritual_set_21QCustom3DLabelPrivate6m_text', value)

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QCustom3DLabelPrivate::m_font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont QCustom3DLabelPrivate::m_font
    self.uglySide.call(
        'ritual_set_21QCustom3DLabelPrivate6m_font', self._valueOf(value),
    )

  @m_bgrColor.SET
  def _setM_bgrColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCustom3DLabelPrivate::m_bgrColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_bgrColor', value, QColor)
    #  writes the data member QColor QCustom3DLabelPrivate::m_bgrColor
    self.uglySide.call(
        'ritual_set_21QCustom3DLabelPrivate10m_bgrColor',
        self._valueOf(value),
    )

  @m_txtColor.SET
  def _setM_txtColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCustom3DLabelPrivate::m_txtColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_txtColor', value, QColor)
    #  writes the data member QColor QCustom3DLabelPrivate::m_txtColor
    self.uglySide.call(
        'ritual_set_21QCustom3DLabelPrivate10m_txtColor',
        self._valueOf(value),
    )

  @m_background.SET
  def _setM_background(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DLabelPrivate::m_background'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_background', value, bool)
    #  writes the data member bool QCustom3DLabelPrivate::m_background
    self.uglySide.call(
        'ritual_set_21QCustom3DLabelPrivate12m_background', value,
    )

  @m_borders.SET
  def _setM_borders(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DLabelPrivate::m_borders'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_borders', value, bool)
    #  writes the data member bool QCustom3DLabelPrivate::m_borders
    self.uglySide.call('ritual_set_21QCustom3DLabelPrivate9m_borders', value)

  @m_facingCamera.SET
  def _setM_facingCamera(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DLabelPrivate::m_facingCamera'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_facingCamera', value, bool)
    #  writes the data member bool QCustom3DLabelPrivate::m_facingCamera
    self.uglySide.call(
        'ritual_set_21QCustom3DLabelPrivate14m_facingCamera', value,
    )

  @m_customVisuals.SET
  def _setM_customVisuals(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DLabelPrivate::m_customVisuals'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_customVisuals', value, bool)
    #  writes the data member bool QCustom3DLabelPrivate::m_customVisuals
    self.uglySide.call(
        'ritual_set_21QCustom3DLabelPrivate15m_customVisuals', value,
    )

  @m_facingCameraDirty.SET
  def _setM_facingCameraDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCustom3DLabelPrivate::m_facingCameraDirty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_facingCameraDirty', value, bool)
    #  writes the data member bool QCustom3DLabelPrivate::m_facingCameraDirty
    self.uglySide.call(
        'ritual_set_21QCustom3DLabelPrivate19m_facingCameraDirty', value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCustom3DLabelPrivate::QCustom3DLabelPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabelprivate.html#QCustom3DLabelPrivate
    """
    #  QCustom3DLabelPrivate::QCustom3DLabelPrivate()
    self._noteCreation(QCustom3DLabelPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN21QCustom3DLabelPrivateC1Ev',
    ))

  @overload(str, QFont, QVector3D, QVector3D, QQuaternion)
  def __init__(
      self,
      text: str,
      font: QFont,
      position: QVector3D,
      scaling: QVector3D,
      rotation: QQuaternion,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCustom3DLabelPrivate::QCustom3DLabelPrivate(const QString &text, const
    QFont &font, QVector3D position, QVector3D scaling, const QQuaternion
    &rotation)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabelprivate.html#QCustom3DLabelPrivate

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    scaling : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.
    """
    #  QCustom3DLabelPrivate::QCustom3DLabelPrivate(const QString &text,
    #      const QFont &font, QVector3D position, QVector3D scaling, const
    #      QQuaternion &rotation)
    self._noteCreation(QCustom3DLabelPrivate, lambda: Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN21QCustom3DLabelPrivateC1ERK7QStringRK5QFont9QVector3DS6_'
        'RK11QQuaternion',
        text, self._valueOf(font), self._valueOf(position),
        self._valueOf(scaling), self._valueOf(rotation),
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

  def q_func(self) -> Optional[QCustom3DLabel]:
    """
    Calls Qt's 'QCustom3DLabel *QCustom3DLabelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dlabelprivate.html#q_func

    Returns
    -------

    Optional[QCustom3DLabel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCustom3DLabel *QCustom3DLabelPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QCustom3DLabelPrivate6q_funcEv')
    from . import QCustom3DLabel
    return QCustom3DLabel._cuteAt(address)

  def resetDirtyBits(self) -> None:
    """
    Calls Qt's 'void QCustom3DLabelPrivate::resetDirtyBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabelprivate.html#resetDirtyBits
    """
    #  void QCustom3DLabelPrivate::resetDirtyBits()
    self.uglySide.call('ritual_ZN21QCustom3DLabelPrivate14resetDirtyBitsEv')
