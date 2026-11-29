"""
QQuickIconImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qquickiconimage_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickIconImagePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtQuick import QQuickImagePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickIconImage


class QQuickIconImagePrivate(QQuickImagePrivate):
  """
  The cute side of Qt's QQuickIconImagePrivate: a plain Python object
  standing in front of one C++ QQuickIconImagePrivate.

  It is built on the cute 'QQuickImagePrivate', as Qt's
  QQuickIconImagePrivate is built on Qt's QQuickImagePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickIconImagePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'updateFillMode',
  'updateDevicePixelRatio'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuickIconImagePrivate that Python can read are attributes, 6 in all:
  'source', 'color', 'icon', 'updatingIcon', 'isThemeIcon',
  'updatingFillMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickIconImage *QQuickIconImagePrivate::q_func() const':
    takes in Python what 'QQuickIconImage *QQuickIconImagePrivate::q_func()'
    takes.
  - Qt's 'QQuickIconImagePrivate::~QQuickIconImagePrivate()': the destructor:
    Python never removes a C++ QQuickIconImagePrivate.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 the compiler refuses code it writes
  itself for the class, where the file stands, and names no line of the
  ritual.

  What to expect
  --------------

  - The C++ QQuickIconImagePrivate is created at the first use, not by
    'QQuickIconImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickIconImagePrivate.
  - Each name of Qt's QQuickIconImagePrivate that has no cute function yet,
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
  __qt_class__ = 'QQuickIconImagePrivate'

  #  A C++ QQuickIconImagePrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickIconImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickIconImagePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  source = Field()
  color = Field()
  icon = Field()
  updatingIcon = Field()
  isThemeIcon = Field()
  updatingFillMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickIconImagePrivate::source' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickIconImagePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QQuickIconImagePrivate::source
    address = self.uglySide.call(
        'ritual_get_22QQuickIconImagePrivate6source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickIconImagePrivate::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickIconImagePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QQuickIconImagePrivate::color
    address = self.uglySide.call('ritual_get_22QQuickIconImagePrivate5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @icon.GET
  def _getIcon(self) -> QThemeIconInfo:
    """
    Reads Qt's data member 'QThemeIconInfo QQuickIconImagePrivate::icon' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickIconImagePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QThemeIconInfo QQuickIconImagePrivate::icon
    address = self.uglySide.call('ritual_get_22QQuickIconImagePrivate4icon')
    from ..QtGui import QThemeIconInfo
    return QThemeIconInfo._cuteInside(address, self)

  @updatingIcon.GET
  def _getUpdatingIcon(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickIconImagePrivate::updatingIcon'.
    """
    #  reads the data member bool QQuickIconImagePrivate::updatingIcon
    return self.uglySide.call(
        'ritual_get_22QQuickIconImagePrivate12updatingIcon',
    )

  @isThemeIcon.GET
  def _getIsThemeIcon(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickIconImagePrivate::isThemeIcon'.
    """
    #  reads the data member bool QQuickIconImagePrivate::isThemeIcon
    return self.uglySide.call(
        'ritual_get_22QQuickIconImagePrivate11isThemeIcon',
    )

  @updatingFillMode.GET
  def _getUpdatingFillMode(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickIconImagePrivate::updatingFillMode'.
    """
    #  reads the data member bool QQuickIconImagePrivate::updatingFillMode
    return self.uglySide.call(
        'ritual_get_22QQuickIconImagePrivate16updatingFillMode',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @updatingIcon.SET
  def _setUpdatingIcon(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickIconImagePrivate::updatingIcon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatingIcon', value, bool)
    #  writes the data member bool QQuickIconImagePrivate::updatingIcon
    self.uglySide.call(
        'ritual_set_22QQuickIconImagePrivate12updatingIcon', value,
    )

  @isThemeIcon.SET
  def _setIsThemeIcon(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickIconImagePrivate::isThemeIcon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isThemeIcon', value, bool)
    #  writes the data member bool QQuickIconImagePrivate::isThemeIcon
    self.uglySide.call(
        'ritual_set_22QQuickIconImagePrivate11isThemeIcon', value,
    )

  @updatingFillMode.SET
  def _setUpdatingFillMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickIconImagePrivate::updatingFillMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatingFillMode', value, bool)
    #  writes the data member bool QQuickIconImagePrivate::updatingFillMode
    self.uglySide.call(
        'ritual_set_22QQuickIconImagePrivate16updatingFillMode', value,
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
    Qt's 'QQuickIconImagePrivate::QQuickIconImagePrivate()': the compiler
    refuses code it writes itself for the class, where the file stands, and
    names no line of the ritual: call to deleted constructor of
    'std::unique_ptr<QIconLoaderEngineEntry>'.
    """
    raise NotImplementedError(
        "'QQuickIconImagePrivate.__init__' has no cute function yet. Qt's "
        "'QQuickIconImagePrivate::QQuickIconImagePrivate()': the compiler "
        "refuses code it writes itself for the class, where the file "
        "stands, and names no line of the ritual: call to deleted "
        "constructor of 'std::unique_ptr<QIconLoaderEngineEntry>'.")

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

  def q_func(self) -> Optional[QQuickIconImage]:
    """
    Calls Qt's 'QQuickIconImage *QQuickIconImagePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickiconimageprivate.html#q_func

    Returns
    -------

    Optional[QQuickIconImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickIconImage *QQuickIconImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickIconImagePrivate6q_funcEv',
    )
    from . import QQuickIconImage
    return QQuickIconImage._cuteAt(address)

  def updateFillMode(self) -> None:
    """
    Calls Qt's 'void QQuickIconImagePrivate::updateFillMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconimageprivate.html#updateFillMode
    """
    #  void QQuickIconImagePrivate::updateFillMode()
    self.uglySide.call('ritual_ZN22QQuickIconImagePrivate14updateFillModeEv')

  @overload(float)
  def updateDevicePixelRatio(self, targetDevicePixelRatio: float) -> bool:
    """
    Calls Qt's 'bool QQuickIconImagePrivate::updateDevicePixelRatio(qreal
    targetDevicePixelRatio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickiconimageprivate.html#updateDevicePixelRatio

    Parameters
    ----------

    targetDevicePixelRatio : float
      Passed on as it is.
    """
    #  bool QQuickIconImagePrivate::updateDevicePixelRatio(qreal
    #      targetDevicePixelRatio)
    ritual = 'ritual_ZN22QQuickIconImagePrivate22updateDevicePixelRatioEd'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickIconImagePrivate22updateDevicePixelRatioEd')
    return self.uglySide.call(ritual, targetDevicePixelRatio)
