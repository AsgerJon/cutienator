"""
QNativeInterface::QSGVulkanTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSGVulkanTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QSGVulkanTexture: a plain Python
  object standing in front of one C++ QNativeInterface::QSGVulkanTexture.

  What exists
  -----------

  No function of Qt's QNativeInterface::QSGVulkanTexture yet. None can be
  made from Python: one comes out of a function of another class that gives
  one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QSGVulkanTexture::~QSGVulkanTexture()': the
    destructor: Python never removes a C++
    QNativeInterface::QSGVulkanTexture.
  - Qt's 'VkImage QNativeInterface::QSGVulkanTexture::nativeImage() const':
    gives a type Python has no way to take yet.
  - Qt's 'VkImageLayout
    QNativeInterface::QSGVulkanTexture::nativeImageLayout() const': gives a
    type Python has no way to take yet.
  - Qt's 'QSGTexture *QNativeInterface::QSGVulkanTexture::fromNative(VkImage
    image, VkImageLayout layout, QQuickWindow *window, const QSize &size,
    QQuickWindow::CreateTextureOptions options)': takes a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  5 of the 9 functions Qt declares: 4 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QNativeInterface::QSGVulkanTexture is created at the first use,
    not by 'QNativeInterface::QSGVulkanTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QSGVulkanTexture.
  - Each name of Qt's QNativeInterface::QSGVulkanTexture that has no cute
    function yet, '__init__', 'fromNative', 'nativeImage',
    'nativeImageLayout', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QNativeInterface::QSGVulkanTexture, each a
  #  class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QSGVulkanTexture::TypeInfo: a
    plain Python object standing in front of one C++
    QNativeInterface::QSGVulkanTexture::TypeInfo.

    C++ hands a QNativeInterface::QSGVulkanTexture::TypeInfo around as a
    copy, so every C++ QNativeInterface::QSGVulkanTexture::TypeInfo behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QSGVulkanTexture::TypeInfo yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QSGVulkanTexture::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::QSGVulkanTexture::TypeInfo by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QNativeInterface::QSGVulkanTexture::TypeInfo is created at the
      first use, not by 'QNativeInterface::QSGVulkanTexture::TypeInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QSGVulkanTexture::TypeInfo back
      gives a copy the ritual made for Python, in a new cute
      QNativeInterface::QSGVulkanTexture::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QSGVulkanTexture::TypeInfo'

    #  Qt's '~QNativeInterface::QSGVulkanTexture::TypeInfo()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QNativeInterface::QSGVulkanTexture::TypeInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface16QSGVulkanTexture8TypeInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::QSGVulkanTexture::TypeInfo made by Qt's
      copy constructor: a C++ QNativeInterface::QSGVulkanTexture::TypeInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QSGVulkanTexture.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QSGVulkanTexture::TypeInfo whole."""
      return QSGVulkanTexture.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture-typeinfo.html
      """
      #  QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo()
      self._noteCreation(QSGVulkanTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface16QSGVulkanTexture8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGVulkanTexture.TypeInfo) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo(const
      QNativeInterface::QSGVulkanTexture::TypeInfo &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgvulkantexture-typeinfo.html

      Parameters
      ----------

      other : QSGVulkanTexture.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QSGVulkanTexture::TypeInfo, which stays Python's
        own.
      """
      #  QNativeInterface::QSGVulkanTexture::TypeInfo::TypeInfo(const
      #      QNativeInterface::QSGVulkanTexture::TypeInfo &other)
      self._noteCreation(QSGVulkanTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface16QSGVulkanTexture8TypeInfoC1ERKS1_',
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
  __qt_class__ = 'QNativeInterface::QSGVulkanTexture'

  #  The functions Qt calls itself that QNativeInterface::QSGVulkanTexture is
  #  the first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'nativeImage': (
          'VkImage QNativeInterface::QSGVulkanTexture::nativeImage() const',
      ),
      'nativeImageLayout': (
          'VkImageLayout '
          'QNativeInterface::QSGVulkanTexture::nativeImageLayout() const',
      ),
  }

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QNativeInterface::QSGVulkanTexture::QSGVulkanTexture()': the class
    is abstract, so C++ cannot make one, and the Cute++ class does not fill
    in every function it leaves open.
    """
    raise NotImplementedError(
        "'QNativeInterface.QSGVulkanTexture.__init__' has no cute function "
        "yet. Qt's "
        "'QNativeInterface::QSGVulkanTexture::QSGVulkanTexture()': the "
        "class is abstract, so C++ cannot make one, and the Cute++ class "
        "does not fill in every function it leaves open.")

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
  def fromNative(*__, **_) -> Never:
    """
    Qt's 'QSGTexture *QNativeInterface::QSGVulkanTexture::fromNative(VkImage
    image, VkImageLayout layout, QQuickWindow *window, const QSize &size,
    QQuickWindow::CreateTextureOptions options)': takes a type Python has no
    way to hand over yet.
    """
    raise NotImplementedError(
        "'QNativeInterface.QSGVulkanTexture.fromNative' has no cute "
        "function yet. Qt's 'QSGTexture "
        "*QNativeInterface::QSGVulkanTexture::fromNative(VkImage image, "
        "VkImageLayout layout, QQuickWindow *window, const QSize &size, "
        "QQuickWindow::CreateTextureOptions options)': takes a type Python "
        "has no way to hand over yet.")

  @staticmethod
  def nativeImage(*__, **_) -> Never:
    """
    Qt's 'VkImage QNativeInterface::QSGVulkanTexture::nativeImage() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QNativeInterface.QSGVulkanTexture.nativeImage' has no cute "
        "function yet. Qt's 'VkImage "
        "QNativeInterface::QSGVulkanTexture::nativeImage() const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def nativeImageLayout(*__, **_) -> Never:
    """
    Qt's 'VkImageLayout
    QNativeInterface::QSGVulkanTexture::nativeImageLayout() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QNativeInterface.QSGVulkanTexture.nativeImageLayout' has no cute "
        "function yet. Qt's 'VkImageLayout "
        "QNativeInterface::QSGVulkanTexture::nativeImageLayout() const': "
        "gives a type Python has no way to take yet.")
