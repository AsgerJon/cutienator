//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationnodefactory_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/private/qt3dquickanimationnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QuickAnimationNodeFactory::Type::Type()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QuickAnimationNodeFactory::Type *ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory4TypeC1Ev() {
  return new Qt3DAnimation::QuickAnimationNodeFactory::Type();
}

//  Qt3DAnimation::QuickAnimationNodeFactory::Type::Type(const char
//      *quickName, int major, int minor)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QuickAnimationNodeFactory::Type *ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory4TypeC1EPKcii(
    const char *quickName,
    int major,
    int minor) {
  return new Qt3DAnimation::QuickAnimationNodeFactory::Type(
      quickName,
      major,
      minor);
}

//  reads the data member QByteArray
//      Qt3DAnimation::QuickAnimationNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13Qt3DAnimation25QuickAnimationNodeFactory4Type9quickName(
    Qt3DAnimation::QuickAnimationNodeFactory::Type *self) {
  return &self->quickName;
}

//  writes the data member QByteArray
//      Qt3DAnimation::QuickAnimationNodeFactory::Type::quickName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QuickAnimationNodeFactory4Type9quickName(
    Qt3DAnimation::QuickAnimationNodeFactory::Type *self,
    const QByteArray *value) {
  self->quickName = *value;
}

//  reads the data member QQmlType
//      Qt3DAnimation::QuickAnimationNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_13Qt3DAnimation25QuickAnimationNodeFactory4Type1t(
    Qt3DAnimation::QuickAnimationNodeFactory::Type *self) {
  return &self->t;
}

//  writes the data member QQmlType
//      Qt3DAnimation::QuickAnimationNodeFactory::Type::t
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QuickAnimationNodeFactory4Type1t(
    Qt3DAnimation::QuickAnimationNodeFactory::Type *self,
    const QQmlType *value) {
  self->t = *value;
}

//  reads the data member bool
//      Qt3DAnimation::QuickAnimationNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
bool ritual_get_13Qt3DAnimation25QuickAnimationNodeFactory4Type8resolved(
    Qt3DAnimation::QuickAnimationNodeFactory::Type *self) {
  return self->resolved;
}

//  writes the data member bool
//      Qt3DAnimation::QuickAnimationNodeFactory::Type::resolved
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QuickAnimationNodeFactory4Type8resolved(
    Qt3DAnimation::QuickAnimationNodeFactory::Type *self,
    bool value) {
  self->resolved = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DAnimation::QuickAnimationNodeFactory::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation25QuickAnimationNodeFactory4TypeD1Ev(
    Qt3DAnimation::QuickAnimationNodeFactory::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QuickAnimationNodeFactory::Type, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QuickAnimationNodeFactory_Type() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QuickAnimationNodeFactory::Type>());
}
