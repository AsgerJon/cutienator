"""
QDeclarativeMapLineProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativepolylinemapitem_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QDeclarativeMapLineProperties to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDeclarativeMapLineProperties(QObject):
  """
  The cute side of Qt's QDeclarativeMapLineProperties: a plain Python object
  standing in front of one C++ QDeclarativeMapLineProperties.

  It is built on the cute 'QObject', as Qt's QDeclarativeMapLineProperties is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDeclarativeMapLineProperties that has a ritual and
  that Python can call so far, 8 names in all: 'metaObject', 'tr', 'color',
  'setColor', 'width', 'setWidth', 'widthChanged', 'colorChanged'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QDeclarativeMapLineProperties that Python can read are attributes, 2 in
  all: 'width_', 'color_'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDeclarativeMapLineProperties::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QDeclarativeMapLineProperties::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QDeclarativeMapLineProperties::qt_qmlMarker_anonymous()': one
    of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QDeclarativeMapLineProperties is created at the first use, not by
    'QDeclarativeMapLineProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDeclarativeMapLineProperties.
  - Qt tells when it has removed the C++ QDeclarativeMapLineProperties. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QDeclarativeMapLineProperties, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QDeclarativeMapLineProperties::QmlIsAnonymous' of Qt, with the
    1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QDeclarativeMapLineProperties::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativeMapLineProperties::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtLocation', 'ritual_ZN29QDeclarativeMapLineProperties2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeclarativeMapLineProperties'
  #  The signals Qt declares in QDeclarativeMapLineProperties, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('widthChanged', 'colorChanged')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeclarativeMapLineProperties, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  width_ = Field()
  color_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width_.GET
  def _getWidth_(self) -> float:
    """
    Reads Qt's data member 'qreal QDeclarativeMapLineProperties::width_'.
    """
    #  reads the data member qreal QDeclarativeMapLineProperties::width_
    return self.uglySide.call(
        'ritual_get_29QDeclarativeMapLineProperties6width_',
    )

  @color_.GET
  def _getColor_(self) -> QColor:
    """
    Reads Qt's data member 'QColor QDeclarativeMapLineProperties::color_' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDeclarativeMapLineProperties. It keeps this
    object alive while it is held.
    """
    #  reads the data member QColor QDeclarativeMapLineProperties::color_
    address = self.uglySide.call(
        'ritual_get_29QDeclarativeMapLineProperties6color_',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QDeclarativeMapLineProperties::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDeclarativeMapLineProperties::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QDeclarativeMapLineProperties10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QDeclarativeMapLineProperties::color() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QDeclarativeMapLineProperties::color() const
    address = self.uglySide.call(
        'ritual_ZNK29QDeclarativeMapLineProperties5colorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def width(self) -> float:
    """
    Calls Qt's 'qreal QDeclarativeMapLineProperties::width() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#width
    """
    #  qreal QDeclarativeMapLineProperties::width() const
    return self.uglySide.call(
        'ritual_ZNK29QDeclarativeMapLineProperties5widthEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width_.SET
  def _setWidth_(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDeclarativeMapLineProperties::width_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('width_', value, int, float)
    #  writes the data member qreal QDeclarativeMapLineProperties::width_
    self.uglySide.call(
        'ritual_set_29QDeclarativeMapLineProperties6width_', value,
    )

  @color_.SET
  def _setColor_(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QDeclarativeMapLineProperties::color_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color_', value, QColor)
    #  writes the data member QColor QDeclarativeMapLineProperties::color_
    self.uglySide.call(
        'ritual_set_29QDeclarativeMapLineProperties6color_',
        self._valueOf(value),
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QDeclarativeMapLineProperties::setColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QDeclarativeMapLineProperties::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN29QDeclarativeMapLineProperties8setColorERK6QColor',
        self._valueOf(color),
    )

  @overload(float)
  def setWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QDeclarativeMapLineProperties::setWidth(qreal width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#setWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QDeclarativeMapLineProperties::setWidth(qreal width)
    self.uglySide.call(
        'ritual_ZN29QDeclarativeMapLineProperties8setWidthEd', width,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QDeclarativeMapLineProperties::QDeclarativeMapLineProperties(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDeclarativeMapLineProperties::QDeclarativeMapLineProperties(QObject
    #      *parent)
    self._noteCreation(
        QDeclarativeMapLineProperties, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN29QDeclarativeMapLinePropertiesC1EP7QObject',
            self._addressOf(parent, 'QObject'),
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

  @overload(float)
  def widthChanged(self, width: float) -> None:
    """
    Calls Qt's 'void QDeclarativeMapLineProperties::widthChanged(qreal
    width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#widthChanged

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QDeclarativeMapLineProperties::widthChanged(qreal width)
    self.uglySide.call(
        'ritual_ZN29QDeclarativeMapLineProperties12widthChangedEd', width,
    )

  @overload(QColor)
  def colorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QDeclarativeMapLineProperties::colorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativemaplineproperties.html#colorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QDeclarativeMapLineProperties::colorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN29QDeclarativeMapLineProperties12colorChangedERK6QColor',
        self._valueOf(color),
    )
