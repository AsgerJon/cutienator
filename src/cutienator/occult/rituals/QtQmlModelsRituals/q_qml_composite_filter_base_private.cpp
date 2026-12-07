//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlcompositefilterbase_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlcompositefilterbase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlCompositeFilterBase *QQmlCompositeFilterBasePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlCompositeFilterBase *ritual_ZN30QQmlCompositeFilterBasePrivate6q_funcEv(
    QQmlCompositeFilterBasePrivate *self) {
  return self->q_func();
}

//  const QQmlCompositeFilterBase *QQmlCompositeFilterBasePrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QQmlCompositeFilterBase *ritual_ZNK30QQmlCompositeFilterBasePrivate6q_funcEv(
    const QQmlCompositeFilterBasePrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QQmlCompositeFilterBasePrivate::QQmlCompositeFilterBasePrivate()
extern "C" Q_DECL_EXPORT
QQmlCompositeFilterBasePrivate *ritual_ZN30QQmlCompositeFilterBasePrivateC1Ev() {
  return new QQmlCompositeFilterBasePrivate();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QQmlCompositeFilterBasePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlCompositeFilterBasePrivate() {
  return new QMetaType(QMetaType::fromType<QQmlCompositeFilterBasePrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
