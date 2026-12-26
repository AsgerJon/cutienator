"""
TestQAbstractTexture asks each function of QAbstractTexture what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAbstractTexture, QTexture2D
from cutienator.Qt3DRender import QTextureDataUpdate, QTextureImage
from cutienator.Qt3DRender import QTextureWrapMode
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractTexture(CharonTest):
  """The functions of QAbstractTexture."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTexture2D()
    self.other = QTexture2D()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QAbstractTexture::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractTexture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractTexture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractTexture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractTexture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QAbstractTexture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  Target Qt3DRender::QAbstractTexture::target() const
    self.assertAnswer(one.target(), QAbstractTexture.Target.Target2D)
    self.assertAnswer(other.target(), QAbstractTexture.Target.Target2D)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  TextureFormat Qt3DRender::QAbstractTexture::format() const
    self.assertAnswer(one.format(), QAbstractTexture.TextureFormat.Automatic)
    self.assertAnswer(
        other.format(), QAbstractTexture.TextureFormat.Automatic)

  def test_generate_mip_maps(self) -> None:
    """What 'generateMipMaps' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QAbstractTexture::generateMipMaps() const
    self.assertAnswer(one.generateMipMaps(), False)
    self.assertAnswer(other.generateMipMaps(), False)

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DRender::QAbstractTexture::status() const
    self.assertAnswer(one.status(), QAbstractTexture.Status.NULL)
    self.assertAnswer(other.status(), QAbstractTexture.Status.NULL)

  def test_texture_images(self) -> None:
    """What 'textureImages' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractTextureImage *>
    #      Qt3DRender::QAbstractTexture::textureImages() const
    self.assertEqual(len(one.textureImages()), 0)
    self.assertEqual(len(other.textureImages()), 0)

  def test_minification_filter(self) -> None:
    """What 'minificationFilter' answers."""
    one, other = self.one, self.other
    #  Filter Qt3DRender::QAbstractTexture::minificationFilter() const
    self.assertAnswer(
        one.minificationFilter(), QAbstractTexture.Filter.Nearest)
    self.assertAnswer(
        other.minificationFilter(), QAbstractTexture.Filter.Nearest)

  def test_magnification_filter(self) -> None:
    """What 'magnificationFilter' answers."""
    one, other = self.one, self.other
    #  Filter Qt3DRender::QAbstractTexture::magnificationFilter() const
    self.assertAnswer(
        one.magnificationFilter(), QAbstractTexture.Filter.Nearest)
    self.assertAnswer(
        other.magnificationFilter(), QAbstractTexture.Filter.Nearest)

  def test_maximum_anisotropy(self) -> None:
    """What 'maximumAnisotropy' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QAbstractTexture::maximumAnisotropy() const
    self.assertAnswer(one.maximumAnisotropy(), 1.0)
    self.assertAnswer(other.maximumAnisotropy(), 1.0)

  def test_comparison_function(self) -> None:
    """What 'comparisonFunction' answers."""
    one, other = self.one, self.other
    #  ComparisonFunction Qt3DRender::QAbstractTexture::comparisonFunction()
    #      const
    self.assertAnswer(
        one.comparisonFunction(),
        QAbstractTexture.ComparisonFunction.CompareLessEqual)
    self.assertAnswer(
        other.comparisonFunction(),
        QAbstractTexture.ComparisonFunction.CompareLessEqual)

  def test_comparison_mode(self) -> None:
    """What 'comparisonMode' answers."""
    one, other = self.one, self.other
    #  ComparisonMode Qt3DRender::QAbstractTexture::comparisonMode() const
    self.assertAnswer(
        one.comparisonMode(), QAbstractTexture.ComparisonMode.CompareNone)
    self.assertAnswer(
        other.comparisonMode(), QAbstractTexture.ComparisonMode.CompareNone)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTexture::width() const
    self.assertAnswer(one.width(), 1)
    self.assertAnswer(other.width(), 1)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTexture::height() const
    self.assertAnswer(one.height(), 1)
    self.assertAnswer(other.height(), 1)

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTexture::depth() const
    self.assertAnswer(one.depth(), 1)
    self.assertAnswer(other.depth(), 1)

  def test_layers(self) -> None:
    """What 'layers' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTexture::layers() const
    self.assertAnswer(one.layers(), 1)
    self.assertAnswer(other.layers(), 1)

  def test_samples(self) -> None:
    """What 'samples' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTexture::samples() const
    self.assertAnswer(one.samples(), 1)
    self.assertAnswer(other.samples(), 1)

  def test_mip_levels(self) -> None:
    """What 'mipLevels' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTexture::mipLevels() const
    self.assertAnswer(one.mipLevels(), 1)
    self.assertAnswer(other.mipLevels(), 1)

  def test_handle_type(self) -> None:
    """What 'handleType' answers."""
    one, other = self.one, self.other
    #  HandleType Qt3DRender::QAbstractTexture::handleType() const
    self.assertAnswer(one.handleType(), QAbstractTexture.HandleType.NoHandle)
    self.assertAnswer(
        other.handleType(), QAbstractTexture.HandleType.NoHandle)

  def test_handle(self) -> None:
    """What 'handle' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DRender::QAbstractTexture::handle() const
    self.assertAnswer(one.handle(), QVariant())
    self.assertAnswer(other.handle(), QVariant())

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setSize(int width, int height, int
    #      depth)
    one.setSize(2, 3, 5)
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.height(), 3)
    self.assertAnswer(one.depth(), 5)
    other.setSize(3, 5, 7)
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.height(), 5)
    self.assertAnswer(other.depth(), 7)
    one.setSize(2)
    self.assertAnswer(one.height(), 1)
    self.assertAnswer(one.depth(), 1)
    one.setSize(2, 3)
    self.assertAnswer(one.height(), 3)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setFormat(TextureFormat format)
    one.setFormat(QAbstractTexture.TextureFormat.Automatic)
    other.setFormat(QAbstractTexture.TextureFormat.LuminanceAlphaFormat)
    self.assertAnswer(
        other.format(), QAbstractTexture.TextureFormat.LuminanceAlphaFormat)

  def test_set_generate_mip_maps(self) -> None:
    """What 'setGenerateMipMaps' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setGenerateMipMaps(bool gen)
    one.setGenerateMipMaps(True)
    self.assertAnswer(one.generateMipMaps(), True)
    other.setGenerateMipMaps(False)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setWidth(int width)
    one.setWidth(2)
    self.assertAnswer(one.width(), 2)
    other.setWidth(3)
    self.assertAnswer(other.width(), 3)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setHeight(int height)
    one.setHeight(2)
    self.assertAnswer(one.height(), 2)
    other.setHeight(3)
    self.assertAnswer(other.height(), 3)

  def test_set_depth(self) -> None:
    """What 'setDepth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setDepth(int depth)
    one.setDepth(2)
    self.assertAnswer(one.depth(), 2)
    other.setDepth(3)
    self.assertAnswer(other.depth(), 3)

  def test_set_minification_filter(self) -> None:
    """What 'setMinificationFilter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setMinificationFilter(Filter f)
    one.setMinificationFilter(QAbstractTexture.Filter.Nearest)
    other.setMinificationFilter(QAbstractTexture.Filter.LinearMipMapLinear)
    self.assertAnswer(
        other.minificationFilter(),
        QAbstractTexture.Filter.LinearMipMapLinear)

  def test_set_magnification_filter(self) -> None:
    """What 'setMagnificationFilter' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setMagnificationFilter(Filter f)
    one.setMagnificationFilter(QAbstractTexture.Filter.Nearest)
    other.setMagnificationFilter(QAbstractTexture.Filter.LinearMipMapLinear)
    self.assertAnswer(
        other.magnificationFilter(),
        QAbstractTexture.Filter.LinearMipMapLinear)

  def test_set_maximum_anisotropy(self) -> None:
    """What 'setMaximumAnisotropy' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setMaximumAnisotropy(float
    #      anisotropy)
    one.setMaximumAnisotropy(1.5)
    self.assertAnswer(one.maximumAnisotropy(), 1.5)
    other.setMaximumAnisotropy(0.25)
    self.assertAnswer(other.maximumAnisotropy(), 0.25)

  def test_set_comparison_function(self) -> None:
    """What 'setComparisonFunction' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setComparisonFunction(
    #      ComparisonFunction function)
    one.setComparisonFunction(
        QAbstractTexture.ComparisonFunction.CompareLessEqual)
    other.setComparisonFunction(
        QAbstractTexture.ComparisonFunction.CompareNever)
    self.assertAnswer(
        other.comparisonFunction(),
        QAbstractTexture.ComparisonFunction.CompareNever)

  def test_set_comparison_mode(self) -> None:
    """What 'setComparisonMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setComparisonMode(ComparisonMode
    #      mode)
    one.setComparisonMode(
        QAbstractTexture.ComparisonMode.CompareRefToTexture)
    self.assertAnswer(
        one.comparisonMode(),
        QAbstractTexture.ComparisonMode.CompareRefToTexture)
    other.setComparisonMode(
        QAbstractTexture.ComparisonMode.CompareRefToTexture)
    self.assertAnswer(
        other.comparisonMode(),
        QAbstractTexture.ComparisonMode.CompareRefToTexture)

  def test_set_layers(self) -> None:
    """What 'setLayers' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setLayers(int layers)
    one.setLayers(2)
    self.assertAnswer(one.layers(), 2)
    other.setLayers(3)
    self.assertAnswer(other.layers(), 3)

  def test_set_samples(self) -> None:
    """What 'setSamples' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setSamples(int samples)
    one.setSamples(2)
    self.assertAnswer(one.samples(), 2)
    other.setSamples(3)
    self.assertAnswer(other.samples(), 3)

  def test_set_mip_levels(self) -> None:
    """What 'setMipLevels' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setMipLevels(int mipLevels)
    one.setMipLevels(2)
    self.assertAnswer(one.mipLevels(), 2)
    other.setMipLevels(3)
    self.assertAnswer(other.mipLevels(), 3)

  def test_set_status(self) -> None:
    """What 'setStatus' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setStatus(Status status)
    one.setStatus(QAbstractTexture.Status.Loading)
    self.assertAnswer(one.status(), QAbstractTexture.Status.Loading)
    other.setStatus(QAbstractTexture.Status.Error)
    self.assertAnswer(other.status(), QAbstractTexture.Status.Error)

  def test_set_handle(self) -> None:
    """What 'setHandle' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setHandle(const QVariant &handle)
    one.setHandle(QVariant(5))
    self.assertAnswer(one.handle(), QVariant(5))
    other.setHandle(QVariant('12'))
    self.assertAnswer(other.handle(), QVariant('12'))

  def test_set_handle_type(self) -> None:
    """What 'setHandleType' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::setHandleType(HandleType type)
    one.setHandleType(QAbstractTexture.HandleType.OpenGLTextureId)
    self.assertAnswer(
        one.handleType(), QAbstractTexture.HandleType.OpenGLTextureId)
    other.setHandleType(QAbstractTexture.HandleType.RHITextureId)
    self.assertAnswer(
        other.handleType(), QAbstractTexture.HandleType.RHITextureId)

  def test_made(self) -> None:
    """What a new QAbstractTexture answers."""
    #  Qt3DRender::QAbstractTexture::QAbstractTexture(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QAbstractTexture(parent)
    parent2 = QNode()
    made = QAbstractTexture(parent2)
    made = QAbstractTexture()
    #  Qt3DRender::QAbstractTexture::QAbstractTexture(Target target,
    #      Qt3DCore::QNode *parent)
    parent3 = QNode()
    made = QAbstractTexture(QAbstractTexture.Target.Target1D, parent3)
    self.assertAnswer(made.target(), QAbstractTexture.Target.Target1D)
    parent4 = QNode()
    made = QAbstractTexture(QAbstractTexture.Target.TargetBuffer, parent4)
    self.assertAnswer(made.target(), QAbstractTexture.Target.TargetBuffer)
    made = QAbstractTexture(QAbstractTexture.Target.Target1D)
    self.assertAnswer(made.target(), QAbstractTexture.Target.Target1D)

  def test_add_texture_image(self) -> None:
    """What 'addTextureImage' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::addTextureImage(
    #      QAbstractTextureImage *textureImage)
    textureImage = QTextureImage()
    one.addTextureImage(textureImage)
    self.assertEqual(len(one.textureImages()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    textureImage2 = QTextureImage()
    other.addTextureImage(textureImage2)
    self.assertEqual(len(other.textureImages()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_texture_image(self) -> None:
    """What 'removeTextureImage' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::removeTextureImage(
    #      QAbstractTextureImage *textureImage)
    textureImage = QTextureImage()
    one.removeTextureImage(textureImage)
    textureImage2 = QTextureImage()
    other.removeTextureImage(textureImage2)

  def test_wrap_mode(self) -> None:
    """What 'wrapMode' answers."""
    one, other = self.one, self.other
    #  QTextureWrapMode *Qt3DRender::QAbstractTexture::wrapMode()
    self.assertIs(type(one.wrapMode()), QTextureWrapMode)
    self.assertIs(type(other.wrapMode()), QTextureWrapMode)

  def test_update_data(self) -> None:
    """What 'updateData' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::updateData(const QTextureDataUpdate
    #      &update)
    one.updateData(QTextureDataUpdate())
    other.updateData(QTextureDataUpdate())

  def test_format_changed(self) -> None:
    """What 'formatChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::formatChanged(TextureFormat format)
    self.assertEmits(
        one.formatChanged,
        (QAbstractTexture.TextureFormat.Automatic,),
        (QAbstractTexture.TextureFormat.Automatic,))
    self.assertEmits(
        other.formatChanged,
        (QAbstractTexture.TextureFormat.LuminanceAlphaFormat,),
        (QAbstractTexture.TextureFormat.LuminanceAlphaFormat,))

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::statusChanged(Status status)
    self.assertEmits(
        one.statusChanged,
        (QAbstractTexture.Status.Loading,),
        (QAbstractTexture.Status.Loading,))
    self.assertEmits(
        other.statusChanged,
        (QAbstractTexture.Status.Error,),
        (QAbstractTexture.Status.Error,))

  def test_generate_mip_maps_changed(self) -> None:
    """What 'generateMipMapsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::generateMipMapsChanged(bool
    #      generateMipMaps)
    self.assertEmits(one.generateMipMapsChanged, (True,), (True,))
    self.assertEmits(other.generateMipMapsChanged, (False,), (False,))

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::widthChanged(int width)
    self.assertEmits(one.widthChanged, (2,), (2,))
    self.assertEmits(other.widthChanged, (3,), (3,))

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::heightChanged(int height)
    self.assertEmits(one.heightChanged, (2,), (2,))
    self.assertEmits(other.heightChanged, (3,), (3,))

  def test_depth_changed(self) -> None:
    """What 'depthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::depthChanged(int depth)
    self.assertEmits(one.depthChanged, (2,), (2,))
    self.assertEmits(other.depthChanged, (3,), (3,))

  def test_magnification_filter_changed(self) -> None:
    """What 'magnificationFilterChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::magnificationFilterChanged(Filter
    #      magnificationFilter)
    self.assertEmits(
        one.magnificationFilterChanged,
        (QAbstractTexture.Filter.Nearest,),
        (QAbstractTexture.Filter.Nearest,))
    self.assertEmits(
        other.magnificationFilterChanged,
        (QAbstractTexture.Filter.LinearMipMapLinear,),
        (QAbstractTexture.Filter.LinearMipMapLinear,))

  def test_minification_filter_changed(self) -> None:
    """What 'minificationFilterChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::minificationFilterChanged(Filter
    #      minificationFilter)
    self.assertEmits(
        one.minificationFilterChanged,
        (QAbstractTexture.Filter.Nearest,),
        (QAbstractTexture.Filter.Nearest,))
    self.assertEmits(
        other.minificationFilterChanged,
        (QAbstractTexture.Filter.LinearMipMapLinear,),
        (QAbstractTexture.Filter.LinearMipMapLinear,))

  def test_maximum_anisotropy_changed(self) -> None:
    """What 'maximumAnisotropyChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::maximumAnisotropyChanged(float
    #      maximumAnisotropy)
    self.assertEmits(one.maximumAnisotropyChanged, (1.5,), (1.5,))
    self.assertEmits(other.maximumAnisotropyChanged, (0.25,), (0.25,))

  def test_comparison_function_changed(self) -> None:
    """What 'comparisonFunctionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::comparisonFunctionChanged(
    #      ComparisonFunction comparisonFunction)
    self.assertEmits(
        one.comparisonFunctionChanged,
        (QAbstractTexture.ComparisonFunction.CompareLessEqual,),
        (QAbstractTexture.ComparisonFunction.CompareLessEqual,))
    self.assertEmits(
        other.comparisonFunctionChanged,
        (QAbstractTexture.ComparisonFunction.CompareNever,),
        (QAbstractTexture.ComparisonFunction.CompareNever,))

  def test_comparison_mode_changed(self) -> None:
    """What 'comparisonModeChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QAbstractTexture::comparisonModeChanged(ComparisonMode
    #      comparisonMode)
    self.assertEmits(
        one.comparisonModeChanged,
        (QAbstractTexture.ComparisonMode.CompareRefToTexture,),
        (QAbstractTexture.ComparisonMode.CompareRefToTexture,))
    self.assertEmits(
        other.comparisonModeChanged,
        (QAbstractTexture.ComparisonMode.CompareRefToTexture,),
        (QAbstractTexture.ComparisonMode.CompareRefToTexture,))

  def test_layers_changed(self) -> None:
    """What 'layersChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::layersChanged(int layers)
    self.assertEmits(one.layersChanged, (2,), (2,))
    self.assertEmits(other.layersChanged, (3,), (3,))

  def test_samples_changed(self) -> None:
    """What 'samplesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::samplesChanged(int samples)
    self.assertEmits(one.samplesChanged, (2,), (2,))
    self.assertEmits(other.samplesChanged, (3,), (3,))

  def test_handle_type_changed(self) -> None:
    """What 'handleTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::handleTypeChanged(HandleType
    #      handleType)
    self.assertEmits(
        one.handleTypeChanged,
        (QAbstractTexture.HandleType.OpenGLTextureId,),
        (QAbstractTexture.HandleType.OpenGLTextureId,))
    self.assertEmits(
        other.handleTypeChanged,
        (QAbstractTexture.HandleType.RHITextureId,),
        (QAbstractTexture.HandleType.RHITextureId,))

  def test_handle_changed(self) -> None:
    """What 'handleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::handleChanged(QVariant handle)
    self.assertEmits(one.handleChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.handleChanged, (QVariant('12'),), (QVariant('12'),))

  def test_mip_levels_changed(self) -> None:
    """What 'mipLevelsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTexture::mipLevelsChanged(int mipLevels)
    self.assertEmits(one.mipLevelsChanged, (2,), (2,))
    self.assertEmits(other.mipLevelsChanged, (3,), (3,))
