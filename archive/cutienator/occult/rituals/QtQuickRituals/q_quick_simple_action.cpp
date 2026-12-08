//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p_p.h>
#include <QtQuick/private/qquickstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlanybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQuickSimpleAction::QQuickSimpleAction(const QQuickStateAction &a, State
//      state)
extern "C" Q_DECL_EXPORT
QQuickSimpleAction *ritual_ZN18QQuickSimpleActionC1ERK17QQuickStateActionNS_5StateE(
    const QQuickStateAction *a,
    QQuickSimpleAction::State state) {
  return new QQuickSimpleAction(*a, state);
}

//  QQuickSimpleAction::~QQuickSimpleAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickSimpleActionD1Ev(QQuickSimpleAction *self) {
  delete self;
}

//  QQuickSimpleAction::QQuickSimpleAction(const QQuickSimpleAction &other)
extern "C" Q_DECL_EXPORT
QQuickSimpleAction *ritual_ZN18QQuickSimpleActionC1ERKS_(
    const QQuickSimpleAction *other) {
  return new QQuickSimpleAction(*other);
}

//  QQuickSimpleAction &QQuickSimpleAction::operator=(const
//      QQuickSimpleAction &other)
extern "C" Q_DECL_EXPORT
QQuickSimpleAction *ritual_ZN18QQuickSimpleActionaSERKS_(
    QQuickSimpleAction *self,
    const QQuickSimpleAction *other) {
  return &(self->operator=(*other));
}

//  void QQuickSimpleAction::setProperty(const QQmlProperty &property)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickSimpleAction11setPropertyERK12QQmlProperty(
    QQuickSimpleAction *self,
    const QQmlProperty *property) {
  self->setProperty(*property);
}

//  const QQmlProperty &QQuickSimpleAction::property() const
extern "C" Q_DECL_EXPORT
QQmlProperty *ritual_ZNK18QQuickSimpleAction8propertyEv(
    const QQuickSimpleAction *self) {
  return new QQmlProperty(self->property());
}

//  void QQuickSimpleAction::setValue(const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickSimpleAction8setValueERK8QVariant(
    QQuickSimpleAction *self,
    const QVariant *value) {
  self->setValue(*value);
}

//  const QVariant &QQuickSimpleAction::value() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QQuickSimpleAction5valueEv(
    const QQuickSimpleAction *self) {
  return new QVariant(self->value());
}

//  void QQuickSimpleAction::setBinding(QQmlAnyBinding binding)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickSimpleAction10setBindingE14QQmlAnyBinding(
    QQuickSimpleAction *self,
    const QQmlAnyBinding *binding) {
  self->setBinding(*binding);
}

//  QQmlAnyBinding QQuickSimpleAction::binding() const
extern "C" Q_DECL_EXPORT
QQmlAnyBinding *ritual_ZNK18QQuickSimpleAction7bindingEv(
    const QQuickSimpleAction *self) {
  return new QQmlAnyBinding(self->binding());
}

//  QObject *QQuickSimpleAction::specifiedObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK18QQuickSimpleAction15specifiedObjectEv(
    const QQuickSimpleAction *self) {
  return self->specifiedObject();
}

//  const QString &QQuickSimpleAction::specifiedProperty() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQuickSimpleAction17specifiedPropertyEv(
    const QQuickSimpleAction *self) {
  return new QString(self->specifiedProperty());
}

//  QQuickStateActionEvent *QQuickSimpleAction::event() const
extern "C" Q_DECL_EXPORT
QQuickStateActionEvent *ritual_ZNK18QQuickSimpleAction5eventEv(
    const QQuickSimpleAction *self) {
  return self->event();
}

//  bool QQuickSimpleAction::reverseEvent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickSimpleAction12reverseEventEv(
    const QQuickSimpleAction *self) {
  return self->reverseEvent();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlProperty QQuickSimpleAction::m_property
extern "C" Q_DECL_EXPORT
QQmlProperty *ritual_get_18QQuickSimpleAction10m_property(
    QQuickSimpleAction *self) {
  return &self->m_property;
}

//  writes the data member QQmlProperty QQuickSimpleAction::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickSimpleAction10m_property(
    QQuickSimpleAction *self,
    const QQmlProperty *value) {
  self->m_property = *value;
}

//  reads the data member QVariant QQuickSimpleAction::m_value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18QQuickSimpleAction7m_value(QQuickSimpleAction *self) {
  return &self->m_value;
}

//  writes the data member QVariant QQuickSimpleAction::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickSimpleAction7m_value(
    QQuickSimpleAction *self,
    const QVariant *value) {
  self->m_value = *value;
}

//  reads the data member QQmlAnyBinding QQuickSimpleAction::m_binding
extern "C" Q_DECL_EXPORT
QQmlAnyBinding *ritual_get_18QQuickSimpleAction9m_binding(
    QQuickSimpleAction *self) {
  return &self->m_binding;
}

//  writes the data member QQmlAnyBinding QQuickSimpleAction::m_binding
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickSimpleAction9m_binding(
    QQuickSimpleAction *self,
    const QQmlAnyBinding *value) {
  self->m_binding = *value;
}

//  reads the data member QObject * QQuickSimpleAction::m_specifiedObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_18QQuickSimpleAction17m_specifiedObject(
    QQuickSimpleAction *self) {
  return self->m_specifiedObject;
}

//  writes the data member QObject * QQuickSimpleAction::m_specifiedObject
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickSimpleAction17m_specifiedObject(
    QQuickSimpleAction *self,
    QObject *value) {
  self->m_specifiedObject = value;
}

//  reads the data member QString QQuickSimpleAction::m_specifiedProperty
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQuickSimpleAction19m_specifiedProperty(
    QQuickSimpleAction *self) {
  return new QString(self->m_specifiedProperty);
}

//  writes the data member QString QQuickSimpleAction::m_specifiedProperty
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickSimpleAction19m_specifiedProperty(
    QQuickSimpleAction *self,
    const QString *value) {
  self->m_specifiedProperty = *value;
}

//  reads the data member QQuickStateActionEvent *
//      QQuickSimpleAction::m_event
extern "C" Q_DECL_EXPORT
QQuickStateActionEvent *ritual_get_18QQuickSimpleAction7m_event(
    QQuickSimpleAction *self) {
  return self->m_event;
}

//  writes the data member QQuickStateActionEvent *
//      QQuickSimpleAction::m_event
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickSimpleAction7m_event(
    QQuickSimpleAction *self,
    QQuickStateActionEvent *value) {
  self->m_event = value;
}

//  reads the data member bool QQuickSimpleAction::m_reverseEvent
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickSimpleAction14m_reverseEvent(
    QQuickSimpleAction *self) {
  return self->m_reverseEvent;
}

//  writes the data member bool QQuickSimpleAction::m_reverseEvent
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickSimpleAction14m_reverseEvent(
    QQuickSimpleAction *self,
    bool value) {
  self->m_reverseEvent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickSimpleAction, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickSimpleAction() {
  return new QMetaType(QMetaType::fromType<QQuickSimpleAction>());
}
