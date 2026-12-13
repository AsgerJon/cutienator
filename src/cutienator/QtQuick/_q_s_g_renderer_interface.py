"""
QSGRendererInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgrendererinterface.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteFlags, CuteNum, MetaCute
from ..cute import WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWindow = WAIT['QQuickWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRendererInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGRendererInterface: a plain Python object standing
  in front of one C++ QSGRendererInterface.

  What exists
  -----------

  Every function of Qt's QSGRendererInterface that has a ritual and that
  Python can call so far, 6 names in all: 'graphicsApi', 'getResource',
  'shaderType', 'shaderCompilationType', 'shaderSourceType', 'isApiRhiBased'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRendererInterface::~QSGRendererInterface()': the destructor:
    Python never removes a C++ QSGRendererInterface.

  What to expect
  --------------

  - The C++ QSGRendererInterface is created at the first use, not by
    'QSGRendererInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRendererInterface.
  - A class of a program built on QSGRendererInterface writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QSGRendererInterface, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class GraphicsApi(CuteNum):
    """
    The enum 'QSGRendererInterface::GraphicsApi' of Qt, with the 14 names Qt
    gives in it.
    """

    Unknown = Kee[int](0)
    Software = Kee[int](1)
    OpenVG = Kee[int](2)
    OpenGL = Kee[int](3)
    Direct3D11 = Kee[int](4)
    Vulkan = Kee[int](5)
    Metal = Kee[int](6)
    Null = Kee[int](7)
    Direct3D12 = Kee[int](8)
    OpenGLRhi = Kee[int](3)
    Direct3D11Rhi = Kee[int](4)
    VulkanRhi = Kee[int](5)
    MetalRhi = Kee[int](6)
    NullRhi = Kee[int](7)

  class RenderMode(CuteNum):
    """
    The enum 'QSGRendererInterface::RenderMode' of Qt, with the 3 names Qt
    gives in it.
    """

    RenderMode2D = Kee[int](0)
    RenderMode2DNoDepthBuffer = Kee[int](1)
    RenderMode3D = Kee[int](2)

  class Resource(CuteNum):
    """
    The enum 'QSGRendererInterface::Resource' of Qt, with the 17 names Qt
    gives in it.
    """

    DeviceResource = Kee[int](0)
    CommandQueueResource = Kee[int](1)
    CommandListResource = Kee[int](2)
    PainterResource = Kee[int](3)
    RhiResource = Kee[int](4)
    RhiSwapchainResource = Kee[int](5)
    RhiRedirectCommandBuffer = Kee[int](6)
    RhiRedirectRenderTarget = Kee[int](7)
    PhysicalDeviceResource = Kee[int](8)
    OpenGLContextResource = Kee[int](9)
    DeviceContextResource = Kee[int](10)
    CommandEncoderResource = Kee[int](11)
    VulkanInstanceResource = Kee[int](12)
    RenderPassResource = Kee[int](13)
    RedirectPaintDevice = Kee[int](14)
    GraphicsQueueFamilyIndexResource = Kee[int](15)
    GraphicsQueueIndexResource = Kee[int](16)

  class ShaderCompilationType(CuteFlags):
    """
    The flags enum 'QSGRendererInterface::ShaderCompilationType' of Qt, with
    the 2 names Qt gives in it. Qt names the type of its combinations
    'QSGRendererInterface::ShaderCompilationTypes'.
    """

    RuntimeCompilation = 0x1
    OfflineCompilation = 0x2

  ShaderCompilationTypes = ShaderCompilationType

  class ShaderSourceType(CuteFlags):
    """
    The flags enum 'QSGRendererInterface::ShaderSourceType' of Qt, with the 3
    names Qt gives in it. Qt names the type of its combinations
    'QSGRendererInterface::ShaderSourceTypes'.
    """

    ShaderSourceString = 0x1
    ShaderSourceFile = 0x2
    ShaderByteCode = 0x4

  ShaderSourceTypes = ShaderSourceType

  class ShaderType(CuteNum):
    """
    The enum 'QSGRendererInterface::ShaderType' of Qt, with the 4 names Qt
    gives in it.
    """

    UnknownShadingLanguage = Kee[int](0)
    GLSL = Kee[int](1)
    HLSL = Kee[int](2)
    RhiShader = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(GraphicsApi)
  def isApiRhiBased(api: GraphicsApi) -> bool:
    """
    Calls Qt's 'bool QSGRendererInterface::isApiRhiBased(GraphicsApi api)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#isApiRhiBased

    Parameters
    ----------

    api : GraphicsApi
      Passed on as its number.
    """
    #  bool QSGRendererInterface::isApiRhiBased(GraphicsApi api)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QSGRendererInterface13isApiRhiBasedENS_11GraphicsApiE',
        api.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRendererInterface'

  #  A C++ QSGRendererInterface Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRendererInterface'

  #  The functions Qt calls itself that QSGRendererInterface is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'graphicsApi': (
          ('_ZNK20QSGRendererInterface11graphicsApiEv',
           ('int', 'enum', 'QtQuick:QSGRendererInterface.GraphicsApi'),
           ()),
      ),
      'getResource': (
          ('_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowNS_8Reso'
           'urceE',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtQuick:QQuickWindow'),
               ('int', 'enum', 'QtQuick:QSGRendererInterface.Resource'),
           )),
          ('_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowPKc',
           ('address', 'memory', ''),
           (
               ('address', 'address', 'QtQuick:QQuickWindow'),
               ('address', 'chars', ''),
           )),
      ),
      'shaderType': (
          ('_ZNK20QSGRendererInterface10shaderTypeEv',
           ('int', 'enum', 'QtQuick:QSGRendererInterface.ShaderType'),
           ()),
      ),
      'shaderCompilationType': (
          ('_ZNK20QSGRendererInterface21shaderCompilationTypeEv',
           ('int', 'flags',
            'QtQuick:QSGRendererInterface.ShaderCompilationType'),
           ()),
      ),
      'shaderSourceType': (
          ('_ZNK20QSGRendererInterface16shaderSourceTypeEv',
           ('int', 'flags', 'QtQuick:QSGRendererInterface.ShaderSourceType'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def graphicsApi(self) -> GraphicsApi:
    """
    Qt's 'GraphicsApi QSGRendererInterface::graphicsApi() const', an abstract
    method: a class built on QSGRendererInterface writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#graphicsApi

    Returns
    -------

    GraphicsApi
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'GraphicsApi(number)'
      gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QSGRendererInterface, as 'super().graphicsApi()': Qt has no
      'graphicsApi' of its own to run.
    """
    #  GraphicsApi QSGRendererInterface::graphicsApi() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGRendererInterface has no 'graphicsApi' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSGRendererInterface.GraphicsApi(self.uglySide.call(
        'ritual_ZNK20QSGRendererInterface11graphicsApiEv',
    ))

  @overload(QQuickWindow, Resource)
  @overload(NoneType, Resource)
  def getResource(
      self,
      window: Optional[QQuickWindow],
      resource: Resource,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QSGRendererInterface::getResource(QQuickWindow *window,
    Resource resource) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#getResource

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resource : Resource
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QSGRendererInterface::getResource(QQuickWindow *window, Resource
    #      resource) const
    ritual = (
        'ritual_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowNS_8R'
        'esourceE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK20QSGRendererInterface11getResourceEP12QQuickWindo'
          'wNS_8ResourceE')
    return self.uglySide.call(
        ritual, self._addressOf(window), resource.value,
    )

  @overload(QQuickWindow, str)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def getResource(
      self,
      window: Optional[QQuickWindow],
      resource: Optional[str],
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QSGRendererInterface::getResource(QQuickWindow *window,
    const char *resource) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#getResource

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resource : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QSGRendererInterface::getResource(QQuickWindow *window, const
    #      char *resource) const
    ritual = (
        'ritual_ZNK20QSGRendererInterface11getResourceEP12QQuickWindowPKc')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK20QSGRendererInterface11getResourceEP12QQuickWindo'
          'wPKc')
    return self.uglySide.call(
        ritual, self._addressOf(window), self._bytesOf(resource),
    )

  @AbstractCute
  def shaderType(self) -> ShaderType:
    """
    Qt's 'ShaderType QSGRendererInterface::shaderType() const', an abstract
    method: a class built on QSGRendererInterface writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#shaderType

    Returns
    -------

    ShaderType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ShaderType(number)'
      gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QSGRendererInterface, as 'super().shaderType()': Qt has no 'shaderType'
      of its own to run.
    """
    #  ShaderType QSGRendererInterface::shaderType() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGRendererInterface has no 'shaderType' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSGRendererInterface.ShaderType(self.uglySide.call(
        'ritual_ZNK20QSGRendererInterface10shaderTypeEv',
    ))

  @AbstractCute
  def shaderCompilationType(self) -> ShaderCompilationTypes:
    """
    Qt's 'ShaderCompilationTypes
    QSGRendererInterface::shaderCompilationType() const', an abstract method:
    a class built on QSGRendererInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#shaderCompilationType

    Returns
    -------

    ShaderCompilationTypes
      The value standing for the combination Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QSGRendererInterface, as 'super().shaderCompilationType()': Qt has no
      'shaderCompilationType' of its own to run.
    """
    #  ShaderCompilationTypes QSGRendererInterface::shaderCompilationType()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGRendererInterface has no
      'shaderCompilationType' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSGRendererInterface.ShaderCompilationTypes(self.uglySide.call(
        'ritual_ZNK20QSGRendererInterface21shaderCompilationTypeEv',
    ))

  @AbstractCute
  def shaderSourceType(self) -> ShaderSourceTypes:
    """
    Qt's 'ShaderSourceTypes QSGRendererInterface::shaderSourceType() const',
    an abstract method: a class built on QSGRendererInterface writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#shaderSourceType

    Returns
    -------

    ShaderSourceTypes
      The value standing for the combination Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QSGRendererInterface, as 'super().shaderSourceType()': Qt has no
      'shaderSourceType' of its own to run.
    """
    #  ShaderSourceTypes QSGRendererInterface::shaderSourceType() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGRendererInterface has no 'shaderSourceType' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QSGRendererInterface.ShaderSourceTypes(self.uglySide.call(
        'ritual_ZNK20QSGRendererInterface16shaderSourceTypeEv',
    ))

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
    'QSGRendererInterface::QSGRendererInterface()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendererinterface.html#QSGRendererInterface
    """
    #  QSGRendererInterface::QSGRendererInterface()
    self._noteCreation(QSGRendererInterface, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QSGRendererInterfaceC1Ev',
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
