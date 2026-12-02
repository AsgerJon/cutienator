"""
QQuickTableViewHoverHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTableViewHoverHandler to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QQuickHoverHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QEventPoint, QPointerEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QPointerEvent = WAIT['QPointerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTableViewHoverHandler(QQuickHoverHandler):
  """
  The cute side of Qt's QQuickTableViewHoverHandler: a plain Python object
  standing in front of one C++ QQuickTableViewHoverHandler.

  It is built on the cute 'QQuickHoverHandler', as Qt's
  QQuickTableViewHoverHandler is built on Qt's QQuickHoverHandler, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTableViewHoverHandler that has a ritual and
  that Python can call so far, 3 names in all: 'metaObject',
  'isHoveringGrid', 'handleEventPoint'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QQuickTableViewHoverHandler that Python can read are
  attributes, 2 in all: 'm_row', 'm_column'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTableViewHoverHandler::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuickTableViewHoverHandler::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QQuickTableViewHoverHandler.

  What to expect
  --------------

  - The C++ QQuickTableViewHoverHandler is created at the first use, not by
    'QQuickTableViewHoverHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTableViewHoverHandler.
  - Qt tells when it has removed the C++ QQuickTableViewHoverHandler. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickTableViewHoverHandler that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTableViewHoverHandler'

  #  A C++ QQuickTableViewHoverHandler Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTableViewHoverHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTableViewHoverHandler, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_row = Field()
  m_column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_row.GET
  def _getM_row(self) -> int:
    """
    Reads Qt's data member 'int QQuickTableViewHoverHandler::m_row'.
    """
    #  reads the data member int QQuickTableViewHoverHandler::m_row
    return self.uglySide.call(
        'ritual_get_27QQuickTableViewHoverHandler5m_row',
    )

  @m_column.GET
  def _getM_column(self) -> int:
    """
    Reads Qt's data member 'int QQuickTableViewHoverHandler::m_column'.
    """
    #  reads the data member int QQuickTableViewHoverHandler::m_column
    return self.uglySide.call(
        'ritual_get_27QQuickTableViewHoverHandler8m_column',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickTableViewHoverHandler::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewhoverhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTableViewHoverHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QQuickTableViewHoverHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isHoveringGrid(self) -> bool:
    """
    Calls Qt's 'bool QQuickTableViewHoverHandler::isHoveringGrid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewhoverhandler.html#isHoveringGrid
    """
    #  bool QQuickTableViewHoverHandler::isHoveringGrid() const
    return self.uglySide.call(
        'ritual_ZNK27QQuickTableViewHoverHandler14isHoveringGridEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_row.SET
  def _setM_row(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTableViewHoverHandler::m_row'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_row', value, int)
    #  writes the data member int QQuickTableViewHoverHandler::m_row
    self.uglySide.call(
        'ritual_set_27QQuickTableViewHoverHandler5m_row', value,
    )

  @m_column.SET
  def _setM_column(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTableViewHoverHandler::m_column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_column', value, int)
    #  writes the data member int QQuickTableViewHoverHandler::m_column
    self.uglySide.call(
        'ritual_set_27QQuickTableViewHoverHandler8m_column', value,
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
    'QQuickTableViewHoverHandler::QQuickTableViewHoverHandler(QQuickTableView
    *view)': leans on
    'QQuickTableViewHoverHandler::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTableViewHoverHandler.__init__' has no cute function yet. "
        "Qt's "
        "'QQuickTableViewHoverHandler::QQuickTableViewHoverHandler(QQuickTab"
        "leView *view)': leans on "
        "'QQuickTableViewHoverHandler::qt_metacall(QMetaObject::Call, int, "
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

  @overload(QPointerEvent, QEventPoint)
  @overload(NoneType, QEventPoint)
  def handleEventPoint(
      self,
      event: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickTableViewHoverHandler::handleEventPoint(QPointerEvent *event,
    QEventPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewhoverhandler.html#handleEventPoint

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQuickTableViewHoverHandler::handleEventPoint(QPointerEvent
    #      *event, QEventPoint &point)
    ritual = (
        'ritual_ZN27QQuickTableViewHoverHandler16handleEventPointEP13QPoint'
        'erEventR11QEventPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickTableViewHoverHandler16handleEventPointEP13'
          'QPointerEventR11QEventPoint')
    self.uglySide.call(
        ritual, self._addressOf(event), self._addressOf(point),
    )
