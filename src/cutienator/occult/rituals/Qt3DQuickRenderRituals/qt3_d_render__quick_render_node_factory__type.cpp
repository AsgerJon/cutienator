//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquickrendernodefactory_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/private/qt3dquickrendernodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QuickRenderNodeFactory::Type::Type()
extern "C" Q_DECL_EXPORT
Qt3DRender::QuickRenderNodeFactory::Type *ritual_ZN10Qt3DRender22QuickRenderNodeFactory4TypeC1Ev() {
  return new Qt3DRender::QuickRenderNodeFactory::Type();
}

//  Qt3DRender::QuickRenderNodeFactory::Type::Type(const char *quickName, int
//      major, int minor)
extern "C" Q_DECL_EXPORT
Qt3DRender::QuickRenderNodeFactory::Type *ritual_ZN10Qt3DRender22QuickRenderNodeFactory4TypeC1EPKcii(
    const char *quickName,
    int major,
    int minor) {
  return new Qt3DRender::QuickRenderNodeFactory::Type(
      quickName,
      major,
      minor);
}

//  reads the data member QByteArray
//      Qt3DRender::QuickRenderNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender22QuickRenderNodeFactory4Type9quickName(
    Qt3DRender::QuickRenderNodeFactory::Type *self) {
  return &self->quickName;
}

//  writes the data member QByteArray
//      Qt3DRender::QuickRenderNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender22QuickRenderNodeFactory4Type9quickName(
    Qt3DRender::QuickRenderNodeFactory::Type *self,
    const QByteArray *value) {
  self->quickName = *value;
}

//  reads the data member QQmlType
//      Qt3DRender::QuickRenderNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_10Qt3DRender22QuickRenderNodeFactory4Type1t(
    Qt3DRender::QuickRenderNodeFactory::Type *self) {
  return &self->t;
}

//  writes the data member QQmlType
//      Qt3DRender::QuickRenderNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender22QuickRenderNodeFactory4Type1t(
    Qt3DRender::QuickRenderNodeFactory::Type *self,
    const QQmlType *value) {
  self->t = *value;
}

//  reads the data member bool
//      Qt3DRender::QuickRenderNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender22QuickRenderNodeFactory4Type8resolved(
    Qt3DRender::QuickRenderNodeFactory::Type *self) {
  return self->resolved;
}

//  writes the data member bool
//      Qt3DRender::QuickRenderNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender22QuickRenderNodeFactory4Type8resolved(
    Qt3DRender::QuickRenderNodeFactory::Type *self,
    bool value) {
  self->resolved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::QuickRenderNodeFactory::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender22QuickRenderNodeFactory4TypeD1Ev(
    Qt3DRender::QuickRenderNodeFactory::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QuickRenderNodeFactory::Type, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QuickRenderNodeFactory_Type() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QuickRenderNodeFactory::Type>());
}
