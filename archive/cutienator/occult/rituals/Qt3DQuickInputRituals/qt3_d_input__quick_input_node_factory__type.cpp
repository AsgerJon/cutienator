//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickInput
//  /6.12.0/Qt3DQuickInput/private/qt3dquickinputnodefactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickInput/private/qt3dquickinput_global_p.h>
#include <Qt3DQuickInput/Qt3DQuickInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickInput/private/qt3dquickinputnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QuickInputNodeFactory::Type::Type()
extern "C" Q_DECL_EXPORT
Qt3DInput::QuickInputNodeFactory::Type *ritual_ZN9Qt3DInput21QuickInputNodeFactory4TypeC1Ev() {
  return new Qt3DInput::QuickInputNodeFactory::Type();
}

//  Qt3DInput::QuickInputNodeFactory::Type::Type(const char *quickName, int
//      major, int minor)
extern "C" Q_DECL_EXPORT
Qt3DInput::QuickInputNodeFactory::Type *ritual_ZN9Qt3DInput21QuickInputNodeFactory4TypeC1EPKcii(
    const char *quickName,
    int major,
    int minor) {
  return new Qt3DInput::QuickInputNodeFactory::Type(quickName, major, minor);
}

//  reads the data member QByteArray
//      Qt3DInput::QuickInputNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_9Qt3DInput21QuickInputNodeFactory4Type9quickName(
    Qt3DInput::QuickInputNodeFactory::Type *self) {
  return &self->quickName;
}

//  writes the data member QByteArray
//      Qt3DInput::QuickInputNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput21QuickInputNodeFactory4Type9quickName(
    Qt3DInput::QuickInputNodeFactory::Type *self,
    const QByteArray *value) {
  self->quickName = *value;
}

//  reads the data member QQmlType Qt3DInput::QuickInputNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_9Qt3DInput21QuickInputNodeFactory4Type1t(
    Qt3DInput::QuickInputNodeFactory::Type *self) {
  return &self->t;
}

//  writes the data member QQmlType Qt3DInput::QuickInputNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput21QuickInputNodeFactory4Type1t(
    Qt3DInput::QuickInputNodeFactory::Type *self,
    const QQmlType *value) {
  self->t = *value;
}

//  reads the data member bool
//      Qt3DInput::QuickInputNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput21QuickInputNodeFactory4Type8resolved(
    Qt3DInput::QuickInputNodeFactory::Type *self) {
  return self->resolved;
}

//  writes the data member bool
//      Qt3DInput::QuickInputNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput21QuickInputNodeFactory4Type8resolved(
    Qt3DInput::QuickInputNodeFactory::Type *self,
    bool value) {
  self->resolved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DInput::QuickInputNodeFactory::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput21QuickInputNodeFactory4TypeD1Ev(
    Qt3DInput::QuickInputNodeFactory::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QuickInputNodeFactory::Type, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QuickInputNodeFactory_Type() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QuickInputNodeFactory::Type>());
}
