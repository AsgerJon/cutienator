"""
qdesigner_internal::Connection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::Connection to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QPoint, QRect
  from ..QtGui import QPainter, QPixmap, QRegion
  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QPainter = WAIT['QPainter']
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Connection(qdesigner_internal.CETypes):
  """
  The cute side of Qt's qdesigner_internal::Connection: a plain Python object
  standing in front of one C++ qdesigner_internal::Connection.

  It is built on the cute 'qdesigner_internal::CETypes', as Qt's
  qdesigner_internal::Connection is built on Qt's
  qdesigner_internal::CETypes, and has everything that class has.

  C++ hands a qdesigner_internal::Connection around as a copy, so every C++
  qdesigner_internal::Connection behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::Connection that has a ritual and
  that Python can call so far, 28 names in all: 'object', 'widget',
  'endPointPos', 'endPointRect', 'setEndPoint', 'isVisible',
  'updateVisibility', 'setVisible', 'region', 'contains', 'paint', 'update',
  'checkWidgets', 'label', 'setLabel', 'labelRect', 'labelPixmap', 'edit',
  'inserted', 'removed', 'setSource', 'setTarget', 'updateKneeList',
  'trimLine', 'updatePixmap', 'labelDir', 'ground', 'groundRect'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::Connection that Python can read are attributes, 14 in
  all: 'm_source_pos', 'm_target_pos', 'm_source', 'm_target', 'm_knee_list',
  'm_arrow_head', 'm_edit', 'm_source_label', 'm_target_label',
  'm_source_label_pm', 'm_target_label_pm', 'm_source_rect', 'm_target_rect',
  'm_visible'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::Connection::~Connection()': the destructor:
    Python removes its C++ qdesigner_internal::Connection by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ qdesigner_internal::Connection is created at the first use, not
    by 'qdesigner_internal::Connection(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::Connection back gives a copy the
    ritual made for Python, in a new cute qdesigner_internal::Connection.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::Connection'

  #  A C++ qdesigner_internal::Connection Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_Connection'

  #  The functions Qt calls itself that qdesigner_internal::Connection is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'updateVisibility': (
          ('_ZN18qdesigner_internal10Connection16updateVisibilityEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'region': (
          ('_ZNK18qdesigner_internal10Connection6regionEv',
           ('address', 'value', 'QtGui:QRegion'),
           ()),
      ),
      'paint': (
          ('_ZNK18qdesigner_internal10Connection5paintEP8QPainter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
           )),
      ),
      'inserted': (
          ('_ZN18qdesigner_internal10Connection8insertedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'removed': (
          ('_ZN18qdesigner_internal10Connection7removedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Qt's '~qdesigner_internal::Connection()'. Naming it makes this a value
  #  class: Python owns every C++ qdesigner_internal::Connection behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18qdesigner_internal10ConnectionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::Connection, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_source_pos = Field()
  m_target_pos = Field()
  m_source = Field()
  m_target = Field()
  m_knee_list = Field()
  m_arrow_head = Field()
  m_edit = Field()
  m_source_label = Field()
  m_target_label = Field()
  m_source_label_pm = Field()
  m_target_label_pm = Field()
  m_source_rect = Field()
  m_target_rect = Field()
  m_visible = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source_pos.GET
  def _getM_source_pos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    qdesigner_internal::Connection::m_source_pos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::Connection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint
    #      qdesigner_internal::Connection::m_source_pos
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection12m_source_pos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_target_pos.GET
  def _getM_target_pos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    qdesigner_internal::Connection::m_target_pos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::Connection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint
    #      qdesigner_internal::Connection::m_target_pos
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection12m_target_pos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_source.GET
  def _getM_source(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    qdesigner_internal::Connection::m_source'.
    """
    #  reads the data member QObject *
    #      qdesigner_internal::Connection::m_source
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection8m_source',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_target.GET
  def _getM_target(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    qdesigner_internal::Connection::m_target'.
    """
    #  reads the data member QObject *
    #      qdesigner_internal::Connection::m_target
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection8m_target',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_knee_list.GET
  def _getM_knee_list(self) -> QList[QPoint]:
    """
    Reads Qt's data member 'QList<QPoint>
    qdesigner_internal::Connection::m_knee_list' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::Connection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QPoint>
    #      qdesigner_internal::Connection::m_knee_list
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection11m_knee_list',
    )
    from ..QtCore import QPoint
    return QList[QPoint]._cuteInside(address, self)

  @m_arrow_head.GET
  def _getM_arrow_head(self) -> QPolygonF:
    """
    Reads Qt's data member 'QPolygonF
    qdesigner_internal::Connection::m_arrow_head' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::Connection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPolygonF
    #      qdesigner_internal::Connection::m_arrow_head
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection12m_arrow_head',
    )
    from ..QtGui import QPolygonF
    return QPolygonF._cuteInside(address, self)

  @m_edit.GET
  def _getM_edit(self) -> Optional[qdesigner_internal.ConnectionEdit]:
    """
    Reads Qt's data member 'qdesigner_internal::ConnectionEdit *
    qdesigner_internal::Connection::m_edit'.
    """
    #  reads the data member ConnectionEdit *
    #      qdesigner_internal::Connection::m_edit
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection6m_edit',
    )
    return qdesigner_internal.ConnectionEdit._cuteAt(address)

  @m_source_label.GET
  def _getM_source_label(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::Connection::m_source_label'.
    """
    #  reads the data member QString
    #      qdesigner_internal::Connection::m_source_label
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection14m_source_label',
    )

  @m_target_label.GET
  def _getM_target_label(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::Connection::m_target_label'.
    """
    #  reads the data member QString
    #      qdesigner_internal::Connection::m_target_label
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection14m_target_label',
    )

  @m_source_label_pm.GET
  def _getM_source_label_pm(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap
    qdesigner_internal::Connection::m_source_label_pm' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::Connection. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPixmap
    #      qdesigner_internal::Connection::m_source_label_pm
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection17m_source_label_pm',
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_target_label_pm.GET
  def _getM_target_label_pm(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap
    qdesigner_internal::Connection::m_target_label_pm' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::Connection. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPixmap
    #      qdesigner_internal::Connection::m_target_label_pm
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection17m_target_label_pm',
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_source_rect.GET
  def _getM_source_rect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    qdesigner_internal::Connection::m_source_rect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::Connection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect
    #      qdesigner_internal::Connection::m_source_rect
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection13m_source_rect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_target_rect.GET
  def _getM_target_rect(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    qdesigner_internal::Connection::m_target_rect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::Connection. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect
    #      qdesigner_internal::Connection::m_target_rect
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection13m_target_rect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool qdesigner_internal::Connection::m_visible'.
    """
    #  reads the data member bool qdesigner_internal::Connection::m_visible
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal10Connection9m_visible',
    )

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def object(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *qdesigner_internal::Connection::object(EndPoint::Type type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#object

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *qdesigner_internal::Connection::object(EndPoint::Type type)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection6objectENS_7CETypes8EndP'
        'oint4TypeE',
        type.value,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def widget(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget
    *qdesigner_internal::Connection::widget(EndPoint::Type type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#widget

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *qdesigner_internal::Connection::widget(EndPoint::Type type)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection6widgetENS_7CETypes8EndP'
        'oint4TypeE',
        type.value,
    )
    from ..QtWidgets import QWidget
    return QWidget._cuteAt(address)

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def endPointPos(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> QPoint:
    """
    Calls Qt's 'QPoint
    qdesigner_internal::Connection::endPointPos(EndPoint::Type type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#endPointPos

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint qdesigner_internal::Connection::endPointPos(EndPoint::Type
    #      type) const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection11endPointPosENS_7CEType'
        's8EndPoint4TypeE',
        type.value,
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def endPointRect(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> QRect:
    """
    Calls Qt's 'QRect
    qdesigner_internal::Connection::endPointRect(EndPoint::Type a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#endPointRect

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect qdesigner_internal::Connection::endPointRect(EndPoint::Type a0)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection12endPointRectENS_7CETyp'
        'es8EndPoint4TypeE',
        type.value,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::Connection::isVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#isVisible
    """
    #  bool qdesigner_internal::Connection::isVisible() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection9isVisibleEv',
    )

  def region(self) -> QRegion:
    """
    Calls Qt's 'QRegion qdesigner_internal::Connection::region() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#region

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion qdesigner_internal::Connection::region() const
    ritual = 'ritual_ZNK18qdesigner_internal10Connection6regionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18qdesigner_internal10Connection6regionEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  @overload(QPoint)
  def contains(self, pos: QPoint) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::Connection::contains(const QPoint
    &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#contains

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool qdesigner_internal::Connection::contains(const QPoint &pos) const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection8containsERK6QPoint',
        self._valueOf(pos),
    )

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def label(self, type: qdesigner_internal.CETypes.EndPoint.Type) -> str:
    """
    Calls Qt's 'QString qdesigner_internal::Connection::label(EndPoint::Type
    type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#label

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::Connection::label(EndPoint::Type type)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection5labelENS_7CETypes8EndPo'
        'int4TypeE',
        type.value,
    )

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def labelRect(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> QRect:
    """
    Calls Qt's 'QRect
    qdesigner_internal::Connection::labelRect(EndPoint::Type type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#labelRect

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect qdesigner_internal::Connection::labelRect(EndPoint::Type type)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection9labelRectENS_7CETypes8E'
        'ndPoint4TypeE',
        type.value,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def labelPixmap(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap
    qdesigner_internal::Connection::labelPixmap(EndPoint::Type type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#labelPixmap

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap qdesigner_internal::Connection::labelPixmap(EndPoint::Type
    #      type) const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection11labelPixmapENS_7CEType'
        's8EndPoint4TypeE',
        type.value,
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  def edit(self) -> Optional[qdesigner_internal.ConnectionEdit]:
    """
    Calls Qt's 'ConnectionEdit *qdesigner_internal::Connection::edit()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#edit

    Returns
    -------

    Optional[qdesigner_internal.ConnectionEdit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ConnectionEdit *qdesigner_internal::Connection::edit() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection4editEv',
    )
    return qdesigner_internal.ConnectionEdit._cuteAt(address)

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def labelDir(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> qdesigner_internal.CETypes.LineDir:
    """
    Calls Qt's 'LineDir
    qdesigner_internal::Connection::labelDir(EndPoint::Type type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#labelDir

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    Returns
    -------

    qdesigner_internal.CETypes.LineDir
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'qdesigner_internal.CETypes.LineDir(number)' gives.
    """
    #  LineDir qdesigner_internal::Connection::labelDir(EndPoint::Type type)
    #      const
    return qdesigner_internal.CETypes.LineDir(self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection8labelDirENS_7CETypes8En'
        'dPoint4TypeE',
        type.value,
    ))

  def ground(self) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::Connection::ground() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#ground
    """
    #  bool qdesigner_internal::Connection::ground() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection6groundEv',
    )

  def groundRect(self) -> QRect:
    """
    Calls Qt's 'QRect qdesigner_internal::Connection::groundRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#groundRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect qdesigner_internal::Connection::groundRect() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection10groundRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source_pos.SET
  def _setM_source_pos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    qdesigner_internal::Connection::m_source_pos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_source_pos', value, QPoint)
    #  writes the data member QPoint
    #      qdesigner_internal::Connection::m_source_pos
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection12m_source_pos',
        self._valueOf(value),
    )

  @m_target_pos.SET
  def _setM_target_pos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    qdesigner_internal::Connection::m_target_pos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_target_pos', value, QPoint)
    #  writes the data member QPoint
    #      qdesigner_internal::Connection::m_target_pos
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection12m_target_pos',
        self._valueOf(value),
    )

  @m_source.SET
  def _setM_source(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    qdesigner_internal::Connection::m_source'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_source', value, QObject, NoneType)
    #  writes the data member QObject *
    #      qdesigner_internal::Connection::m_source
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection8m_source',
        self._addressOf(value, 'QObject'),
    )

  @m_target.SET
  def _setM_target(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    qdesigner_internal::Connection::m_target'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_target', value, QObject, NoneType)
    #  writes the data member QObject *
    #      qdesigner_internal::Connection::m_target
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection8m_target',
        self._addressOf(value, 'QObject'),
    )

  @m_knee_list.SET
  def _setM_knee_list(self, value: QList[QPoint]) -> None:
    """
    Writes Qt's data member 'QList<QPoint>
    qdesigner_internal::Connection::m_knee_list'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if isinstance(value, (list, tuple)):
      value = QList[QPoint](value)
    if not isinstance(value, QList[QPoint]):
      raise TypeException('m_knee_list', value, QList[QPoint])
    #  writes the data member QList<QPoint>
    #      qdesigner_internal::Connection::m_knee_list
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection11m_knee_list',
        self._valueOf(value),
    )

  @m_arrow_head.SET
  def _setM_arrow_head(self, value: QPolygonF) -> None:
    """
    Writes Qt's data member 'QPolygonF
    qdesigner_internal::Connection::m_arrow_head'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPolygonF
    if not isinstance(value, QPolygonF):
      raise TypeException('m_arrow_head', value, QPolygonF)
    #  writes the data member QPolygonF
    #      qdesigner_internal::Connection::m_arrow_head
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection12m_arrow_head',
        self._valueOf(value),
    )

  @m_edit.SET
  def _setM_edit(self, value: qdesigner_internal.ConnectionEdit) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::ConnectionEdit *
    qdesigner_internal::Connection::m_edit'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (qdesigner_internal.ConnectionEdit, NoneType)):
      raise TypeException(
          'm_edit', value, qdesigner_internal.ConnectionEdit, NoneType)
    #  writes the data member ConnectionEdit *
    #      qdesigner_internal::Connection::m_edit
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection6m_edit',
        self._addressOf(value),
    )

  @m_source_label.SET
  def _setM_source_label(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::Connection::m_source_label'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_source_label', value, str)
    #  writes the data member QString
    #      qdesigner_internal::Connection::m_source_label
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection14m_source_label', value,
    )

  @m_target_label.SET
  def _setM_target_label(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::Connection::m_target_label'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_target_label', value, str)
    #  writes the data member QString
    #      qdesigner_internal::Connection::m_target_label
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection14m_target_label', value,
    )

  @m_source_label_pm.SET
  def _setM_source_label_pm(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap
    qdesigner_internal::Connection::m_source_label_pm'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_source_label_pm', value, QPixmap)
    #  writes the data member QPixmap
    #      qdesigner_internal::Connection::m_source_label_pm
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection17m_source_label_pm',
        self._valueOf(value),
    )

  @m_target_label_pm.SET
  def _setM_target_label_pm(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap
    qdesigner_internal::Connection::m_target_label_pm'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_target_label_pm', value, QPixmap)
    #  writes the data member QPixmap
    #      qdesigner_internal::Connection::m_target_label_pm
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection17m_target_label_pm',
        self._valueOf(value),
    )

  @m_source_rect.SET
  def _setM_source_rect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    qdesigner_internal::Connection::m_source_rect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_source_rect', value, QRect)
    #  writes the data member QRect
    #      qdesigner_internal::Connection::m_source_rect
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection13m_source_rect',
        self._valueOf(value),
    )

  @m_target_rect.SET
  def _setM_target_rect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    qdesigner_internal::Connection::m_target_rect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_target_rect', value, QRect)
    #  writes the data member QRect
    #      qdesigner_internal::Connection::m_target_rect
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection13m_target_rect',
        self._valueOf(value),
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool qdesigner_internal::Connection::m_visible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool qdesigner_internal::Connection::m_visible
    self.uglySide.call(
        'ritual_set_18qdesigner_internal10Connection9m_visible', value,
    )

  @overload(qdesigner_internal.CETypes.EndPoint.Type, QObject, QPoint)
  @overload(qdesigner_internal.CETypes.EndPoint.Type, NoneType, QPoint)
  def setEndPoint(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
      w: Optional[QObject],
      pos: QPoint,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::Connection::setEndPoint(EndPoint::Type type, QObject
    *w, const QPoint &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#setEndPoint

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    w : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void qdesigner_internal::Connection::setEndPoint(EndPoint::Type type,
    #      QObject *w, const QPoint &pos)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection11setEndPointENS_7CETypes'
        '8EndPoint4TypeEP7QObjectRK6QPoint',
        type.value, self._addressOf(w, 'QObject'), self._valueOf(pos),
    )

  @overload(bool)
  def setVisible(self, b: bool) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::setVisible(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#setVisible

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void qdesigner_internal::Connection::setVisible(bool b)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection10setVisibleEb', b,
    )

  @overload(qdesigner_internal.CETypes.EndPoint.Type, str)
  def setLabel(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
      text: str,
  ) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::setLabel(EndPoint::Type
    type, const QString &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#setLabel

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::Connection::setLabel(EndPoint::Type type,
    #      const QString &text)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection8setLabelENS_7CETypes8End'
        'Point4TypeERK7QString',
        type.value, text,
    )

  @overload(QObject, QPoint)
  @overload(NoneType, QPoint)
  def setSource(self, source: Optional[QObject], pos: QPoint) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::setSource(QObject
    *source, const QPoint &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#setSource

    Parameters
    ----------

    source : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void qdesigner_internal::Connection::setSource(QObject *source, const
    #      QPoint &pos)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection9setSourceEP7QObjectRK6QP'
        'oint',
        self._addressOf(source, 'QObject'), self._valueOf(pos),
    )

  @overload(QObject, QPoint)
  @overload(NoneType, QPoint)
  def setTarget(self, target: Optional[QObject], pos: QPoint) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::setTarget(QObject
    *target, const QPoint &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#setTarget

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void qdesigner_internal::Connection::setTarget(QObject *target, const
    #      QPoint &pos)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection9setTargetEP7QObjectRK6QP'
        'oint',
        self._addressOf(target, 'QObject'), self._valueOf(pos),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Connection:
    """
    Gives a new qdesigner_internal::Connection made by Qt's copy constructor:
    a C++ qdesigner_internal::Connection of its own, which Python owns,
    holding what this one holds.
    """
    return Connection(self)

  def __deepcopy__(self, memo: dict) -> Connection:
    """As '__copy__': C++ copies a qdesigner_internal::Connection whole."""
    return Connection(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['qdesigner_internal.ConnectionEdit'])
  @overload(NoneType)
  def __init__(
      self,
      edit: Optional[qdesigner_internal.ConnectionEdit],
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::Connection::Connection(ConnectionEdit *edit)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#Connection

    Parameters
    ----------

    edit : Optional[qdesigner_internal.ConnectionEdit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::Connection::Connection(ConnectionEdit *edit)
    self._noteCreation(Connection, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal10ConnectionC1EPNS_14ConnectionEditE',
        self._addressOf(edit),
    ))

  @overload(WAIT['qdesigner_internal.ConnectionEdit'], QObject, QObject)
  @overload(WAIT['qdesigner_internal.ConnectionEdit'], QObject, NoneType)
  @overload(WAIT['qdesigner_internal.ConnectionEdit'], NoneType, QObject)
  @overload(WAIT['qdesigner_internal.ConnectionEdit'], NoneType, NoneType)
  @overload(NoneType, QObject, QObject)
  @overload(NoneType, QObject, NoneType)
  @overload(NoneType, NoneType, QObject)
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      edit: Optional[qdesigner_internal.ConnectionEdit],
      source: Optional[QObject],
      target: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::Connection::Connection(ConnectionEdit *edit, QObject
    *source, QObject *target)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#Connection

    Parameters
    ----------

    edit : Optional[qdesigner_internal.ConnectionEdit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::Connection::Connection(ConnectionEdit *edit,
    #      QObject *source, QObject *target)
    self._noteCreation(Connection, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal10ConnectionC1EPNS_14ConnectionEditEP'
        '7QObjectS4_',
        self._addressOf(edit), self._addressOf(source, 'QObject'),
        self._addressOf(target, 'QObject'),
    ))

  @overload(THIS)
  def __init__(self, other: Connection) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::Connection::Connection(const
    qdesigner_internal::Connection &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#Connection

    Parameters
    ----------

    other : Connection
      Passed on as a value: Qt reads the C++ qdesigner_internal::Connection,
      which stays Python's own.
    """
    #  qdesigner_internal::Connection::Connection(const
    #      qdesigner_internal::Connection &other)
    self._noteCreation(Connection, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18qdesigner_internal10ConnectionC1ERKS0_',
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

  def updateVisibility(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::updateVisibility()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html
    """
    #  void qdesigner_internal::Connection::updateVisibility()
    ritual = 'ritual_ZN18qdesigner_internal10Connection16updateVisibilityEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal10Connection16updateVisibilityE'
          'v')
    self.uglySide.call(ritual)

  @overload(QPainter)
  @overload(NoneType)
  def paint(self, p: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::paint(QPainter *p)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#paint

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::Connection::paint(QPainter *p) const
    ritual = 'ritual_ZNK18qdesigner_internal10Connection5paintEP8QPainter'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18qdesigner_internal10Connection5paintEP8QPainter')
    self.uglySide.call(ritual, self._addressOf(p))

  @overload()
  @overload(bool)
  def update(self, update_widgets: bool = True) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::update(bool
    update_widgets) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#update

    Parameters
    ----------

    update_widgets : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void qdesigner_internal::Connection::update(bool update_widgets) const
    self.uglySide.call(
        'ritual_ZNK18qdesigner_internal10Connection6updateEb',
        update_widgets,
    )

  def checkWidgets(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::checkWidgets()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#checkWidgets
    """
    #  void qdesigner_internal::Connection::checkWidgets()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection12checkWidgetsEv',
    )

  def inserted(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::inserted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#inserted
    """
    #  void qdesigner_internal::Connection::inserted()
    ritual = 'ritual_ZN18qdesigner_internal10Connection8insertedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18qdesigner_internal10Connection8insertedEv'
    self.uglySide.call(ritual)

  def removed(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::removed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#removed
    """
    #  void qdesigner_internal::Connection::removed()
    ritual = 'ritual_ZN18qdesigner_internal10Connection7removedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18qdesigner_internal10Connection7removedEv'
    self.uglySide.call(ritual)

  def updateKneeList(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::updateKneeList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#updateKneeList
    """
    #  void qdesigner_internal::Connection::updateKneeList()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection14updateKneeListEv',
    )

  def trimLine(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::Connection::trimLine()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#trimLine
    """
    #  void qdesigner_internal::Connection::trimLine()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection8trimLineEv',
    )

  @overload(qdesigner_internal.CETypes.EndPoint.Type)
  def updatePixmap(
      self,
      type: qdesigner_internal.CETypes.EndPoint.Type,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::Connection::updatePixmap(EndPoint::Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-connection.html#updatePixmap

    Parameters
    ----------

    type : qdesigner_internal.CETypes.EndPoint.Type
      Passed on as its number.
    """
    #  void qdesigner_internal::Connection::updatePixmap(EndPoint::Type type)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal10Connection12updatePixmapENS_7CEType'
        's8EndPoint4TypeE',
        type.value,
    )
