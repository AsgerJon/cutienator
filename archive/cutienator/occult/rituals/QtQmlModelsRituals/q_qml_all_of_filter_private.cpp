//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlalloffilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlalloffilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlAllOfFilter *QQmlAllOfFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlAllOfFilter *ritual_ZN22QQmlAllOfFilterPrivate6q_funcEv(
    QQmlAllOfFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlAllOfFilter *QQmlAllOfFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlAllOfFilter *ritual_ZNK22QQmlAllOfFilterPrivate6q_funcEv(
    const QQmlAllOfFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QQmlAllOfFilterPrivate::QQmlAllOfFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlAllOfFilterPrivate *ritual_ZN22QQmlAllOfFilterPrivateC1Ev() {
  return new QQmlAllOfFilterPrivate();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QQmlAllOfFilterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAllOfFilterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlAllOfFilterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
