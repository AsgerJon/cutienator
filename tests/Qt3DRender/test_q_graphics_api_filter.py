"""
TestQGraphicsApiFilter asks each function of QGraphicsApiFilter what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QGraphicsApiFilter
from cutienator.QtCore import QObject, QStringList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQGraphicsApiFilter(CharonTest):
  """The functions of QGraphicsApiFilter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsApiFilter()
    self.other = QGraphicsApiFilter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QGraphicsApiFilter::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QGraphicsApiFilter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsApiFilter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsApiFilter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsApiFilter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QGraphicsApiFilter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_api(self) -> None:
    """What 'api' answers."""
    one, other = self.one, self.other
    #  Api Qt3DRender::QGraphicsApiFilter::api() const
    self.assertAnswer(one.api(), QGraphicsApiFilter.Api.OpenGL)
    self.assertAnswer(other.api(), QGraphicsApiFilter.Api.OpenGL)

  def test_profile(self) -> None:
    """What 'profile' answers."""
    one, other = self.one, self.other
    #  OpenGLProfile Qt3DRender::QGraphicsApiFilter::profile() const
    self.assertAnswer(
        one.profile(), QGraphicsApiFilter.OpenGLProfile.NoProfile)
    self.assertAnswer(
        other.profile(), QGraphicsApiFilter.OpenGLProfile.NoProfile)

  def test_minor_version(self) -> None:
    """What 'minorVersion' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGraphicsApiFilter::minorVersion() const
    self.assertAnswer(one.minorVersion(), 0)
    self.assertAnswer(other.minorVersion(), 0)

  def test_major_version(self) -> None:
    """What 'majorVersion' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QGraphicsApiFilter::majorVersion() const
    self.assertAnswer(one.majorVersion(), 0)
    self.assertAnswer(other.majorVersion(), 0)

  def test_extensions(self) -> None:
    """What 'extensions' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DRender::QGraphicsApiFilter::extensions() const
    self.assertAnswer(one.extensions(), QStringList([]))
    self.assertAnswer(other.extensions(), QStringList([]))

  def test_vendor(self) -> None:
    """What 'vendor' answers."""
    one, other = self.one, self.other
    #  QString Qt3DRender::QGraphicsApiFilter::vendor() const
    self.assertAnswer(one.vendor(), '')
    self.assertAnswer(other.vendor(), '')

  def test_set_api(self) -> None:
    """What 'setApi' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::setApi(Api api)
    one.setApi(QGraphicsApiFilter.Api.OpenGLES)
    self.assertAnswer(one.api(), QGraphicsApiFilter.Api.OpenGLES)
    other.setApi(QGraphicsApiFilter.Api.RHI)
    self.assertAnswer(other.api(), QGraphicsApiFilter.Api.RHI)

  def test_set_profile(self) -> None:
    """What 'setProfile' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::setProfile(OpenGLProfile profile)
    one.setProfile(QGraphicsApiFilter.OpenGLProfile.CoreProfile)
    self.assertAnswer(
        one.profile(), QGraphicsApiFilter.OpenGLProfile.CoreProfile)
    other.setProfile(QGraphicsApiFilter.OpenGLProfile.CompatibilityProfile)
    self.assertAnswer(
        other.profile(),
        QGraphicsApiFilter.OpenGLProfile.CompatibilityProfile)

  def test_set_minor_version(self) -> None:
    """What 'setMinorVersion' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::setMinorVersion(int minorVersion)
    one.setMinorVersion(2)
    self.assertAnswer(one.minorVersion(), 2)
    other.setMinorVersion(3)
    self.assertAnswer(other.minorVersion(), 3)

  def test_set_major_version(self) -> None:
    """What 'setMajorVersion' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::setMajorVersion(int majorVersion)
    one.setMajorVersion(2)
    self.assertAnswer(one.majorVersion(), 2)
    other.setMajorVersion(3)
    self.assertAnswer(other.majorVersion(), 3)

  def test_set_extensions(self) -> None:
    """What 'setExtensions' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::setExtensions(const QStringList
    #      &extensions)
    one.setExtensions(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.extensions(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setExtensions(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.extensions(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_vendor(self) -> None:
    """What 'setVendor' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::setVendor(const QString &vendor)
    one.setVendor('Hello World')
    self.assertAnswer(one.vendor(), 'Hello World')
    other.setVendor('abcdefgh')
    self.assertAnswer(other.vendor(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QGraphicsApiFilter answers."""
    #  Qt3DRender::QGraphicsApiFilter::QGraphicsApiFilter(QObject *parent)
    parent = QObject()
    made = QGraphicsApiFilter(parent)
    parent2 = QObject()
    made = QGraphicsApiFilter(parent2)
    made = QGraphicsApiFilter()

  def test_api_changed(self) -> None:
    """What 'apiChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::apiChanged(Qt3DRender::
    #      QGraphicsApiFilter::Api api)
    self.assertEmits(
        one.apiChanged,
        (QGraphicsApiFilter.Api.OpenGLES,),
        (QGraphicsApiFilter.Api.OpenGLES,))
    self.assertEmits(
        other.apiChanged,
        (QGraphicsApiFilter.Api.RHI,),
        (QGraphicsApiFilter.Api.RHI,))

  def test_profile_changed(self) -> None:
    """What 'profileChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::profileChanged(Qt3DRender::
    #      QGraphicsApiFilter::OpenGLProfile profile)
    self.assertEmits(
        one.profileChanged,
        (QGraphicsApiFilter.OpenGLProfile.CoreProfile,),
        (QGraphicsApiFilter.OpenGLProfile.CoreProfile,))
    self.assertEmits(
        other.profileChanged,
        (QGraphicsApiFilter.OpenGLProfile.CompatibilityProfile,),
        (QGraphicsApiFilter.OpenGLProfile.CompatibilityProfile,))

  def test_minor_version_changed(self) -> None:
    """What 'minorVersionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::minorVersionChanged(int
    #      minorVersion)
    self.assertEmits(one.minorVersionChanged, (2,), (2,))
    self.assertEmits(other.minorVersionChanged, (3,), (3,))

  def test_major_version_changed(self) -> None:
    """What 'majorVersionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::majorVersionChanged(int
    #      majorVersion)
    self.assertEmits(one.majorVersionChanged, (2,), (2,))
    self.assertEmits(other.majorVersionChanged, (3,), (3,))

  def test_extensions_changed(self) -> None:
    """What 'extensionsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::extensionsChanged(const
    #      QStringList &extensions)
    self.assertEmits(
        one.extensionsChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.extensionsChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))

  def test_vendor_changed(self) -> None:
    """What 'vendorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::vendorChanged(const QString
    #      &vendor)
    self.assertEmits(one.vendorChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.vendorChanged, ('abcdefgh',), ('abcdefgh',))

  def test_graphics_api_filter_changed(self) -> None:
    """What 'graphicsApiFilterChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QGraphicsApiFilter::graphicsApiFilterChanged()
    self.assertEmits(one.graphicsApiFilterChanged, (), ())
    self.assertEmits(other.graphicsApiFilterChanged, (), ())
