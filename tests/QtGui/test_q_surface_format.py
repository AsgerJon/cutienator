"""
TestQSurfaceFormat asks each function of QSurfaceFormat what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QColorSpace, QGuiApplication, QSurfaceFormat

from tests.charon_test import CharonTest


class TestQSurfaceFormat(CharonTest):
  """The functions of QSurfaceFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers)
    self.other = QSurfaceFormat()

  def test_default_format(self) -> None:
    """What 'defaultFormat' answers."""
    #  QSurfaceFormat QSurfaceFormat::defaultFormat()
    given = QSurfaceFormat.defaultFormat()
    self.assertIs(type(given), QSurfaceFormat)

  def test_depth_buffer_size(self) -> None:
    """What 'depthBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::depthBufferSize() const
    self.assertAnswer(one.depthBufferSize(), -1)
    self.assertAnswer(other.depthBufferSize(), -1)

  def test_stencil_buffer_size(self) -> None:
    """What 'stencilBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::stencilBufferSize() const
    self.assertAnswer(one.stencilBufferSize(), -1)
    self.assertAnswer(other.stencilBufferSize(), -1)

  def test_red_buffer_size(self) -> None:
    """What 'redBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::redBufferSize() const
    self.assertAnswer(one.redBufferSize(), -1)
    self.assertAnswer(other.redBufferSize(), -1)

  def test_green_buffer_size(self) -> None:
    """What 'greenBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::greenBufferSize() const
    self.assertAnswer(one.greenBufferSize(), -1)
    self.assertAnswer(other.greenBufferSize(), -1)

  def test_blue_buffer_size(self) -> None:
    """What 'blueBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::blueBufferSize() const
    self.assertAnswer(one.blueBufferSize(), -1)
    self.assertAnswer(other.blueBufferSize(), -1)

  def test_alpha_buffer_size(self) -> None:
    """What 'alphaBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::alphaBufferSize() const
    self.assertAnswer(one.alphaBufferSize(), -1)
    self.assertAnswer(other.alphaBufferSize(), -1)

  def test_samples(self) -> None:
    """What 'samples' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::samples() const
    self.assertAnswer(one.samples(), -1)
    self.assertAnswer(other.samples(), -1)

  def test_swap_behavior(self) -> None:
    """What 'swapBehavior' answers."""
    one, other = self.one, self.other
    #  SwapBehavior QSurfaceFormat::swapBehavior() const
    self.assertAnswer(
        one.swapBehavior(), QSurfaceFormat.SwapBehavior.DefaultSwapBehavior)
    self.assertAnswer(
        other.swapBehavior(),
        QSurfaceFormat.SwapBehavior.DefaultSwapBehavior)

  def test_has_alpha(self) -> None:
    """What 'hasAlpha' answers."""
    one, other = self.one, self.other
    #  bool QSurfaceFormat::hasAlpha() const
    self.assertAnswer(one.hasAlpha(), False)
    self.assertAnswer(other.hasAlpha(), False)

  def test_profile(self) -> None:
    """What 'profile' answers."""
    one, other = self.one, self.other
    #  OpenGLContextProfile QSurfaceFormat::profile() const
    self.assertAnswer(
        one.profile(), QSurfaceFormat.OpenGLContextProfile.NoProfile)
    self.assertAnswer(
        other.profile(), QSurfaceFormat.OpenGLContextProfile.NoProfile)

  def test_renderable_type(self) -> None:
    """What 'renderableType' answers."""
    one, other = self.one, self.other
    #  RenderableType QSurfaceFormat::renderableType() const
    self.assertAnswer(
        one.renderableType(),
        QSurfaceFormat.RenderableType.DefaultRenderableType)
    self.assertAnswer(
        other.renderableType(),
        QSurfaceFormat.RenderableType.DefaultRenderableType)

  def test_major_version(self) -> None:
    """What 'majorVersion' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::majorVersion() const
    self.assertAnswer(one.majorVersion(), 2)
    self.assertAnswer(other.majorVersion(), 2)

  def test_minor_version(self) -> None:
    """What 'minorVersion' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::minorVersion() const
    self.assertAnswer(one.minorVersion(), 0)
    self.assertAnswer(other.minorVersion(), 0)

  def test_stereo(self) -> None:
    """What 'stereo' answers."""
    one, other = self.one, self.other
    #  bool QSurfaceFormat::stereo() const
    self.assertAnswer(one.stereo(), True)
    self.assertAnswer(other.stereo(), False)

  def test_test_option(self) -> None:
    """What 'testOption' answers."""
    one, other = self.one, self.other
    #  bool QSurfaceFormat::testOption(FormatOption option) const
    self.assertAnswer(
        one.testOption(QSurfaceFormat.FormatOption.StereoBuffers), True)
    self.assertAnswer(
        other.testOption(QSurfaceFormat.FormatOption.ProtectedContent),
        False)
    self.assertAnswer(
        one.testOption(QSurfaceFormat.FormatOption.DeprecatedFunctions),
        False)
    self.assertAnswer(
        other.testOption(QSurfaceFormat.FormatOption.DebugContext), False)

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  QSurfaceFormat::FormatOptions QSurfaceFormat::options() const
    self.assertAnswer(
        one.options(), QSurfaceFormat.FormatOptions.StereoBuffers)
    self.assertAnswer(other.options(), QSurfaceFormat.FormatOptions(0))

  def test_swap_interval(self) -> None:
    """What 'swapInterval' answers."""
    one, other = self.one, self.other
    #  int QSurfaceFormat::swapInterval() const
    self.assertAnswer(one.swapInterval(), 1)
    self.assertAnswer(other.swapInterval(), 1)

  def test_color_space(self) -> None:
    """What 'colorSpace' answers."""
    one, other = self.one, self.other
    #  const QColorSpace &QSurfaceFormat::colorSpace() const
    given = one.colorSpace()
    self.assertIs(type(given), QColorSpace)
    given = other.colorSpace()
    self.assertIs(type(given), QColorSpace)

  def test_set_depth_buffer_size(self) -> None:
    """What 'setDepthBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setDepthBufferSize(int size)
    one.setDepthBufferSize(2)
    self.assertAnswer(one.depthBufferSize(), 2)
    other.setDepthBufferSize(3)
    self.assertAnswer(other.depthBufferSize(), 3)

  def test_set_stencil_buffer_size(self) -> None:
    """What 'setStencilBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setStencilBufferSize(int size)
    one.setStencilBufferSize(2)
    self.assertAnswer(one.stencilBufferSize(), 2)
    other.setStencilBufferSize(3)
    self.assertAnswer(other.stencilBufferSize(), 3)

  def test_set_red_buffer_size(self) -> None:
    """What 'setRedBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setRedBufferSize(int size)
    one.setRedBufferSize(2)
    self.assertAnswer(one.redBufferSize(), 2)
    other.setRedBufferSize(3)
    self.assertAnswer(other.redBufferSize(), 3)

  def test_set_green_buffer_size(self) -> None:
    """What 'setGreenBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setGreenBufferSize(int size)
    one.setGreenBufferSize(2)
    self.assertAnswer(one.greenBufferSize(), 2)
    other.setGreenBufferSize(3)
    self.assertAnswer(other.greenBufferSize(), 3)

  def test_set_blue_buffer_size(self) -> None:
    """What 'setBlueBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setBlueBufferSize(int size)
    one.setBlueBufferSize(2)
    self.assertAnswer(one.blueBufferSize(), 2)
    other.setBlueBufferSize(3)
    self.assertAnswer(other.blueBufferSize(), 3)

  def test_set_alpha_buffer_size(self) -> None:
    """What 'setAlphaBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setAlphaBufferSize(int size)
    one.setAlphaBufferSize(2)
    self.assertAnswer(one.alphaBufferSize(), 2)
    self.assertAnswer(one.hasAlpha(), True)
    other.setAlphaBufferSize(3)
    self.assertAnswer(other.alphaBufferSize(), 3)
    self.assertAnswer(other.hasAlpha(), True)

  def test_set_samples(self) -> None:
    """What 'setSamples' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setSamples(int numSamples)
    one.setSamples(2)
    self.assertAnswer(one.samples(), 2)
    other.setSamples(3)
    self.assertAnswer(other.samples(), 3)

  def test_set_swap_behavior(self) -> None:
    """What 'setSwapBehavior' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setSwapBehavior(SwapBehavior behavior)
    one.setSwapBehavior(QSurfaceFormat.SwapBehavior.SingleBuffer)
    self.assertAnswer(
        one.swapBehavior(), QSurfaceFormat.SwapBehavior.SingleBuffer)
    other.setSwapBehavior(QSurfaceFormat.SwapBehavior.TripleBuffer)
    self.assertAnswer(
        other.swapBehavior(), QSurfaceFormat.SwapBehavior.TripleBuffer)

  def test_set_profile(self) -> None:
    """What 'setProfile' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setProfile(OpenGLContextProfile profile)
    one.setProfile(QSurfaceFormat.OpenGLContextProfile.CoreProfile)
    self.assertAnswer(
        one.profile(), QSurfaceFormat.OpenGLContextProfile.CoreProfile)
    other.setProfile(
        QSurfaceFormat.OpenGLContextProfile.CompatibilityProfile)
    self.assertAnswer(
        other.profile(),
        QSurfaceFormat.OpenGLContextProfile.CompatibilityProfile)

  def test_set_renderable_type(self) -> None:
    """What 'setRenderableType' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setRenderableType(RenderableType type)
    one.setRenderableType(QSurfaceFormat.RenderableType.OpenGL)
    self.assertAnswer(
        one.renderableType(), QSurfaceFormat.RenderableType.OpenGL)
    other.setRenderableType(QSurfaceFormat.RenderableType.OpenVG)
    self.assertAnswer(
        other.renderableType(), QSurfaceFormat.RenderableType.OpenVG)

  def test_set_major_version(self) -> None:
    """What 'setMajorVersion' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setMajorVersion(int majorVersion)
    one.setMajorVersion(2)
    other.setMajorVersion(3)
    self.assertAnswer(other.majorVersion(), 3)
    self.assertAnswer(other.version(), (3, 0))

  def test_set_minor_version(self) -> None:
    """What 'setMinorVersion' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setMinorVersion(int minorVersion)
    one.setMinorVersion(2)
    self.assertAnswer(one.minorVersion(), 2)
    self.assertAnswer(one.version(), (2, 2))
    other.setMinorVersion(3)
    self.assertAnswer(other.minorVersion(), 3)
    self.assertAnswer(other.version(), (2, 3))

  def test_set_version(self) -> None:
    """What 'setVersion' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setVersion(int major, int minor)
    one.setVersion(2, 3)
    self.assertAnswer(one.minorVersion(), 3)
    self.assertAnswer(one.version(), (2, 3))
    other.setVersion(3, 5)
    self.assertAnswer(other.majorVersion(), 3)
    self.assertAnswer(other.minorVersion(), 5)
    self.assertAnswer(other.version(), (3, 5))

  def test_set_stereo(self) -> None:
    """What 'setStereo' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setStereo(bool enable)
    one.setStereo(True)
    other.setStereo(False)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setOptions(QSurfaceFormat::FormatOptions options)
    one.setOptions(QSurfaceFormat.FormatOptions.StereoBuffers)
    other.setOptions(QSurfaceFormat.FormatOptions.ProtectedContent)
    self.assertAnswer(
        other.options(), QSurfaceFormat.FormatOptions.ProtectedContent)

  def test_set_option(self) -> None:
    """What 'setOption' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setOption(FormatOption option, bool on)
    one.setOption(QSurfaceFormat.FormatOption.StereoBuffers, True)
    other.setOption(QSurfaceFormat.FormatOption.ProtectedContent, False)
    one.setOption(QSurfaceFormat.FormatOption.StereoBuffers)

  def test_set_swap_interval(self) -> None:
    """What 'setSwapInterval' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setSwapInterval(int interval)
    one.setSwapInterval(2)
    self.assertAnswer(one.swapInterval(), 2)
    other.setSwapInterval(3)
    self.assertAnswer(other.swapInterval(), 3)

  def test_set_color_space(self) -> None:
    """What 'setColorSpace' answers."""
    one, other = self.one, self.other
    #  void QSurfaceFormat::setColorSpace(const QColorSpace &colorSpace)
    one.setColorSpace(QColorSpace(QColorSpace.NamedColorSpace.SRgb))
    other.setColorSpace(QColorSpace(QColorSpace.NamedColorSpace.DisplayP3))
    #  void QSurfaceFormat::setColorSpace(ColorSpace colorSpace)
    one.setColorSpace(QSurfaceFormat.ColorSpace.sRGBColorSpace)
    other.setColorSpace(QSurfaceFormat.ColorSpace.sRGBColorSpace)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QSurfaceFormat &lhs, const QSurfaceFormat &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QSurfaceFormat &lhs, const QSurfaceFormat &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers),
        True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QSurfaceFormat &a1)
    self.assertAnswer(
        self.debugged(one),
        'QSurfaceFormat(version 2.0, options QFlags<QSurfaceFormat::FormatO'
        'ption>(StereoBuffers), depthBufferSize -1, redBufferSize -1, green'
        'BufferSize -1, blueBufferSize -1, alphaBufferSize -1, stencilBuffe'
        'rSize -1, samples -1, swapBehavior QSurfaceFormat::DefaultSwapBeha'
        'vior, swapInterval 1, colorSpace QColorSpace(), profile  QSurfaceF'
        'ormat::NoProfile) ')
    self.assertAnswer(
        self.debugged(other),
        'QSurfaceFormat(version 2.0, options QFlags<QSurfaceFormat::FormatO'
        'ption>(), depthBufferSize -1, redBufferSize -1, greenBufferSize -1'
        ', blueBufferSize -1, alphaBufferSize -1, stencilBufferSize -1, sam'
        'ples -1, swapBehavior QSurfaceFormat::DefaultSwapBehavior, swapInt'
        'erval 1, colorSpace QColorSpace(), profile  QSurfaceFormat::NoProf'
        'ile) ')

  def test_made(self) -> None:
    """What a new QSurfaceFormat answers."""
    one, other = self.one, self.other
    #  QSurfaceFormat::QSurfaceFormat()
    made = QSurfaceFormat()
    self.assertAnswer(made.stereo(), False)
    self.assertAnswer(made.options(), QSurfaceFormat.FormatOptions(0))
    #  QSurfaceFormat::QSurfaceFormat(FormatOptions options)
    made = QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers)
    made = QSurfaceFormat(QSurfaceFormat.FormatOptions.ProtectedContent)
    self.assertAnswer(made.stereo(), False)
    self.assertAnswer(
        made.options(), QSurfaceFormat.FormatOptions.ProtectedContent)
    #  QSurfaceFormat::QSurfaceFormat(const QSurfaceFormat &other)
    made = QSurfaceFormat(other)
    self.assertAnswer(made.stereo(), False)
    self.assertAnswer(made.options(), QSurfaceFormat.FormatOptions(0))
    made = QSurfaceFormat(one)

  def test_version(self) -> None:
    """What 'version' answers."""
    one, other = self.one, self.other
    #  std::pair<int, int> QSurfaceFormat::version() const
    self.assertAnswer(one.version(), (2, 0))
    self.assertAnswer(other.version(), (2, 0))
