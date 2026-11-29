"""
QCustom3DLabelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qcustom3dlabel_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCustom3DLabelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QCustom3DItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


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
  Python can call so far, 2 names in all: 'metaObject', 'resetDirtyBits'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QCustom3DLabelPrivate that
  Python can read are attributes, 9 in all: 'm_text', 'm_font', 'm_bgrColor',
  'm_txtColor', 'm_background', 'm_borders', 'm_facingCamera',
  'm_customVisuals', 'm_facingCameraDirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCustom3DLabelPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QCustom3DLabelPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QCustom3DLabelPrivate::~QCustom3DLabelPrivate()': the destructor:
    Python never removes a C++ QCustom3DLabelPrivate.

  What has no ritual
  ------------------

  8 of the 13 functions Qt declares: 3 leans on 'QCustom3DLabelPrivate; 3
  leans on 'Utils; 2 not a gap.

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
  - Qt tells when it has removed the C++ QCustom3DLabelPrivate. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QCustom3DLabelPrivate that has no cute function yet,
    '__init__', 'createTextureImage', 'handleTextureChange', holds a function
    that raises 'NotImplementedError', and its docstring says why.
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
  __qt_part__ = 'QtDataVisualization'

  #  A C++ QCustom3DLabelPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCustom3DLabelPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabelprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCustom3DLabelPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QCustom3DLabelPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QCustom3DLabelPrivate::QCustom3DLabelPrivate(QCustom3DLabel *q)':
      leans on 'QCustom3DLabelPrivate::qt_metacall(QMetaObject::Call, int,
      void**)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    - Qt's 'QCustom3DLabelPrivate::QCustom3DLabelPrivate(QCustom3DLabel *q,
      const QString &text, const QFont &font, const QVector3D &position,
      const QVector3D &scaling, const QQuaternion &rotation)': leans on
      'QCustom3DLabelPrivate::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    """
    raise NotImplementedError(
        "'QCustom3DLabelPrivate.__init__' has no cute function yet. Qt's "
        "'QCustom3DLabelPrivate::QCustom3DLabelPrivate(QCustom3DLabel *q)': "
        "leans on 'QCustom3DLabelPrivate::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's "
        "'QCustom3DLabelPrivate::QCustom3DLabelPrivate(QCustom3DLabel *q, "
        "const QString &text, const QFont &font, const QVector3D &position, "
        "const QVector3D &scaling, const QQuaternion &rotation)': leans on "
        "'QCustom3DLabelPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def resetDirtyBits(self) -> None:
    """
    Calls Qt's 'void QCustom3DLabelPrivate::resetDirtyBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dlabelprivate.html#resetDirtyBits
    """
    #  void QCustom3DLabelPrivate::resetDirtyBits()
    self.uglySide.call('ritual_ZN21QCustom3DLabelPrivate14resetDirtyBitsEv')

  @staticmethod
  def createTextureImage(*__, **_) -> Never:
    """
    - Qt's 'void QCustom3DLabelPrivate::createTextureImage()': leans on
      'Utils::printTextToImage(QFont const&, QString const&, QColor const&,
      QColor const&, bool, bool, int)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QCustom3DLabelPrivate::createTextureImage(const QColor
      &bgrColor, const QColor &txtColor, bool background, bool borders)':
      leans on 'Utils::printTextToImage(QFont const&, QString const&, QColor
      const&, QColor const&, bool, bool, int)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCustom3DLabelPrivate.createTextureImage' has no cute function "
        "yet. Qt's 'void QCustom3DLabelPrivate::createTextureImage()': "
        "leans on 'Utils::printTextToImage(QFont const&, QString const&, "
        "QColor const&, QColor const&, bool, bool, int)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken. Qt's 'void "
        "QCustom3DLabelPrivate::createTextureImage(const QColor &bgrColor, "
        "const QColor &txtColor, bool background, bool borders)': leans on "
        "'Utils::printTextToImage(QFont const&, QString const&, QColor "
        "const&, QColor const&, bool, bool, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def handleTextureChange(*__, **_) -> Never:
    """
    Qt's 'void QCustom3DLabelPrivate::handleTextureChange()': leans on
    'Utils::printTextToImage(QFont const&, QString const&, QColor const&,
    QColor const&, bool, bool, int)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCustom3DLabelPrivate.handleTextureChange' has no cute function "
        "yet. Qt's 'void QCustom3DLabelPrivate::handleTextureChange()': "
        "leans on 'Utils::printTextToImage(QFont const&, QString const&, "
        "QColor const&, QColor const&, bool, bool, int)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
