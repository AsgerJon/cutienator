"""
QCanvasPainterFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/qcanvaspainterfactory.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCanvasPainter, QCanvasRhiPaintDriver


class QCanvasPainterFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasPainterFactory: a plain Python object standing
  in front of one C++ QCanvasPainterFactory.

  Nothing of Qt takes a QCanvasPainterFactory over once a program made it, so
  the C++ QCanvasPainterFactory behind a cute one a program made is Python's
  own: it is removed, by the ritual named in '__delete_ritual__', when the
  cute object goes, and its destructor runs then, as it does in C++ at the
  end of a block. One handed to Qt by its address is Python's no more, and is
  never removed by Python.

  What exists
  -----------

  Every function of Qt's QCanvasPainterFactory that has a ritual and that
  Python can call so far, 4 names in all: 'isValid', 'destroy', 'painter',
  'paintDriver'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanvasPainterFactory::~QCanvasPainterFactory()': the destructor:
    Python removes its C++ QCanvasPainterFactory by it, and has no other use
    for it.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QCanvasPainterFactory is created at the first use, not by
    'QCanvasPainterFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QCanvasPainterFactory a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasPainterFactory'

  #  Qt's '~QCanvasPainterFactory()'. C++ cannot copy the class, and nothing
  #  of Qt takes one over, so Python owns the C++ QCanvasPainterFactory
  #  behind a cute one a program made, and removes it by this ritual when the
  #  cute object goes.
  __delete_ritual__ = 'ritual_ZN21QCanvasPainterFactoryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QCanvasPainterFactory::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterfactory.html#isValid
    """
    #  bool QCanvasPainterFactory::isValid() const
    return self.uglySide.call('ritual_ZNK21QCanvasPainterFactory7isValidEv')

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasPainterFactory::QCanvasPainterFactory()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterfactory.html#QCanvasPainterFactory
    """
    #  QCanvasPainterFactory::QCanvasPainterFactory()
    self._noteCreation(QCanvasPainterFactory, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN21QCanvasPainterFactoryC1Ev',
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterFactory::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterfactory.html#destroy
    """
    #  void QCanvasPainterFactory::destroy()
    self.uglySide.call('ritual_ZN21QCanvasPainterFactory7destroyEv')

  def painter(self) -> Optional[QCanvasPainter]:
    """
    Calls Qt's 'QCanvasPainter *QCanvasPainterFactory::painter()'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterfactory.html#painter

    Returns
    -------

    Optional[QCanvasPainter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasPainter *QCanvasPainterFactory::painter()
    address = self.uglySide.call(
        'ritual_ZN21QCanvasPainterFactory7painterEv',
    )
    from . import QCanvasPainter
    return QCanvasPainter._cuteAt(address)

  def paintDriver(self) -> Optional[QCanvasRhiPaintDriver]:
    """
    Calls Qt's 'QCanvasRhiPaintDriver *QCanvasPainterFactory::paintDriver()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterfactory.html#paintDriver

    Returns
    -------

    Optional[QCanvasRhiPaintDriver]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasRhiPaintDriver *QCanvasPainterFactory::paintDriver()
    address = self.uglySide.call(
        'ritual_ZN21QCanvasPainterFactory11paintDriverEv',
    )
    from . import QCanvasRhiPaintDriver
    return QCanvasRhiPaintDriver._cuteAt(address)
