"""
QQuick3DXrCamera binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrcamera_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DXrCamera to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick3D import QQuick3DNode, QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QQuick3DXrOrigin
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DXrOrigin = WAIT['QQuick3DXrOrigin']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DXrCamera(QQuick3DNode):
  """
  The cute side of Qt's QQuick3DXrCamera: a plain Python object standing in
  front of one C++ QQuick3DXrCamera.

  It is built on the cute 'QQuick3DNode', as Qt's QQuick3DXrCamera is built
  on Qt's QQuick3DNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DXrCamera that has a ritual and that Python
  can call so far, 10 names in all: 'metaObject', 'tr', 'clipNear',
  'clipFar', 'setClipNear', 'setClipFar', 'clipNearChanged',
  'clipFarChanged', 'itemChange', 'syncCameraSettings'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QQuick3DXrCamera
  that Python can read are attributes, 2 in all: 'm_clipNear', 'm_clipFar';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DXrCamera::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuick3DXrCamera::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DXrCamera::~QQuick3DXrCamera()': the destructor: Python
    never removes a C++ QQuick3DXrCamera.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DXrCamera is created at the first use, not by
    'QQuick3DXrCamera(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DXrCamera.
  - Qt tells when it has removed the C++ QQuick3DXrCamera. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQuick3DXrCamera::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrcamera.html#tr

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
    #  QString QQuick3DXrCamera::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DXr', 'ritual_ZN16QQuick3DXrCamera2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DXrCamera'
  #  The signals Qt declares in QQuick3DXrCamera, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('clipNearChanged', 'clipFarChanged')

  #  A C++ QQuick3DXrCamera Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DXrCamera'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DXrCamera, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_clipNear = Field()
  m_clipFar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clipNear.GET
  def _getM_clipNear(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DXrCamera::m_clipNear'.
    """
    #  reads the data member float QQuick3DXrCamera::m_clipNear
    return self.uglySide.call('ritual_get_16QQuick3DXrCamera10m_clipNear')

  @m_clipFar.GET
  def _getM_clipFar(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DXrCamera::m_clipFar'.
    """
    #  reads the data member float QQuick3DXrCamera::m_clipFar
    return self.uglySide.call('ritual_get_16QQuick3DXrCamera9m_clipFar')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DXrCamera::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrcamera.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DXrCamera::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuick3DXrCamera10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def clipNear(self) -> float:
    """
    Calls Qt's 'float QQuick3DXrCamera::clipNear() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrcamera.html#clipNear
    """
    #  float QQuick3DXrCamera::clipNear() const
    return self.uglySide.call('ritual_ZNK16QQuick3DXrCamera8clipNearEv')

  def clipFar(self) -> float:
    """
    Calls Qt's 'float QQuick3DXrCamera::clipFar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrcamera.html#clipFar
    """
    #  float QQuick3DXrCamera::clipFar() const
    return self.uglySide.call('ritual_ZNK16QQuick3DXrCamera7clipFarEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clipNear.SET
  def _setM_clipNear(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DXrCamera::m_clipNear'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_clipNear', value, int, float)
    #  writes the data member float QQuick3DXrCamera::m_clipNear
    self.uglySide.call('ritual_set_16QQuick3DXrCamera10m_clipNear', value)

  @m_clipFar.SET
  def _setM_clipFar(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DXrCamera::m_clipFar'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_clipFar', value, int, float)
    #  writes the data member float QQuick3DXrCamera::m_clipFar
    self.uglySide.call('ritual_set_16QQuick3DXrCamera9m_clipFar', value)

  @overload(float)
  def setClipNear(self, clipNear: float) -> None:
    """
    Calls Qt's 'void QQuick3DXrCamera::setClipNear(float clipNear)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrcamera.html#setClipNear

    Parameters
    ----------

    clipNear : float
      Passed on as it is.
    """
    #  void QQuick3DXrCamera::setClipNear(float clipNear)
    self.uglySide.call(
        'ritual_ZN16QQuick3DXrCamera11setClipNearEf', clipNear,
    )

  @overload(float)
  def setClipFar(self, clipFar: float) -> None:
    """
    Calls Qt's 'void QQuick3DXrCamera::setClipFar(float clipFar)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrcamera.html#setClipFar

    Parameters
    ----------

    clipFar : float
      Passed on as it is.
    """
    #  void QQuick3DXrCamera::setClipFar(float clipFar)
    self.uglySide.call('ritual_ZN16QQuick3DXrCamera10setClipFarEf', clipFar)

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
  @overload(QQuick3DXrOrigin)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DXrOrigin] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DXrCamera::QQuick3DXrCamera(QQuick3DXrOrigin *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrcamera.html#QQuick3DXrCamera

    Parameters
    ----------

    parent : Optional[QQuick3DXrOrigin]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DXrCamera::QQuick3DXrCamera(QQuick3DXrOrigin *parent)
    self._noteCreation(QQuick3DXrCamera, lambda: Rituals.callFrom(
        'QtQuick3DXr', 'ritual_ZN16QQuick3DXrCameraC1EP16QQuick3DXrOrigin',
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

  @overload(float)
  def clipNearChanged(self, clipNear: float) -> None:
    """
    Calls Qt's 'void QQuick3DXrCamera::clipNearChanged(float clipNear)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrcamera.html#clipNearChanged

    Parameters
    ----------

    clipNear : float
      Passed on as it is.
    """
    #  void QQuick3DXrCamera::clipNearChanged(float clipNear)
    self.uglySide.call(
        'ritual_ZN16QQuick3DXrCamera15clipNearChangedEf', clipNear,
    )

  @overload(float)
  def clipFarChanged(self, clipFar: float) -> None:
    """
    Calls Qt's 'void QQuick3DXrCamera::clipFarChanged(float clipFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrcamera.html#clipFarChanged

    Parameters
    ----------

    clipFar : float
      Passed on as it is.
    """
    #  void QQuick3DXrCamera::clipFarChanged(float clipFar)
    self.uglySide.call(
        'ritual_ZN16QQuick3DXrCamera14clipFarChangedEf', clipFar,
    )

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      data: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DXrCamera::itemChange(ItemChange change, const
    ItemChangeData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dxrcamera.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    data : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DXrCamera::itemChange(ItemChange change, const
    #      ItemChangeData &data)
    ritual = (
        'ritual_ZN16QQuick3DXrCamera10itemChangeEN14QQuick3DObject10ItemCha'
        'ngeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuick3DXrCamera10itemChangeEN14QQuick3DObject10I'
          'temChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(data))

  def syncCameraSettings(self) -> None:
    """
    Calls Qt's 'void QQuick3DXrCamera::syncCameraSettings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrcamera.html#syncCameraSettings
    """
    #  void QQuick3DXrCamera::syncCameraSettings()
    self.uglySide.call('ritual_ZN16QQuick3DXrCamera18syncCameraSettingsEv')
