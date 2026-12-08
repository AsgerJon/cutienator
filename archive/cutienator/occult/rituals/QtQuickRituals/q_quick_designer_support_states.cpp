//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdesignersupportstates_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_designer)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignersupportstates_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>

//  bool QQuickDesignerSupportStates::isStateActive(QObject *object,
//      QQmlContext *context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QQuickDesignerSupportStates13isStateActiveEP7QObjectP11QQmlContext(
    QObject *object,
    QQmlContext *context) {
  return QQuickDesignerSupportStates::isStateActive(object, context);
}

//  void QQuickDesignerSupportStates::activateState(QObject *object,
//      QQmlContext *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickDesignerSupportStates13activateStateEP7QObjectP11QQmlContext(
    QObject *object,
    QQmlContext *context) {
  QQuickDesignerSupportStates::activateState(object, context);
}

//  void QQuickDesignerSupportStates::deactivateState(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickDesignerSupportStates15deactivateStateEP7QObject(
    QObject *object) {
  QQuickDesignerSupportStates::deactivateState(object);
}

//  bool QQuickDesignerSupportStates::changeValueInRevertList(QObject *state,
//      QObject *target, const QQuickDesignerSupport::PropertyName
//      &propertyName, const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QQuickDesignerSupportStates23changeValueInRevertListEP7QObjectS1_RK10QByteArrayRK8QVariant(
    QObject *state,
    QObject *target,
    const QByteArray *propertyName,
    const QVariant *value) {
  return QQuickDesignerSupportStates::changeValueInRevertList(
      state,
      target,
      *propertyName,
      *value);
}

//  bool QQuickDesignerSupportStates::updateStateBinding(QObject *state,
//      QObject *target, const QQuickDesignerSupport::PropertyName
//      &propertyName, const QString &expression)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QQuickDesignerSupportStates18updateStateBindingEP7QObjectS1_RK10QByteArrayRK7QString(
    QObject *state,
    QObject *target,
    const QByteArray *propertyName,
    const QString *expression) {
  return QQuickDesignerSupportStates::updateStateBinding(
      state,
      target,
      *propertyName,
      *expression);
}

//  bool QQuickDesignerSupportStates::resetStateProperty(QObject *state,
//      QObject *target, const QQuickDesignerSupport::PropertyName
//      &propertyName, const QVariant &a3)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QQuickDesignerSupportStates18resetStatePropertyEP7QObjectS1_RK10QByteArrayRK8QVariant(
    QObject *state,
    QObject *target,
    const QByteArray *propertyName,
    const QVariant *a3) {
  return QQuickDesignerSupportStates::resetStateProperty(
      state,
      target,
      *propertyName,
      *a3);
}

//  QQuickDesignerSupportStates::~QQuickDesignerSupportStates()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickDesignerSupportStatesD1Ev(
    QQuickDesignerSupportStates *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_designer)

//  QQuickDesignerSupportStates::QQuickDesignerSupportStates()
extern "C" Q_DECL_EXPORT
QQuickDesignerSupportStates *ritual_ZN27QQuickDesignerSupportStatesC1Ev() {
  return new QQuickDesignerSupportStates();
}

//  QQuickDesignerSupportStates::QQuickDesignerSupportStates(const
//      QQuickDesignerSupportStates &other)
extern "C" Q_DECL_EXPORT
QQuickDesignerSupportStates *ritual_ZN27QQuickDesignerSupportStatesC1ERKS_(
    const QQuickDesignerSupportStates *other) {
  return new QQuickDesignerSupportStates(*other);
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_designer)

//  the QMetaType of QQuickDesignerSupportStates, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDesignerSupportStates() {
  return new QMetaType(QMetaType::fromType<QQuickDesignerSupportStates>());
}

#endif  // QT_CONFIG(quick_designer)
