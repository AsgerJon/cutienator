"""
QRhiRenderTargetAttachmentTracker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiRenderTargetAttachmentTracker to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QRhiRenderTargetAttachmentTracker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiRenderTargetAttachmentTracker: a plain Python
  object standing in front of one C++ QRhiRenderTargetAttachmentTracker.

  C++ hands a QRhiRenderTargetAttachmentTracker around as a copy, so every
  C++ QRhiRenderTargetAttachmentTracker behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QRhiRenderTargetAttachmentTracker yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QRhiRenderTargetAttachmentTracker::~QRhiRenderTargetAttachmentTracker(
    )': the destructor: Python removes its C++
    QRhiRenderTargetAttachmentTracker by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QRhiRenderTargetAttachmentTracker is created at the first use,
    not by 'QRhiRenderTargetAttachmentTracker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiRenderTargetAttachmentTracker back gives a copy
    the ritual made for Python, in a new cute
    QRhiRenderTargetAttachmentTracker.
  - Each name of Qt's QRhiRenderTargetAttachmentTracker that has no cute
    function yet, 'isUpToDate', 'updateResIdList', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QRhiRenderTargetAttachmentTracker, each a
  #  class in here as in C++.

  class ResId(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiRenderTargetAttachmentTracker::ResId: a plain
    Python object standing in front of one C++
    QRhiRenderTargetAttachmentTracker::ResId.

    C++ hands a QRhiRenderTargetAttachmentTracker::ResId around as a copy, so
    every C++ QRhiRenderTargetAttachmentTracker::ResId behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QRhiRenderTargetAttachmentTracker::ResId yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiRenderTargetAttachmentTracker::ResId that Python can read are
    attributes, 2 in all: 'id', 'generation'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiRenderTargetAttachmentTracker::ResId::~ResId()': the
      destructor: Python removes its C++
      QRhiRenderTargetAttachmentTracker::ResId by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QRhiRenderTargetAttachmentTracker::ResId is created at the
      first use, not by 'QRhiRenderTargetAttachmentTracker::ResId(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiRenderTargetAttachmentTracker::ResId back gives
      a copy the ritual made for Python, in a new cute
      QRhiRenderTargetAttachmentTracker::ResId.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiRenderTargetAttachmentTracker::ResId'

    #  Qt's '~QRhiRenderTargetAttachmentTracker::ResId()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QRhiRenderTargetAttachmentTracker::ResId behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN33QRhiRenderTargetAttachmentTracker5ResIdD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiRenderTargetAttachmentTracker::ResId,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    id = Field()
    generation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.GET
    def _getId(self) -> int:
      """
      Reads Qt's data member 'quint64
      QRhiRenderTargetAttachmentTracker::ResId::id'.
      """
      #  reads the data member quint64
      #      QRhiRenderTargetAttachmentTracker::ResId::id
      return self.uglySide.call(
          'ritual_get_33QRhiRenderTargetAttachmentTracker5ResId2id',
      )

    @generation.GET
    def _getGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QRhiRenderTargetAttachmentTracker::ResId::generation'.
      """
      #  reads the data member uint
      #      QRhiRenderTargetAttachmentTracker::ResId::generation
      return self.uglySide.call(
          'ritual_get_33QRhiRenderTargetAttachmentTracker5ResId10generation',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QRhiRenderTargetAttachmentTracker::ResId::id'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member quint64
      #      QRhiRenderTargetAttachmentTracker::ResId::id
      self.uglySide.call(
          'ritual_set_33QRhiRenderTargetAttachmentTracker5ResId2id', value,
      )

    @generation.SET
    def _setGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRhiRenderTargetAttachmentTracker::ResId::generation'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generation', value, int)
      #  writes the data member uint
      #      QRhiRenderTargetAttachmentTracker::ResId::generation
      self.uglySide.call(
          'ritual_set_33QRhiRenderTargetAttachmentTracker5ResId10generation',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ResId:
      """
      Gives a new QRhiRenderTargetAttachmentTracker::ResId made by Qt's copy
      constructor: a C++ QRhiRenderTargetAttachmentTracker::ResId of its own,
      which Python owns, holding what this one holds.
      """
      return QRhiRenderTargetAttachmentTracker.ResId(self)

    def __deepcopy__(self, memo: dict) -> ResId:
      """As '__copy__': C++ copies a QRhiRenderTargetAttachmentTracker::ResId whole."""
      return QRhiRenderTargetAttachmentTracker.ResId(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiRenderTargetAttachmentTracker::ResId::ResId()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhirendertargetattachmenttracker-resid.html
      """
      #  QRhiRenderTargetAttachmentTracker::ResId::ResId()
      self._noteCreation(
          QRhiRenderTargetAttachmentTracker.ResId, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN33QRhiRenderTargetAttachmentTracker5ResIdC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QRhiRenderTargetAttachmentTracker.ResId,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QRhiRenderTargetAttachmentTracker::ResId::ResId(const
      QRhiRenderTargetAttachmentTracker::ResId &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhirendertargetattachmenttracker-resid.html

      Parameters
      ----------

      other : QRhiRenderTargetAttachmentTracker.ResId
        Passed on as a value: Qt reads the C++
        QRhiRenderTargetAttachmentTracker::ResId, which stays Python's own.
      """
      #  QRhiRenderTargetAttachmentTracker::ResId::ResId(const
      #      QRhiRenderTargetAttachmentTracker::ResId &other)
      self._noteCreation(
          QRhiRenderTargetAttachmentTracker.ResId, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN33QRhiRenderTargetAttachmentTracker5ResIdC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiRenderTargetAttachmentTracker'

  #  Qt's '~QRhiRenderTargetAttachmentTracker()'. Naming it makes this a
  #  value class: Python owns every C++ QRhiRenderTargetAttachmentTracker
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QRhiRenderTargetAttachmentTrackerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiRenderTargetAttachmentTracker:
    """
    Gives a new QRhiRenderTargetAttachmentTracker made by Qt's copy
    constructor: a C++ QRhiRenderTargetAttachmentTracker of its own, which
    Python owns, holding what this one holds.
    """
    return QRhiRenderTargetAttachmentTracker(self)

  def __deepcopy__(self, memo: dict) -> QRhiRenderTargetAttachmentTracker:
    """As '__copy__': C++ copies a QRhiRenderTargetAttachmentTracker whole."""
    return QRhiRenderTargetAttachmentTracker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiRenderTargetAttachmentTracker::QRhiRenderTargetAttachmentTracker()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirendertargetattachmenttracker.html
    """
    #  QRhiRenderTargetAttachmentTracker::QRhiRenderTargetAttachmentTracker()
    self._noteCreation(
        QRhiRenderTargetAttachmentTracker, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN33QRhiRenderTargetAttachmentTrackerC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiRenderTargetAttachmentTracker) -> None:
    """
    Notes what was given, for Qt's
    'QRhiRenderTargetAttachmentTracker::QRhiRenderTargetAttachmentTracker(
    const QRhiRenderTargetAttachmentTracker &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhirendertargetattachmenttracker.html

    Parameters
    ----------

    other : QRhiRenderTargetAttachmentTracker
      Passed on as a value: Qt reads the C++
      QRhiRenderTargetAttachmentTracker, which stays Python's own.
    """
    #  QRhiRenderTargetAttachmentTracker::
    #      QRhiRenderTargetAttachmentTracker(const
    #      QRhiRenderTargetAttachmentTracker &other)
    self._noteCreation(
        QRhiRenderTargetAttachmentTracker, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN33QRhiRenderTargetAttachmentTrackerC1ERKS_',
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

  @staticmethod
  def isUpToDate(*__, **_) -> Never:
    """
    Qt's 'QRhiRenderTargetAttachmentTracker::isUpToDate': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QRhiRenderTargetAttachmentTracker.isUpToDate' has no cute "
        "function yet. Qt's "
        "'QRhiRenderTargetAttachmentTracker::isUpToDate': a template: a "
        "pattern and no single function.")

  @staticmethod
  def updateResIdList(*__, **_) -> Never:
    """
    Qt's 'QRhiRenderTargetAttachmentTracker::updateResIdList': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QRhiRenderTargetAttachmentTracker.updateResIdList' has no cute "
        "function yet. Qt's "
        "'QRhiRenderTargetAttachmentTracker::updateResIdList': a template: "
        "a pattern and no single function.")
