"""
QFileDialogComboBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFileDialogComboBox to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QComboBox, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QPaintEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintEvent = WAIT['QPaintEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileDialogComboBox(QComboBox):
  """
  The cute side of Qt's QFileDialogComboBox: a plain Python object standing
  in front of one C++ QFileDialogComboBox.

  It is built on the cute 'QComboBox', as Qt's QFileDialogComboBox is built
  on Qt's QComboBox, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFileDialogComboBox that has a ritual and that
  Python can call so far, 4 names in all: 'showPopup', 'setHistory',
  'history', 'paintEvent'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QFileDialogComboBox that Python can
  read are attributes, 3 in all: 'urlModel', 'd_ptr', 'm_history'; see the
  section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 leans on 'vtable for QUrlModel', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken.

  What to expect
  --------------

  - The C++ QFileDialogComboBox is created at the first use, not by
    'QFileDialogComboBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFileDialogComboBox.
  - Qt tells when it has removed the C++ QFileDialogComboBox. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QFileDialogComboBox that has no cute function yet,
    'setFileDialogPrivate', holds a function that raises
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
  __qt_class__ = 'QFileDialogComboBox'

  #  What C++ makes a QFileDialogComboBox of, unasked, where a
  #  QFileDialogComboBox is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QFileDialogComboBox is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QWidget',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileDialogComboBox, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  urlModel = Field()
  d_ptr = Field()
  m_history = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @urlModel.GET
  def _getUrlModel(self) -> Optional[QUrlModel]:
    """
    Reads Qt's data member 'QUrlModel * QFileDialogComboBox::urlModel'.
    """
    #  reads the data member QUrlModel * QFileDialogComboBox::urlModel
    address = self.uglySide.call('ritual_get_19QFileDialogComboBox8urlModel')
    from . import QUrlModel
    return QUrlModel._cuteAt(address)

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QFileDialogPrivate]:
    """
    Reads Qt's data member 'QFileDialogPrivate * QFileDialogComboBox::d_ptr'.
    """
    #  reads the data member QFileDialogPrivate * QFileDialogComboBox::d_ptr
    address = self.uglySide.call('ritual_get_19QFileDialogComboBox5d_ptr')
    from . import QFileDialogPrivate
    return QFileDialogPrivate._cuteAt(address)

  @m_history.GET
  def _getM_history(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QFileDialogComboBox::m_history' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileDialogComboBox. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QFileDialogComboBox::m_history
    address = self.uglySide.call(
        'ritual_get_19QFileDialogComboBox9m_history',
    )
    return QStringList._cuteInside(address, self)

  def history(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileDialogComboBox::history() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogcombobox.html#history

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileDialogComboBox::history() const
    address = self.uglySide.call('ritual_ZNK19QFileDialogComboBox7historyEv')
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @urlModel.SET
  def _setUrlModel(self, value: QUrlModel) -> None:
    """
    Writes Qt's data member 'QUrlModel * QFileDialogComboBox::urlModel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QUrlModel
    if not isinstance(value, (QUrlModel, NoneType)):
      raise TypeException('urlModel', value, QUrlModel, NoneType)
    #  writes the data member QUrlModel * QFileDialogComboBox::urlModel
    self.uglySide.call(
        'ritual_set_19QFileDialogComboBox8urlModel', self._addressOf(value),
    )

  @d_ptr.SET
  def _setD_ptr(self, value: QFileDialogPrivate) -> None:
    """
    Writes Qt's data member 'QFileDialogPrivate *
    QFileDialogComboBox::d_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QFileDialogPrivate
    if not isinstance(value, (QFileDialogPrivate, NoneType)):
      raise TypeException('d_ptr', value, QFileDialogPrivate, NoneType)
    #  writes the data member QFileDialogPrivate * QFileDialogComboBox::d_ptr
    self.uglySide.call(
        'ritual_set_19QFileDialogComboBox5d_ptr', self._addressOf(value),
    )

  @m_history.SET
  def _setM_history(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QFileDialogComboBox::m_history'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_history', value, QStringList)
    #  writes the data member QStringList QFileDialogComboBox::m_history
    self.uglySide.call(
        'ritual_set_19QFileDialogComboBox9m_history', self._valueOf(value),
    )

  @overload(QStringList)
  def setHistory(self, paths: QStringList) -> None:
    """
    Calls Qt's 'void QFileDialogComboBox::setHistory(const QStringList
    &paths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogcombobox.html#setHistory

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileDialogComboBox::setHistory(const QStringList &paths)
    self.uglySide.call(
        'ritual_ZN19QFileDialogComboBox10setHistoryERK5QListI7QStringE',
        self._valueOf(paths),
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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Notes what was given, for Qt's
    'QFileDialogComboBox::QFileDialogComboBox(QWidget *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogcombobox.html#QFileDialogComboBox

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QFileDialogComboBox::QFileDialogComboBox(QWidget *parent)
    self._noteCreation(QFileDialogComboBox, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QFileDialogComboBoxC1EP7QWidget',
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

  def showPopup(self) -> None:
    """
    Calls Qt's 'void QFileDialogComboBox::showPopup()'.

    Qt's own words: https://doc.qt.io/qt-6/qfiledialogcombobox.html#showPopup
    """
    #  void QFileDialogComboBox::showPopup()
    ritual = 'ritual_ZN19QFileDialogComboBox9showPopupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QFileDialogComboBox9showPopupEv'
    self.uglySide.call(ritual)

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, a0: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QFileDialogComboBox::paintEvent(QPaintEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogcombobox.html#paintEvent

    Parameters
    ----------

    a0 : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileDialogComboBox::paintEvent(QPaintEvent *a0)
    ritual = 'ritual_ZN19QFileDialogComboBox10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QFileDialogComboBox10paintEventEP11QPaintEvent')
    self.uglySide.call(ritual, self._addressOf(a0))

  @staticmethod
  def setFileDialogPrivate(*__, **_) -> Never:
    """
    Qt's 'void QFileDialogComboBox::setFileDialogPrivate(QFileDialogPrivate
    *d_pointer)': leans on 'vtable for QUrlModel', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFileDialogComboBox.setFileDialogPrivate' has no cute function "
        "yet. Qt's 'void "
        "QFileDialogComboBox::setFileDialogPrivate(QFileDialogPrivate "
        "*d_pointer)': leans on 'vtable for QUrlModel', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
