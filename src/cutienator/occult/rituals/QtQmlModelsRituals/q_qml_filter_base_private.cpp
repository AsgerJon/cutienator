//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfilterbase_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlfilterbase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlFilterBase *QQmlFilterBasePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlFilterBase *ritual_ZN21QQmlFilterBasePrivate6q_funcEv(
    QQmlFilterBasePrivate *self) {
  return self->q_func();
}

//  const QQmlFilterBase *QQmlFilterBasePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlFilterBase *ritual_ZNK21QQmlFilterBasePrivate6q_funcEv(
    const QQmlFilterBasePrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QQmlFilterBasePrivate::QQmlFilterBasePrivate()
extern "C" Q_DECL_EXPORT
QQmlFilterBasePrivate *ritual_ZN21QQmlFilterBasePrivateC1Ev() {
  return new QQmlFilterBasePrivate();
}

//  reads the data member bool QQmlFilterBasePrivate::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQmlFilterBasePrivate9m_enabled(
    QQmlFilterBasePrivate *self) {
  return self->m_enabled;
}

//  writes the data member bool QQmlFilterBasePrivate::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlFilterBasePrivate9m_enabled(
    QQmlFilterBasePrivate *self,
    bool value) {
  self->m_enabled = value;
}

//  reads the data member bool QQmlFilterBasePrivate::m_inverted
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQmlFilterBasePrivate10m_inverted(
    QQmlFilterBasePrivate *self) {
  return self->m_inverted;
}

//  writes the data member bool QQmlFilterBasePrivate::m_inverted
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlFilterBasePrivate10m_inverted(
    QQmlFilterBasePrivate *self,
    bool value) {
  self->m_inverted = value;
}

//  reads the data member int QQmlFilterBasePrivate::m_filterColumn
extern "C" Q_DECL_EXPORT
int ritual_get_21QQmlFilterBasePrivate14m_filterColumn(
    QQmlFilterBasePrivate *self) {
  return self->m_filterColumn;
}

//  writes the data member int QQmlFilterBasePrivate::m_filterColumn
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlFilterBasePrivate14m_filterColumn(
    QQmlFilterBasePrivate *self,
    int value) {
  self->m_filterColumn = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QQmlFilterBasePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlFilterBasePrivate() {
  return new QMetaType(QMetaType::fromType<QQmlFilterBasePrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
