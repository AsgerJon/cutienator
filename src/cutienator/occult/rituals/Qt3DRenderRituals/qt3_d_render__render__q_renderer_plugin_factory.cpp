//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendererpluginfactory_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendererpluginfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList Qt3DRender::Render::QRendererPluginFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN10Qt3DRender6Render22QRendererPluginFactory4keysEv() {
  return new QList<QString>(
      Qt3DRender::Render::QRendererPluginFactory::keys());
}

//  AbstractRenderer
//      *Qt3DRender::Render::QRendererPluginFactory::create(const QString
//      &name)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_ZN10Qt3DRender6Render22QRendererPluginFactory6createERK7QString(
    const QString *name) {
  return Qt3DRender::Render::QRendererPluginFactory::create(*name);
}

//  Qt3DRender::Render::QRendererPluginFactory::~QRendererPluginFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22QRendererPluginFactoryD1Ev(
    Qt3DRender::Render::QRendererPluginFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::QRendererPluginFactory::QRendererPluginFactory()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::QRendererPluginFactory *ritual_ZN10Qt3DRender6Render22QRendererPluginFactoryC1Ev() {
  return new Qt3DRender::Render::QRendererPluginFactory();
}

//  Qt3DRender::Render::QRendererPluginFactory::QRendererPluginFactory(const
//      Qt3DRender::Render::QRendererPluginFactory &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::QRendererPluginFactory *ritual_ZN10Qt3DRender6Render22QRendererPluginFactoryC1ERKS1_(
    const Qt3DRender::Render::QRendererPluginFactory *other) {
  return new Qt3DRender::Render::QRendererPluginFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::QRendererPluginFactory, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_QRendererPluginFactory() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::QRendererPluginFactory>());
}
