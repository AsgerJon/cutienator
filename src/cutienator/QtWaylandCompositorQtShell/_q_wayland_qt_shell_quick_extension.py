"""
QWaylandQtShellQuickExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositorQtShell/qwaylandqtshell.h, Qt 6.12.0. Changes made here
#  are lost, save 'data', '__doc__', written by hand on 2026-12-14, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from . import QWaylandQtShell

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQtShellQuickExtension(QWaylandQtShell):
  """
  The cute side of Qt's QWaylandQtShellQuickExtension: a plain Python object
  standing in front of one C++ QWaylandQtShellQuickExtension.

  It is built on the cute 'QWaylandQtShell', as Qt's
  QWaylandQtShellQuickExtension is built on Qt's QWaylandQtShell, and has
  everything that class has. Qt's QWaylandQtShellQuickExtension is built on
  Qt's QQmlParserStatus as well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QWaylandQtShellQuickExtension that has a ritual and
  that Python can call so far, 5 names in all: 'metaObject', 'tr',
  'classBegin', 'componentComplete', 'data'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandQtShellQuickExtension::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QWaylandQtShellQuickExtension::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlListProperty<QObject> QWaylandQtShellQuickExtension::data()':
    gives a type Python has no way to take yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaylandQtShellQuickExtension is created at the first use, not by
    'QWaylandQtShellQuickExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandQtShellQuickExtension.
  - 'data' is written by hand: it gives a cute 'QQmlListProperty' of
    QObject, which reads as a sequence of Python and holds the extension
    alive; see 'QQmlListProperty'.
  """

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
    Calls Qt's 'QString QWaylandQtShellQuickExtension::tr(const char *s,
    const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellquickextension.html#tr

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
    #  QString QWaylandQtShellQuickExtension::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN29QWaylandQtShellQuickExtension2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQtShellQuickExtension'

  #  A C++ QWaylandQtShellQuickExtension Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQtShellQuickExtension'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QWaylandQtShellQuickExtension::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellquickextension.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandQtShellQuickExtension::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QWaylandQtShellQuickExtension10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
    'QWaylandQtShellQuickExtension::QWaylandQtShellQuickExtension()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellquickextension.html
    """
    #  QWaylandQtShellQuickExtension::QWaylandQtShellQuickExtension()
    self._noteCreation(
        QWaylandQtShellQuickExtension, lambda: Rituals.callFrom(
            'QtWaylandCompositorQtShell',
            'ritual_ZN29QWaylandQtShellQuickExtensionC1Ev',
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

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellQuickExtension::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellquickextension.html#classBegin
    """
    #  void QWaylandQtShellQuickExtension::classBegin()
    ritual = 'ritual_ZN29QWaylandQtShellQuickExtension10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN29QWaylandQtShellQuickExtension10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellQuickExtension::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellquickextension.html
    """
    #  void QWaylandQtShellQuickExtension::componentComplete()
    ritual = 'ritual_ZN29QWaylandQtShellQuickExtension17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QWaylandQtShellQuickExtension17componentCompleteE'
          'v')
    self.uglySide.call(ritual)

  def data(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QObject>
    QWaylandQtShellQuickExtension::data()': the objects QML declares inside
    the extension. Written by hand on 2026-12-14, as that of
    QWaylandXdgSurface, on rituals the ritual file had all along: until
    then a stub.

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QObject around the copy Qt gave back,
      which Python owns. It holds this extension alive; see
      'QQmlListProperty'.
    """
    from ..QtCore import QObject
    from ..QtQml import QQmlListProperty
    #  QQmlListProperty<QObject> QWaylandQtShellQuickExtension::data()
    address = self.uglySide.call(
        'ritual_ZN29QWaylandQtShellQuickExtension4dataEv')
    return QQmlListProperty._cuteListOf(
        address, self, QObject, 'QtWaylandCompositorQtShell',
        'ritual_drop_QWaylandQtShellQuickExtension__'
        'QQmlListProperty_QObject')
