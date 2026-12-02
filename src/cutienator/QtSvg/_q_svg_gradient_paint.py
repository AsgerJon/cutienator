"""
QSvgGradientPaint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgpaintserver_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSvgGradientPaint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QSet
from . import QSvgPaintServer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QBrush, QGradient, QPainter, QTransform
  from . import QSvgDocument, QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgDocument = WAIT['QSvgDocument']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgGradientPaint(QSvgPaintServer):
  """
  The cute side of Qt's QSvgGradientPaint: a plain Python object standing in
  front of one C++ QSvgGradientPaint.

  It is built on the cute 'QSvgPaintServer', as Qt's QSvgGradientPaint is
  built on Qt's QSvgPaintServer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgGradientPaint that has a ritual and that Python
  can call so far, 11 names in all: 'type', 'setStopLink', 'stopLink',
  'setTransform', 'qtransform', 'qgradient', 'gradientStopsSet',
  'setGradientStopsSet', 'brush', 'resolveStops', 'resolveStops_helper'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QSvgGradientPaint that Python can
  read are attributes, 4 in all: 'm_transform', 'm_doc', 'm_link',
  'm_gradientStopsSet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgGradientPaint::~QSvgGradientPaint()': the destructor: Python
    never removes a C++ QSvgGradientPaint.

  What has no ritual
  ------------------

  1 of the 13 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QSvgGradientPaint is created at the first use, not by
    'QSvgGradientPaint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgGradientPaint.
  - Each name of Qt's QSvgGradientPaint that has no cute function yet,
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
  __qt_class__ = 'QSvgGradientPaint'

  #  A C++ QSvgGradientPaint Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgGradientPaint'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgGradientPaint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_transform = Field()
  m_doc = Field()
  m_link = Field()
  m_gradientStopsSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transform.GET
  def _getM_transform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QSvgGradientPaint::m_transform' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgGradientPaint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QSvgGradientPaint::m_transform
    address = self.uglySide.call(
        'ritual_get_17QSvgGradientPaint11m_transform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @m_doc.GET
  def _getM_doc(self) -> Optional[QSvgDocument]:
    """
    Reads Qt's data member 'QSvgDocument * QSvgGradientPaint::m_doc'.
    """
    #  reads the data member QSvgDocument * QSvgGradientPaint::m_doc
    address = self.uglySide.call('ritual_get_17QSvgGradientPaint5m_doc')
    from . import QSvgDocument
    return QSvgDocument._cuteAt(address)

  @m_link.GET
  def _getM_link(self) -> str:
    """
    Reads Qt's data member 'QString QSvgGradientPaint::m_link'.
    """
    #  reads the data member QString QSvgGradientPaint::m_link
    return self.uglySide.call('ritual_get_17QSvgGradientPaint6m_link')

  @m_gradientStopsSet.GET
  def _getM_gradientStopsSet(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgGradientPaint::m_gradientStopsSet'.
    """
    #  reads the data member bool QSvgGradientPaint::m_gradientStopsSet
    return self.uglySide.call(
        'ritual_get_17QSvgGradientPaint18m_gradientStopsSet',
    )

  def type(self) -> QSvgPaintServer.Type:
    """
    Calls Qt's 'Type QSvgGradientPaint::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvggradientpaint.html#type

    Returns
    -------

    QSvgPaintServer.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgPaintServer.Type(number)' gives.
    """
    #  Type QSvgGradientPaint::type() const
    ritual = 'ritual_ZNK17QSvgGradientPaint4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSvgGradientPaint4typeEv'
    return QSvgPaintServer.Type(self.uglySide.call(ritual))

  def stopLink(self) -> str:
    """
    Calls Qt's 'QString QSvgGradientPaint::stopLink() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvggradientpaint.html#stopLink

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSvgGradientPaint::stopLink() const
    return self.uglySide.call('ritual_ZNK17QSvgGradientPaint8stopLinkEv')

  def qtransform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QSvgGradientPaint::qtransform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvggradientpaint.html#qtransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QSvgGradientPaint::qtransform() const
    address = self.uglySide.call(
        'ritual_ZNK17QSvgGradientPaint10qtransformEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def gradientStopsSet(self) -> bool:
    """
    Calls Qt's 'bool QSvgGradientPaint::gradientStopsSet() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvggradientpaint.html#gradientStopsSet
    """
    #  bool QSvgGradientPaint::gradientStopsSet() const
    return self.uglySide.call(
        'ritual_ZNK17QSvgGradientPaint16gradientStopsSetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transform.SET
  def _setM_transform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QSvgGradientPaint::m_transform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_transform', value, QTransform)
    #  writes the data member QTransform QSvgGradientPaint::m_transform
    self.uglySide.call(
        'ritual_set_17QSvgGradientPaint11m_transform', self._valueOf(value),
    )

  @m_doc.SET
  def _setM_doc(self, value: QSvgDocument) -> None:
    """
    Writes Qt's data member 'QSvgDocument * QSvgGradientPaint::m_doc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgDocument
    if not isinstance(value, (QSvgDocument, NoneType)):
      raise TypeException('m_doc', value, QSvgDocument, NoneType)
    #  writes the data member QSvgDocument * QSvgGradientPaint::m_doc
    self.uglySide.call(
        'ritual_set_17QSvgGradientPaint5m_doc', self._addressOf(value),
    )

  @m_link.SET
  def _setM_link(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSvgGradientPaint::m_link'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_link', value, str)
    #  writes the data member QString QSvgGradientPaint::m_link
    self.uglySide.call('ritual_set_17QSvgGradientPaint6m_link', value)

  @m_gradientStopsSet.SET
  def _setM_gradientStopsSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgGradientPaint::m_gradientStopsSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gradientStopsSet', value, bool)
    #  writes the data member bool QSvgGradientPaint::m_gradientStopsSet
    self.uglySide.call(
        'ritual_set_17QSvgGradientPaint18m_gradientStopsSet', value,
    )

  @overload(str, QSvgDocument)
  @overload(str, NoneType)
  def setStopLink(self, link: str, doc: Optional[QSvgDocument]) -> None:
    """
    Calls Qt's 'void QSvgGradientPaint::setStopLink(const QString &link,
    QSvgDocument *doc)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvggradientpaint.html#setStopLink

    Parameters
    ----------

    link : str
      Passed on as it is: a QString is made of it for the call.

    doc : Optional[QSvgDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSvgGradientPaint::setStopLink(const QString &link, QSvgDocument
    #      *doc)
    self.uglySide.call(
        'ritual_ZN17QSvgGradientPaint11setStopLinkERK7QStringP12QSvgDocumen'
        't',
        link, self._addressOf(doc),
    )

  @overload(QTransform)
  def setTransform(self, transform: QTransform) -> None:
    """
    Calls Qt's 'void QSvgGradientPaint::setTransform(const QTransform
    &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvggradientpaint.html#setTransform

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QSvgGradientPaint::setTransform(const QTransform &transform)
    self.uglySide.call(
        'ritual_ZN17QSvgGradientPaint12setTransformERK10QTransform',
        self._valueOf(transform),
    )

  @overload(bool)
  def setGradientStopsSet(self, set: bool) -> None:
    """
    Calls Qt's 'void QSvgGradientPaint::setGradientStopsSet(bool set)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvggradientpaint.html#setGradientStopsSet

    Parameters
    ----------

    set : bool
      Passed on as it is.
    """
    #  void QSvgGradientPaint::setGradientStopsSet(bool set)
    self.uglySide.call(
        'ritual_ZN17QSvgGradientPaint19setGradientStopsSetEb', set,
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
    Qt's 'QSvgGradientPaint::QSvgGradientPaint(std::unique_ptr<QGradient>
    grad)': the compiler refuses its ritual as it would be written here: call
    to deleted constructor of 'std::unique_ptr<QGradient>'.
    """
    raise NotImplementedError(
        "'QSvgGradientPaint.__init__' has no cute function yet. Qt's "
        "'QSvgGradientPaint::QSvgGradientPaint(std::unique_ptr<QGradient> "
        "grad)': the compiler refuses its ritual as it would be written "
        "here: call to deleted constructor of 'std::unique_ptr<QGradient>'.")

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

  def qgradient(self) -> Optional[QGradient]:
    """
    Calls Qt's 'QGradient *QSvgGradientPaint::qgradient()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvggradientpaint.html#qgradient

    Returns
    -------

    Optional[QGradient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGradient *QSvgGradientPaint::qgradient()
    address = self.uglySide.call('ritual_ZN17QSvgGradientPaint9qgradientEv')
    from ..QtGui import QGradient
    return QGradient._cuteAt(address)

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def brush(
      self,
      a0: Optional[QPainter],
      a1: Optional[QSvgNode],
      a2: QSvgExtraStates,
  ) -> QBrush:
    """
    Calls Qt's 'QBrush QSvgGradientPaint::brush(QPainter *a0, const QSvgNode
    *a1, QSvgExtraStates &a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvggradientpaint.html#brush

    Parameters
    ----------

    a0 : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a2 : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QSvgGradientPaint::brush(QPainter *a0, const QSvgNode *a1,
    #      QSvgExtraStates &a2)
    ritual = (
        'ritual_ZN17QSvgGradientPaint5brushEP8QPainterPK8QSvgNodeR15QSvgExt'
        'raStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSvgGradientPaint5brushEP8QPainterPK8QSvgNodeR15Q'
          'SvgExtraStates')
    address = self.uglySide.call(
        ritual,
        self._addressOf(a0), self._addressOf(a1), self._addressOf(a2),
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def resolveStops(self) -> None:
    """
    Calls Qt's 'void QSvgGradientPaint::resolveStops()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvggradientpaint.html#resolveStops
    """
    #  void QSvgGradientPaint::resolveStops()
    self.uglySide.call('ritual_ZN17QSvgGradientPaint12resolveStopsEv')

  @overload(QSet[str])
  def resolveStops_helper(self, visited: QSet[str]) -> QSet[str]:
    """
    Calls Qt's 'void QSvgGradientPaint::resolveStops_helper(QSet<QString>
    &visited)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvggradientpaint.html#resolveStops_helper

    Parameters
    ----------

    visited : QSet[str]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QSet[str]
      What Qt left in 'visited', in that order.
    """
    #  void QSvgGradientPaint::resolveStops_helper(QSet<QString> &visited)
    self.uglySide.call(
        'ritual_ZN17QSvgGradientPaint19resolveStops_helperER4QSetI7QStringE',
        self._valueOf(visited),
    )
    return visited
