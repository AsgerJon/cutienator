//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertybindingbase_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertybindingbase_p.h>
#include <QtQml/private/qqmlpropertyindex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlPropertyBindingBase::TargetData::TargetData()
extern "C" Q_DECL_EXPORT
QQmlPropertyBindingBase::TargetData *ritual_ZN23QQmlPropertyBindingBase10TargetDataC1Ev() {
  return new QQmlPropertyBindingBase::TargetData();
}

//  reads the data member QObject *
//      QQmlPropertyBindingBase::TargetData::target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_23QQmlPropertyBindingBase10TargetData6target(
    QQmlPropertyBindingBase::TargetData *self) {
  return self->target;
}

//  writes the data member QObject *
//      QQmlPropertyBindingBase::TargetData::target
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlPropertyBindingBase10TargetData6target(
    QQmlPropertyBindingBase::TargetData *self,
    QObject *value) {
  self->target = value;
}

//  reads the data member QQmlPropertyIndex
//      QQmlPropertyBindingBase::TargetData::targetIndex
extern "C" Q_DECL_EXPORT
QQmlPropertyIndex *ritual_get_23QQmlPropertyBindingBase10TargetData11targetIndex(
    QQmlPropertyBindingBase::TargetData *self) {
  return &self->targetIndex;
}

//  writes the data member QQmlPropertyIndex
//      QQmlPropertyBindingBase::TargetData::targetIndex
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlPropertyBindingBase10TargetData11targetIndex(
    QQmlPropertyBindingBase::TargetData *self,
    const QQmlPropertyIndex *value) {
  self->targetIndex = *value;
}

//  reads the data member HasBoundFunction
//      QQmlPropertyBindingBase::TargetData::hasBoundFunction
extern "C" Q_DECL_EXPORT
QQmlPropertyBindingBase::HasBoundFunction ritual_get_23QQmlPropertyBindingBase10TargetData16hasBoundFunction(
    QQmlPropertyBindingBase::TargetData *self) {
  return self->hasBoundFunction;
}

//  writes the data member HasBoundFunction
//      QQmlPropertyBindingBase::TargetData::hasBoundFunction
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlPropertyBindingBase10TargetData16hasBoundFunction(
    QQmlPropertyBindingBase::TargetData *self,
    QQmlPropertyBindingBase::HasBoundFunction value) {
  self->hasBoundFunction = value;
}

//  reads the data member IsUndefined
//      QQmlPropertyBindingBase::TargetData::isUndefined
extern "C" Q_DECL_EXPORT
QQmlPropertyBindingBase::IsUndefined ritual_get_23QQmlPropertyBindingBase10TargetData11isUndefined(
    QQmlPropertyBindingBase::TargetData *self) {
  return self->isUndefined;
}

//  writes the data member IsUndefined
//      QQmlPropertyBindingBase::TargetData::isUndefined
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlPropertyBindingBase10TargetData11isUndefined(
    QQmlPropertyBindingBase::TargetData *self,
    QQmlPropertyBindingBase::IsUndefined value) {
  self->isUndefined = value;
}

//  reads the data member BindingKind
//      QQmlPropertyBindingBase::TargetData::bindingKind
extern "C" Q_DECL_EXPORT
QQmlPropertyBindingBase::BindingKind ritual_get_23QQmlPropertyBindingBase10TargetData11bindingKind(
    QQmlPropertyBindingBase::TargetData *self) {
  return self->bindingKind;
}

//  writes the data member BindingKind
//      QQmlPropertyBindingBase::TargetData::bindingKind
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlPropertyBindingBase10TargetData11bindingKind(
    QQmlPropertyBindingBase::TargetData *self,
    QQmlPropertyBindingBase::BindingKind value) {
  self->bindingKind = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlPropertyBindingBase::TargetData::~TargetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlPropertyBindingBase10TargetDataD1Ev(
    QQmlPropertyBindingBase::TargetData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyBindingBase::TargetData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyBindingBase_TargetData() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyBindingBase::TargetData>());
}
