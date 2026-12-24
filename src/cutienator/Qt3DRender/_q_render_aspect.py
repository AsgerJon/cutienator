"""
Qt3DRender::QRenderAspect binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/qrenderaspect.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', '_needDrawing', '_beforeScene', written by hand on 2026-12-24,
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject, QStringList
from .. import Qt3DCore
from .. import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRenderAspect(Qt3DCore.QAbstractAspect):
  """
  The cute side of Qt's Qt3DRender::QRenderAspect: a plain Python object
  standing in front of one C++ Qt3DRender::QRenderAspect.

  It is built on the cute 'Qt3DCore::QAbstractAspect', as Qt's
  Qt3DRender::QRenderAspect is built on Qt's Qt3DCore::QAbstractAspect, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderAspect that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'tr', 'dependencies'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::QRenderAspect::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DRender::QRenderAspect::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::QRenderAspect::~QRenderAspect()': the destructor:
    Python never removes a C++ Qt3DRender::QRenderAspect.

  What has no ritual
  ------------------

  10 of the 18 functions Qt declares: 10 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderAspect is created by
    'Qt3DRender::QRenderAspect(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderAspect.
  - Qt tells when it has removed the C++ Qt3DRender::QRenderAspect. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside Qt3DRender::QRenderAspect, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class SubmissionType(CuteNum):
    """
    The enum 'Qt3DRender::QRenderAspect::SubmissionType' of Qt, with the 2
    names Qt gives in it.
    """

    Automatic = Kee[int](0)
    Manual = Kee[int](1)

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
    Calls Qt's 'QString Qt3DRender::QRenderAspect::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qrenderaspect.html#tr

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
    #  QString Qt3DRender::QRenderAspect::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender13QRenderAspect2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderAspect'

  #  A C++ Qt3DRender::QRenderAspect Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderAspect'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DRender::QRenderAspect::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspect.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::QRenderAspect::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender13QRenderAspect10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def dependencies(self) -> QStringList:
    """
    Calls Qt's 'QStringList Qt3DRender::QRenderAspect::dependencies() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspect.html#dependencies

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList Qt3DRender::QRenderAspect::dependencies() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender13QRenderAspect12dependenciesEv',
    )
    return QStringList._cuteOwning(address)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'Qt3DRender::QRenderAspect::QRenderAspect(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspect.html#QRenderAspect

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QRenderAspect::QRenderAspect(QObject *parent)
    self._noteCreation(QRenderAspect, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender13QRenderAspectC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(SubmissionType)
  @overload(SubmissionType, QObject)
  @overload(SubmissionType, NoneType)
  def __init__(
      self,
      submissionType: SubmissionType,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'Qt3DRender::QRenderAspect::QRenderAspect(SubmissionType
    submissionType, QObject *parent)' at once: Qt watches the object from
    then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderaspect.html#QRenderAspect

    Parameters
    ----------

    submissionType : SubmissionType
      Passed on as its number.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DRender::QRenderAspect::QRenderAspect(SubmissionType
    #      submissionType, QObject *parent)
    self._noteCreation(QRenderAspect, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender13QRenderAspectC1ENS0_14SubmissionTypeEP7QObj'
        'ect',
        submissionType.value, self._addressOf(parent),
    ))
    self.__drawn_by_hand__ = submissionType is type(submissionType).Manual

  #  Whether the program is to have each frame drawn itself.
  __drawn_by_hand__ = False  # type: bool

  @staticmethod
  def _needDrawing() -> None:
    """
    Looks whether Qt 3D has anything to draw by, before it starts: Qt does
    not, and ended the program. Written by hand on 2026-12-24 (the ledger's
    P260).

    Raises
    ------

    RuntimeError
      There is no OpenGL.
    """
    if Rituals.callFrom('Qt3DRender', 'ritual_cute_3d_can_draw'):
      return
    infoSpec = """Qt 3D found no OpenGL to draw by, as on a machine reached
    from afar, and would end the program here. 'QOpenGLContext().create()'
    says whether there is any."""
    raise RuntimeError(' '.join(infoSpec.split()))

  def _beforeScene(self, root: Any, inFrames: bool) -> None:
    """
    Looks whether an engine with this aspect can be given a scene, or work on
    a frame of it. Written by hand on 2026-12-24 (the ledger's P260).

    Parameters
    ----------

    root : Any
      The QEntity at the root of the scene.

    inFrames : bool
      Whether the engine works on frames of it from now on.

    Raises
    ------

    RuntimeError
      The renderer cannot do without OpenGL, and there is none; see
      '_needDrawing'. Or the scene has no QRenderSettings beside, and Qt
      waits in the second frame, for ever. Or the aspect was made with
      'SubmissionType.Manual': Qt waits, for ever, for somebody else to
      start its renderer, which only code inside of Qt can do.
    """
    if self.__drawn_by_hand__:
      infoSpec = """This QRenderAspect was made with
      'SubmissionType.Manual'. Qt waits here, for ever, until its renderer is
      started by whoever draws the frames, and Qt has no public function for
      that. Make it with 'SubmissionType.Automatic'."""
      raise RuntimeError(' '.join(infoSpec.split()))
    QRenderAspect._needDrawing()
    if not inFrames or root.findChildren(Qt3DRender.QRenderSettings):
      return
    if Rituals.callFrom('Qt3DRender', 'ritual_cute_3d_has_opengl'):
      return
    infoSpec = """There is no OpenGL here, and the scene has no
    'QRenderSettings': Qt would wait in its second frame, for ever. Put one
    into the scene first, 'root.addComponent(QRenderSettings(root))', and it
    goes on and draws nothing."""
    raise RuntimeError(' '.join(infoSpec.split()))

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
