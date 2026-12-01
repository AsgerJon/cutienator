"""
QQC2::QCommonStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qcommonstyle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QCommonStyle to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtGui import QIcon
from . import QQC2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMargins, QMetaObject, QPoint, QRect, QSize
  from ..QtGui import QFont, QPainter, QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPixmap = WAIT['QPixmap']
  QPoint = WAIT['QPoint']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCommonStyle(QQC2.QStyle):
  """
  The cute side of Qt's QQC2::QCommonStyle: a plain Python object standing in
  front of one C++ QQC2::QCommonStyle.

  It is built on the cute 'QQC2::QStyle', as Qt's QQC2::QCommonStyle is built
  on Qt's QQC2::QStyle, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQC2::QCommonStyle that has a ritual and that Python
  can call so far, 16 names in all: 'metaObject', 'drawPrimitive',
  'drawControl', 'drawComplexControl', 'subElementRect', 'subControlRect',
  'sizeFromContents', 'font', 'ninePatchMargins', 'pixelMetric', 'styleHint',
  'standardIcon', 'standardPixmap', 'generatedIconPixmap',
  'hitTestComplexControl', 'd_func'. None can be made from Python: one comes
  out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQC2::QCommonStyle::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQC2::QCommonStyle::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQC2::QCommonStyle::~QCommonStyle()': the destructor: Python never
    removes a C++ QQC2::QCommonStyle.
  - Qt's 'const QCommonStylePrivate *QQC2::QCommonStyle::d_func() const':
    takes in Python what 'QCommonStylePrivate *QQC2::QCommonStyle::d_func()'
    takes.

  What has no ritual
  ------------------

  7 of the 28 functions Qt declares: 3 leans on 'QQC2; 2 not a gap; 2
  forbidden.

  What to expect
  --------------

  - The C++ QQC2::QCommonStyle is created at the first use, not by
    'QQC2::QCommonStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQC2::QCommonStyle.
  - Qt tells when it has removed the C++ QQC2::QCommonStyle. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQC2::QCommonStyle that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QCommonStyle'

  #  A C++ QQC2::QCommonStyle Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQC2_QCommonStyle'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQC2::QCommonStyle::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQC2::QCommonStyle::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK4QQC212QCommonStyle10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QQC2.QStyle.SubElement, WAIT['QQC2.QStyleOption'])
  @overload(QQC2.QStyle.SubElement, NoneType)
  def subElementRect(
      self,
      r: QQC2.QStyle.SubElement,
      opt: Optional[QQC2.QStyleOption],
  ) -> QRect:
    """
    Calls Qt's 'QRect QQC2::QCommonStyle::subElementRect(SubElement r, const
    QStyleOption *opt) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#subElementRect

    Parameters
    ----------

    r : QQC2.QStyle.SubElement
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QQC2::QCommonStyle::subElementRect(SubElement r, const
    #      QStyleOption *opt) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle14subElementRectENS_6QStyle10SubEleme'
        'ntEPKNS_12QStyleOptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle14subElementRectENS_6QStyle10Su'
          'bElementEPKNS_12QStyleOptionE')
    address = self.uglySide.call(ritual, r.value, self._addressOf(opt))
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(
      QQC2.QStyle.ComplexControl, WAIT['QQC2.QStyleOptionComplex'],
      QQC2.QStyle.SubControl,
  )
  @overload(QQC2.QStyle.ComplexControl, NoneType, QQC2.QStyle.SubControl)
  def subControlRect(
      self,
      cc: QQC2.QStyle.ComplexControl,
      opt: Optional[QQC2.QStyleOptionComplex],
      sc: QQC2.QStyle.SubControl,
  ) -> QRect:
    """
    Calls Qt's 'QRect QQC2::QCommonStyle::subControlRect(ComplexControl cc,
    const QStyleOptionComplex *opt, SubControl sc) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#subControlRect

    Parameters
    ----------

    cc : QQC2.QStyle.ComplexControl
      Passed on as its number.

    opt : Optional[QQC2.QStyleOptionComplex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sc : QQC2.QStyle.SubControl
      Passed on as its number.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QQC2::QCommonStyle::subControlRect(ComplexControl cc, const
    #      QStyleOptionComplex *opt, SubControl sc) const
    address = self.uglySide.call(
        'ritual_ZNK4QQC212QCommonStyle14subControlRectENS_6QStyle14ComplexC'
        'ontrolEPKNS_19QStyleOptionComplexENS1_10SubControlE',
        cc.value, self._addressOf(opt), sc.value,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QQC2.QStyle.ContentsType, WAIT['QQC2.QStyleOption'], QSize)
  @overload(QQC2.QStyle.ContentsType, NoneType, QSize)
  def sizeFromContents(
      self,
      ct: QQC2.QStyle.ContentsType,
      opt: Optional[QQC2.QStyleOption],
      contentsSize: QSize,
  ) -> QSize:
    """
    Calls Qt's 'QSize QQC2::QCommonStyle::sizeFromContents(ContentsType ct,
    const QStyleOption *opt, const QSize &contentsSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#sizeFromContents

    Parameters
    ----------

    ct : QQC2.QStyle.ContentsType
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    contentsSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQC2::QCommonStyle::sizeFromContents(ContentsType ct, const
    #      QStyleOption *opt, const QSize &contentsSize) const
    address = self.uglySide.call(
        'ritual_ZNK4QQC212QCommonStyle16sizeFromContentsENS_6QStyle12Conten'
        'tsTypeEPKNS_12QStyleOptionERK5QSize',
        ct.value, self._addressOf(opt), self._valueOf(contentsSize),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QQC2.QStyle.ControlElement, QQC2.QStyle.State)
  def font(
      self,
      element: QQC2.QStyle.ControlElement,
      state: QQC2.QStyle.State,
  ) -> QFont:
    """
    Calls Qt's 'QFont QQC2::QCommonStyle::font(ControlElement element, const
    QStyle::State state) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#font

    Parameters
    ----------

    element : QQC2.QStyle.ControlElement
      Passed on as its number.

    state : QQC2.QStyle.State
      Passed on as its number.

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QQC2::QCommonStyle::font(ControlElement element, const
    #      QStyle::State state) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle4fontENS_6QStyle14ControlElementE6QFl'
        'agsINS1_9StateFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle4fontENS_6QStyle14ControlElemen'
          'tE6QFlagsINS1_9StateFlagEE')
    address = self.uglySide.call(ritual, element.value, state.value)
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  @overload(QQC2.QStyle.ControlElement, WAIT['QQC2.QStyleOption'], QSize)
  @overload(QQC2.QStyle.ControlElement, NoneType, QSize)
  def ninePatchMargins(
      self,
      ce: QQC2.QStyle.ControlElement,
      opt: Optional[QQC2.QStyleOption],
      imageSize: QSize,
  ) -> QMargins:
    """
    Calls Qt's 'QMargins QQC2::QCommonStyle::ninePatchMargins(ControlElement
    ce, const QStyleOption *opt, const QSize &imageSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#ninePatchMargins

    Parameters
    ----------

    ce : QQC2.QStyle.ControlElement
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    imageSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QMargins
      A new cute QMargins around the copy Qt gave back. Python owns it.
    """
    #  QMargins QQC2::QCommonStyle::ninePatchMargins(ControlElement ce, const
    #      QStyleOption *opt, const QSize &imageSize) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle16ninePatchMarginsENS_6QStyle14Contro'
        'lElementEPKNS_12QStyleOptionERK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle16ninePatchMarginsENS_6QStyle14'
          'ControlElementEPKNS_12QStyleOptionERK5QSize')
    address = self.uglySide.call(
        ritual, ce.value, self._addressOf(opt), self._valueOf(imageSize),
    )
    from ..QtCore import QMargins
    return QMargins._cuteOwning(address)

  @overload(
      QQC2.QStyle.ComplexControl, WAIT['QQC2.QStyleOptionComplex'], QSize,
  )
  @overload(QQC2.QStyle.ComplexControl, NoneType, QSize)
  def ninePatchMargins(
      self,
      cc: QQC2.QStyle.ComplexControl,
      opt: Optional[QQC2.QStyleOptionComplex],
      imageSize: QSize,
  ) -> QMargins:
    """
    Calls Qt's 'QMargins QQC2::QCommonStyle::ninePatchMargins(ComplexControl
    cc, const QStyleOptionComplex *opt, const QSize &imageSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#ninePatchMargins

    Parameters
    ----------

    cc : QQC2.QStyle.ComplexControl
      Passed on as its number.

    opt : Optional[QQC2.QStyleOptionComplex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    imageSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QMargins
      A new cute QMargins around the copy Qt gave back. Python owns it.
    """
    #  QMargins QQC2::QCommonStyle::ninePatchMargins(ComplexControl cc, const
    #      QStyleOptionComplex *opt, const QSize &imageSize) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle16ninePatchMarginsENS_6QStyle14Comple'
        'xControlEPKNS_19QStyleOptionComplexERK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle16ninePatchMarginsENS_6QStyle14'
          'ComplexControlEPKNS_19QStyleOptionComplexERK5QSize')
    address = self.uglySide.call(
        ritual, cc.value, self._addressOf(opt), self._valueOf(imageSize),
    )
    from ..QtCore import QMargins
    return QMargins._cuteOwning(address)

  @overload(QQC2.QStyle.PixelMetric)
  @overload(QQC2.QStyle.PixelMetric, WAIT['QQC2.QStyleOption'])
  @overload(QQC2.QStyle.PixelMetric, NoneType)
  def pixelMetric(
      self,
      m: QQC2.QStyle.PixelMetric,
      opt: Optional[QQC2.QStyleOption] = None,
  ) -> int:
    """
    Calls Qt's 'int QQC2::QCommonStyle::pixelMetric(PixelMetric m, const
    QStyleOption *opt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#pixelMetric

    Parameters
    ----------

    m : QQC2.QStyle.PixelMetric
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  int QQC2::QCommonStyle::pixelMetric(PixelMetric m, const QStyleOption
    #      *opt) const
    return self.uglySide.call(
        'ritual_ZNK4QQC212QCommonStyle11pixelMetricENS_6QStyle11PixelMetric'
        'EPKNS_12QStyleOptionE',
        m.value, self._addressOf(opt),
    )

  @overload(QQC2.QStyle.StyleHint)
  @overload(QQC2.QStyle.StyleHint, WAIT['QQC2.QStyleOption'])
  @overload(QQC2.QStyle.StyleHint, NoneType)
  @overload(
      QQC2.QStyle.StyleHint, WAIT['QQC2.QStyleOption'],
      WAIT['QQC2.QStyleHintReturn'],
  )
  @overload(QQC2.QStyle.StyleHint, WAIT['QQC2.QStyleOption'], NoneType)
  @overload(QQC2.QStyle.StyleHint, NoneType, WAIT['QQC2.QStyleHintReturn'])
  @overload(QQC2.QStyle.StyleHint, NoneType, NoneType)
  def styleHint(
      self,
      sh: QQC2.QStyle.StyleHint,
      opt: Optional[QQC2.QStyleOption] = None,
      shret: Optional[QQC2.QStyleHintReturn] = None,
  ) -> int:
    """
    Calls Qt's 'int QQC2::QCommonStyle::styleHint(StyleHint sh, const
    QStyleOption *opt, QStyleHintReturn *shret) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#styleHint

    Parameters
    ----------

    sh : QQC2.QStyle.StyleHint
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    shret : Optional[QQC2.QStyleHintReturn]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  int QQC2::QCommonStyle::styleHint(StyleHint sh, const QStyleOption
    #      *opt, QStyleHintReturn *shret) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle9styleHintENS_6QStyle9StyleHintEPKNS_'
        '12QStyleOptionEPNS_16QStyleHintReturnE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle9styleHintENS_6QStyle9StyleHint'
          'EPKNS_12QStyleOptionEPNS_16QStyleHintReturnE')
    return self.uglySide.call(
        ritual, sh.value, self._addressOf(opt), self._addressOf(shret),
    )

  @overload(QQC2.QStyle.StandardPixmap)
  @overload(QQC2.QStyle.StandardPixmap, WAIT['QQC2.QStyleOption'])
  @overload(QQC2.QStyle.StandardPixmap, NoneType)
  def standardIcon(
      self,
      standardIcon: QQC2.QStyle.StandardPixmap,
      opt: Optional[QQC2.QStyleOption] = None,
  ) -> QIcon:
    """
    Calls Qt's 'QIcon QQC2::QCommonStyle::standardIcon(StandardPixmap
    standardIcon, const QStyleOption *opt) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#standardIcon

    Parameters
    ----------

    standardIcon : QQC2.QStyle.StandardPixmap
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QQC2::QCommonStyle::standardIcon(StandardPixmap standardIcon,
    #      const QStyleOption *opt) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle12standardIconENS_6QStyle14StandardPi'
        'xmapEPKNS_12QStyleOptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle12standardIconENS_6QStyle14Stan'
          'dardPixmapEPKNS_12QStyleOptionE')
    address = self.uglySide.call(
        ritual, standardIcon.value, self._addressOf(opt),
    )
    return QIcon._cuteOwning(address)

  @overload(QQC2.QStyle.StandardPixmap)
  @overload(QQC2.QStyle.StandardPixmap, WAIT['QQC2.QStyleOption'])
  @overload(QQC2.QStyle.StandardPixmap, NoneType)
  def standardPixmap(
      self,
      sp: QQC2.QStyle.StandardPixmap,
      opt: Optional[QQC2.QStyleOption] = None,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QQC2::QCommonStyle::standardPixmap(StandardPixmap sp,
    const QStyleOption *opt) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#standardPixmap

    Parameters
    ----------

    sp : QQC2.QStyle.StandardPixmap
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QQC2::QCommonStyle::standardPixmap(StandardPixmap sp, const
    #      QStyleOption *opt) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle14standardPixmapENS_6QStyle14Standard'
        'PixmapEPKNS_12QStyleOptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle14standardPixmapENS_6QStyle14St'
          'andardPixmapEPKNS_12QStyleOptionE')
    address = self.uglySide.call(ritual, sp.value, self._addressOf(opt))
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QIcon.Mode, QPixmap, WAIT['QQC2.QStyleOption'])
  @overload(QIcon.Mode, QPixmap, NoneType)
  def generatedIconPixmap(
      self,
      iconMode: QIcon.Mode,
      pixmap: QPixmap,
      opt: Optional[QQC2.QStyleOption],
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QQC2::QCommonStyle::generatedIconPixmap(QIcon::Mode
    iconMode, const QPixmap &pixmap, const QStyleOption *opt) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#generatedIconPixmap

    Parameters
    ----------

    iconMode : QIcon.Mode
      Passed on as its number.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QQC2::QCommonStyle::generatedIconPixmap(QIcon::Mode iconMode,
    #      const QPixmap &pixmap, const QStyleOption *opt) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle19generatedIconPixmapEN5QIcon4ModeERK'
        '7QPixmapPKNS_12QStyleOptionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle19generatedIconPixmapEN5QIcon4M'
          'odeERK7QPixmapPKNS_12QStyleOptionE')
    address = self.uglySide.call(
        ritual, iconMode.value, self._valueOf(pixmap), self._addressOf(opt),
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(
      QQC2.QStyle.ComplexControl, WAIT['QQC2.QStyleOptionComplex'], QPoint,
  )
  @overload(QQC2.QStyle.ComplexControl, NoneType, QPoint)
  def hitTestComplexControl(
      self,
      cc: QQC2.QStyle.ComplexControl,
      opt: Optional[QQC2.QStyleOptionComplex],
      pt: QPoint,
  ) -> QQC2.QStyle.SubControl:
    """
    Calls Qt's 'SubControl
    QQC2::QCommonStyle::hitTestComplexControl(ComplexControl cc, const
    QStyleOptionComplex *opt, const QPoint &pt) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#hitTestComplexControl

    Parameters
    ----------

    cc : QQC2.QStyle.ComplexControl
      Passed on as its number.

    opt : Optional[QQC2.QStyleOptionComplex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QQC2.QStyle.SubControl
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQC2.QStyle.SubControl(number)' gives.
    """
    #  SubControl QQC2::QCommonStyle::hitTestComplexControl(ComplexControl
    #      cc, const QStyleOptionComplex *opt, const QPoint &pt) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle21hitTestComplexControlENS_6QStyle14C'
        'omplexControlEPKNS_19QStyleOptionComplexERK6QPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle21hitTestComplexControlENS_6QSt'
          'yle14ComplexControlEPKNS_19QStyleOptionComplexERK6QPoint')
    return QQC2.QStyle.SubControl(self.uglySide.call(
        ritual, cc.value, self._addressOf(opt), self._valueOf(pt),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    - Qt's 'QQC2::QCommonStyle::QCommonStyle()': leans on
      'QQC2::QCommonStyle::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QQC2::QCommonStyle::QCommonStyle(QCommonStylePrivate &dd)': leans
      on 'QQC2::QCommonStyle::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    """
    raise NotImplementedError(
        "'QQC2.QCommonStyle.__init__' has no cute function yet. Qt's "
        "'QQC2::QCommonStyle::QCommonStyle()': leans on "
        "'QQC2::QCommonStyle::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's "
        "'QQC2::QCommonStyle::QCommonStyle(QCommonStylePrivate &dd)': leans "
        "on 'QQC2::QCommonStyle::qt_metacall(QMetaObject::Call, int, "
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

  @overload(
      QQC2.QStyle.PrimitiveElement, WAIT['QQC2.QStyleOption'], QPainter,
  )
  @overload(
      QQC2.QStyle.PrimitiveElement, WAIT['QQC2.QStyleOption'], NoneType,
  )
  @overload(QQC2.QStyle.PrimitiveElement, NoneType, QPainter)
  @overload(QQC2.QStyle.PrimitiveElement, NoneType, NoneType)
  def drawPrimitive(
      self,
      pe: QQC2.QStyle.PrimitiveElement,
      opt: Optional[QQC2.QStyleOption],
      p: Optional[QPainter],
  ) -> None:
    """
    Calls Qt's 'void QQC2::QCommonStyle::drawPrimitive(PrimitiveElement pe,
    const QStyleOption *opt, QPainter *p) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#drawPrimitive

    Parameters
    ----------

    pe : QQC2.QStyle.PrimitiveElement
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQC2::QCommonStyle::drawPrimitive(PrimitiveElement pe, const
    #      QStyleOption *opt, QPainter *p) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle13drawPrimitiveENS_6QStyle16Primitive'
        'ElementEPKNS_12QStyleOptionEP8QPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle13drawPrimitiveENS_6QStyle16Pri'
          'mitiveElementEPKNS_12QStyleOptionEP8QPainter')
    self.uglySide.call(
        ritual, pe.value, self._addressOf(opt), self._addressOf(p),
    )

  @overload(QQC2.QStyle.ControlElement, WAIT['QQC2.QStyleOption'], QPainter)
  @overload(QQC2.QStyle.ControlElement, WAIT['QQC2.QStyleOption'], NoneType)
  @overload(QQC2.QStyle.ControlElement, NoneType, QPainter)
  @overload(QQC2.QStyle.ControlElement, NoneType, NoneType)
  def drawControl(
      self,
      element: QQC2.QStyle.ControlElement,
      opt: Optional[QQC2.QStyleOption],
      p: Optional[QPainter],
  ) -> None:
    """
    Calls Qt's 'void QQC2::QCommonStyle::drawControl(ControlElement element,
    const QStyleOption *opt, QPainter *p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#drawControl

    Parameters
    ----------

    element : QQC2.QStyle.ControlElement
      Passed on as its number.

    opt : Optional[QQC2.QStyleOption]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQC2::QCommonStyle::drawControl(ControlElement element, const
    #      QStyleOption *opt, QPainter *p) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle11drawControlENS_6QStyle14ControlElem'
        'entEPKNS_12QStyleOptionEP8QPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle11drawControlENS_6QStyle14Contr'
          'olElementEPKNS_12QStyleOptionEP8QPainter')
    self.uglySide.call(
        ritual, element.value, self._addressOf(opt), self._addressOf(p),
    )

  @overload(
      QQC2.QStyle.ComplexControl, WAIT['QQC2.QStyleOptionComplex'], QPainter,
  )
  @overload(
      QQC2.QStyle.ComplexControl, WAIT['QQC2.QStyleOptionComplex'], NoneType,
  )
  @overload(QQC2.QStyle.ComplexControl, NoneType, QPainter)
  @overload(QQC2.QStyle.ComplexControl, NoneType, NoneType)
  def drawComplexControl(
      self,
      cc: QQC2.QStyle.ComplexControl,
      opt: Optional[QQC2.QStyleOptionComplex],
      p: Optional[QPainter],
  ) -> None:
    """
    Calls Qt's 'void QQC2::QCommonStyle::drawComplexControl(ComplexControl
    cc, const QStyleOptionComplex *opt, QPainter *p) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#drawComplexControl

    Parameters
    ----------

    cc : QQC2.QStyle.ComplexControl
      Passed on as its number.

    opt : Optional[QQC2.QStyleOptionComplex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQC2::QCommonStyle::drawComplexControl(ComplexControl cc, const
    #      QStyleOptionComplex *opt, QPainter *p) const
    ritual = (
        'ritual_ZNK4QQC212QCommonStyle18drawComplexControlENS_6QStyle14Comp'
        'lexControlEPKNS_19QStyleOptionComplexEP8QPainter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK4QQC212QCommonStyle18drawComplexControlENS_6QStyle'
          '14ComplexControlEPKNS_19QStyleOptionComplexEP8QPainter')
    self.uglySide.call(
        ritual, cc.value, self._addressOf(opt), self._addressOf(p),
    )

  def d_func(self) -> Optional[QQC2.QCommonStylePrivate]:
    """
    Calls Qt's 'QCommonStylePrivate *QQC2::QCommonStyle::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qcommonstyle.html#d_func

    Returns
    -------

    Optional[QQC2.QCommonStylePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCommonStylePrivate *QQC2::QCommonStyle::d_func()
    address = self.uglySide.call('ritual_ZN4QQC212QCommonStyle6d_funcEv')
    return QQC2.QCommonStylePrivate._cuteAt(address)
