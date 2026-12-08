"""
QQStyleKitDelegate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitdelegate_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQStyleKitDelegate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QQStyleKitDelegateProperties


class QQStyleKitDelegate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQStyleKitDelegate: a plain Python object standing in
  front of one C++ QQStyleKitDelegate.

  What exists
  -----------

  Every function of Qt's QQStyleKitDelegate that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'delegateStyle',
  'delegateStyleChanged', 'updateImplicitSize', 'maybeCreateColor',
  'maybeCreateGradient', 'maybeCreateImage'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QQStyleKitDelegate that Python can read are attributes, 4
  in all: 'm_delegateProperties', 'm_colorOverlay', 'm_gradientOverlay',
  'm_imageOverlay'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQStyleKitDelegate::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQStyleKitDelegate::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member QPointer<QQStyleKitDelegateProperties>
    QQStyleKitDelegate::m_delegateProperties': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQStyleKitDelegate::m_colorOverlay': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQStyleKitDelegate::m_gradientOverlay': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQStyleKitDelegate::m_imageOverlay': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 14 functions Qt declares: 2 not a gap; 2 leans on
  'QQStyleKitDelegate; 1 leans on 'vtable for QQStyleKitDelegate', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken.

  What to expect
  --------------

  - The C++ QQStyleKitDelegate is created at the first use, not by
    'QQStyleKitDelegate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQStyleKitDelegate.
  - Qt tells when it has removed the C++ QQStyleKitDelegate. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQStyleKitDelegate that has no cute function yet,
    '__init__', 'setDelegateStyle', holds a function that raises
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
  __qt_class__ = 'QQStyleKitDelegate'
  #  The signals Qt declares in QQStyleKitDelegate, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('delegateStyleChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQStyleKitDelegate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_delegateProperties = Field()
  m_colorOverlay = Field()
  m_gradientOverlay = Field()
  m_imageOverlay = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_delegateProperties.GET
  def _getM_delegateProperties(
      self,
  ) -> Optional[QQStyleKitDelegateProperties]:
    """
    Reads Qt's data member 'QPointer<QQStyleKitDelegateProperties>
    QQStyleKitDelegate::m_delegateProperties'.
    """
    #  reads the data member QPointer<QQStyleKitDelegateProperties>
    #      QQStyleKitDelegate::m_delegateProperties
    address = self.uglySide.call(
        'ritual_get_18QQStyleKitDelegate20m_delegateProperties',
    )
    from . import QQStyleKitDelegateProperties
    return QQStyleKitDelegateProperties._cuteAt(address)

  @m_colorOverlay.GET
  def _getM_colorOverlay(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQStyleKitDelegate::m_colorOverlay'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQStyleKitDelegate::m_colorOverlay
    address = self.uglySide.call(
        'ritual_get_18QQStyleKitDelegate14m_colorOverlay',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_gradientOverlay.GET
  def _getM_gradientOverlay(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQStyleKitDelegate::m_gradientOverlay'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQStyleKitDelegate::m_gradientOverlay
    address = self.uglySide.call(
        'ritual_get_18QQStyleKitDelegate17m_gradientOverlay',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_imageOverlay.GET
  def _getM_imageOverlay(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQStyleKitDelegate::m_imageOverlay'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQStyleKitDelegate::m_imageOverlay
    address = self.uglySide.call(
        'ritual_get_18QQStyleKitDelegate14m_imageOverlay',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQStyleKitDelegate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitdelegate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQStyleKitDelegate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQStyleKitDelegate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def delegateStyle(self) -> Optional[QQStyleKitDelegateProperties]:
    """
    Calls Qt's 'QQStyleKitDelegateProperties
    *QQStyleKitDelegate::delegateStyle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitdelegate.html#delegateStyle

    Returns
    -------

    Optional[QQStyleKitDelegateProperties]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQStyleKitDelegateProperties *QQStyleKitDelegate::delegateStyle()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QQStyleKitDelegate13delegateStyleEv',
    )
    from . import QQStyleKitDelegateProperties
    return QQStyleKitDelegateProperties._cuteAt(address)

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
    Qt's 'QQStyleKitDelegate::QQStyleKitDelegate(QQuickItem *parent)': leans
    on 'vtable for QQStyleKitDelegate', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitDelegate.__init__' has no cute function yet. Qt's "
        "'QQStyleKitDelegate::QQStyleKitDelegate(QQuickItem *parent)': "
        "leans on 'vtable for QQStyleKitDelegate', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def delegateStyleChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitDelegate::delegateStyleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitdelegate.html#delegateStyleChanged
    """
    #  void QQStyleKitDelegate::delegateStyleChanged()
    self.uglySide.call(
        'ritual_ZN18QQStyleKitDelegate20delegateStyleChangedEv',
    )

  def updateImplicitSize(self) -> None:
    """
    Calls Qt's 'void QQStyleKitDelegate::updateImplicitSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitdelegate.html#updateImplicitSize
    """
    #  void QQStyleKitDelegate::updateImplicitSize()
    self.uglySide.call('ritual_ZN18QQStyleKitDelegate18updateImplicitSizeEv')

  def maybeCreateColor(self) -> None:
    """
    Calls Qt's 'void QQStyleKitDelegate::maybeCreateColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitdelegate.html#maybeCreateColor
    """
    #  void QQStyleKitDelegate::maybeCreateColor()
    self.uglySide.call('ritual_ZN18QQStyleKitDelegate16maybeCreateColorEv')

  def maybeCreateGradient(self) -> None:
    """
    Calls Qt's 'void QQStyleKitDelegate::maybeCreateGradient()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitdelegate.html#maybeCreateGradient
    """
    #  void QQStyleKitDelegate::maybeCreateGradient()
    self.uglySide.call(
        'ritual_ZN18QQStyleKitDelegate19maybeCreateGradientEv',
    )

  def maybeCreateImage(self) -> None:
    """
    Calls Qt's 'void QQStyleKitDelegate::maybeCreateImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitdelegate.html#maybeCreateImage
    """
    #  void QQStyleKitDelegate::maybeCreateImage()
    self.uglySide.call('ritual_ZN18QQStyleKitDelegate16maybeCreateImageEv')

  @staticmethod
  def setDelegateStyle(*__, **_) -> Never:
    """
    Qt's 'void
    QQStyleKitDelegate::setDelegateStyle(QQStyleKitDelegateProperties
    *delegateStyle)': leans on 'QQStyleKitDelegate::delegateStyleChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQStyleKitDelegate.setDelegateStyle' has no cute function yet. "
        "Qt's 'void "
        "QQStyleKitDelegate::setDelegateStyle(QQStyleKitDelegateProperties "
        "*delegateStyle)': leans on "
        "'QQStyleKitDelegate::delegateStyleChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
