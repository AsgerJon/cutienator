//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickScene
//  2D/6.12.0/Qt3DQuickScene2D/private/qt3dquickscene2dnodefactory_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickScene2D/private/qt3dquickscene2d_global_p.h>
#include <Qt3DQuickScene2D/Qt3DQuickScene2D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene2D/private/qt3dquickscene2dnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QuickScene2DNodeFactory::Type::Type()
extern "C" Q_DECL_EXPORT
Qt3DRender::QuickScene2DNodeFactory::Type *ritual_ZN10Qt3DRender23QuickScene2DNodeFactory4TypeC1Ev() {
  return new Qt3DRender::QuickScene2DNodeFactory::Type();
}

//  Qt3DRender::QuickScene2DNodeFactory::Type::Type(const char *quickName,
//      int major, int minor)
extern "C" Q_DECL_EXPORT
Qt3DRender::QuickScene2DNodeFactory::Type *ritual_ZN10Qt3DRender23QuickScene2DNodeFactory4TypeC1EPKcii(
    const char *quickName,
    int major,
    int minor) {
  return new Qt3DRender::QuickScene2DNodeFactory::Type(
      quickName,
      major,
      minor);
}

//  reads the data member QByteArray
//      Qt3DRender::QuickScene2DNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender23QuickScene2DNodeFactory4Type9quickName(
    Qt3DRender::QuickScene2DNodeFactory::Type *self) {
  return &self->quickName;
}

//  writes the data member QByteArray
//      Qt3DRender::QuickScene2DNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QuickScene2DNodeFactory4Type9quickName(
    Qt3DRender::QuickScene2DNodeFactory::Type *self,
    const QByteArray *value) {
  self->quickName = *value;
}

//  reads the data member QQmlType
//      Qt3DRender::QuickScene2DNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_10Qt3DRender23QuickScene2DNodeFactory4Type1t(
    Qt3DRender::QuickScene2DNodeFactory::Type *self) {
  return &self->t;
}

//  writes the data member QQmlType
//      Qt3DRender::QuickScene2DNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QuickScene2DNodeFactory4Type1t(
    Qt3DRender::QuickScene2DNodeFactory::Type *self,
    const QQmlType *value) {
  self->t = *value;
}

//  reads the data member bool
//      Qt3DRender::QuickScene2DNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender23QuickScene2DNodeFactory4Type8resolved(
    Qt3DRender::QuickScene2DNodeFactory::Type *self) {
  return self->resolved;
}

//  writes the data member bool
//      Qt3DRender::QuickScene2DNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QuickScene2DNodeFactory4Type8resolved(
    Qt3DRender::QuickScene2DNodeFactory::Type *self,
    bool value) {
  self->resolved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::QuickScene2DNodeFactory::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QuickScene2DNodeFactory4TypeD1Ev(
    Qt3DRender::QuickScene2DNodeFactory::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QuickScene2DNodeFactory::Type, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QuickScene2DNodeFactory_Type() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QuickScene2DNodeFactory::Type>());
}
