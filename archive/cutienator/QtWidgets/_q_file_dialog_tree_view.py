"""
QFileDialogTreeView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFileDialogTreeView to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QTreeView, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from ..QtGui import QKeyEvent
  from . import QFileDialogPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFileDialogPrivate = WAIT['QFileDialogPrivate']
  QKeyEvent = WAIT['QKeyEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileDialogTreeView(QTreeView):
  """
  The cute side of Qt's QFileDialogTreeView: a plain Python object standing
  in front of one C++ QFileDialogTreeView.

  It is built on the cute 'QTreeView', as Qt's QFileDialogTreeView is built
  on Qt's QTreeView, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFileDialogTreeView that has a ritual and that
  Python can call so far, 3 names in all: 'setFileDialogPrivate', 'sizeHint',
  'keyPressEvent'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QFileDialogTreeView that Python can read are
  attributes, 1 in all: 'd_ptr'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QFileDialogTreeView is created at the first use, not by
    'QFileDialogTreeView(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFileDialogTreeView.
  - Qt tells when it has removed the C++ QFileDialogTreeView. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileDialogTreeView'

  #  What C++ makes a QFileDialogTreeView of, unasked, where a
  #  QFileDialogTreeView is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QFileDialogTreeView is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWidget',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileDialogTreeView, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QFileDialogPrivate]:
    """
    Reads Qt's data member 'QFileDialogPrivate * QFileDialogTreeView::d_ptr'.
    """
    #  reads the data member QFileDialogPrivate * QFileDialogTreeView::d_ptr
    address = self.uglySide.call('ritual_get_19QFileDialogTreeView5d_ptr')
    from . import QFileDialogPrivate
    return QFileDialogPrivate._cuteAt(address)

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QFileDialogTreeView::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogtreeview.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QFileDialogTreeView::sizeHint() const
    ritual = 'ritual_ZNK19QFileDialogTreeView8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QFileDialogTreeView8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QFileDialogPrivate) -> None:
    """
    Writes Qt's data member 'QFileDialogPrivate *
    QFileDialogTreeView::d_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QFileDialogPrivate
    if not isinstance(value, (QFileDialogPrivate, NoneType)):
      raise TypeException('d_ptr', value, QFileDialogPrivate, NoneType)
    #  writes the data member QFileDialogPrivate * QFileDialogTreeView::d_ptr
    self.uglySide.call(
        'ritual_set_19QFileDialogTreeView5d_ptr', self._addressOf(value),
    )

  @overload(QFileDialogPrivate)
  @overload(NoneType)
  def setFileDialogPrivate(
      self,
      d_pointer: Optional[QFileDialogPrivate],
  ) -> None:
    """
    Calls Qt's 'void
    QFileDialogTreeView::setFileDialogPrivate(QFileDialogPrivate
    *d_pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogtreeview.html#setFileDialogPrivate

    Parameters
    ----------

    d_pointer : Optional[QFileDialogPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialogTreeView::setFileDialogPrivate(QFileDialogPrivate
    #      *d_pointer)
    self.uglySide.call(
        'ritual_ZN19QFileDialogTreeView20setFileDialogPrivateEP18QFileDialo'
        'gPrivate',
        self._addressOf(d_pointer),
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

  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget]) -> None:
    """
    Notes what was given, for Qt's
    'QFileDialogTreeView::QFileDialogTreeView(QWidget *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogtreeview.html#QFileDialogTreeView

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFileDialogTreeView::QFileDialogTreeView(QWidget *parent)
    self._noteCreation(QFileDialogTreeView, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QFileDialogTreeViewC1EP7QWidget',
        self._addressOf(parent),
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

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QFileDialogTreeView::keyPressEvent(QKeyEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogtreeview.html#keyPressEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialogTreeView::keyPressEvent(QKeyEvent *e)
    ritual = 'ritual_ZN19QFileDialogTreeView13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QFileDialogTreeView13keyPressEventEP9QKeyEvent')
    self.uglySide.call(ritual, self._addressOf(e))
