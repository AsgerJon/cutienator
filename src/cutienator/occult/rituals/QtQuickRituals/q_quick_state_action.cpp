//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstate_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qlist.h>

//  QQuickStateAction::QQuickStateAction()
extern "C" Q_DECL_EXPORT
QQuickStateAction *ritual_ZN17QQuickStateActionC1Ev() {
  return new QQuickStateAction();
}

//  QQuickStateAction::QQuickStateAction(QObject *a0, const QString &a1,
//      const QVariant &a2)
extern "C" Q_DECL_EXPORT
QQuickStateAction *ritual_ZN17QQuickStateActionC1EP7QObjectRK7QStringRK8QVariant(
    QObject *a0,
    const QString *a1,
    const QVariant *a2) {
  return new QQuickStateAction(a0, *a1, *a2);
}

//  QQuickStateAction::QQuickStateAction(QObject *a0, const QQmlProperty
//      &property, const QString &a2, const QVariant &a3)
extern "C" Q_DECL_EXPORT
QQuickStateAction *ritual_ZN17QQuickStateActionC1EP7QObjectRK12QQmlPropertyRK7QStringRK8QVariant(
    QObject *a0,
    const QQmlProperty *property,
    const QString *a2,
    const QVariant *a3) {
  return new QQuickStateAction(a0, *property, *a2, *a3);
}

//  void QQuickStateAction::deleteFromBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickStateAction17deleteFromBindingEv(
    QQuickStateAction *self) {
  self->deleteFromBinding();
}

//  QQuickStateAction::~QQuickStateAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickStateActionD1Ev(QQuickStateAction *self) {
  delete self;
}

//  QList<QQuickStateAction>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickStateAction> *ritual_list_make_QQuickStateAction() {
  return new QList<QQuickStateAction>();
}

//  void QList<QQuickStateAction>::append(const QQuickStateAction &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickStateAction(
    QList<QQuickStateAction> *self,
    const QQuickStateAction *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickStateAction>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickStateAction(
    const QList<QQuickStateAction> *self) {
  return self->size();
}

//  const QQuickStateAction &QList<QQuickStateAction>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickStateAction *ritual_list_at_QQuickStateAction(
    const QList<QQuickStateAction> *self,
    long long index) {
  return new QQuickStateAction(self->at(index));
}

//  QList<QQuickStateAction>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickStateAction(QList<QQuickStateAction> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmlanybinding_p.h>

//  QQuickStateAction::QQuickStateAction(const QQuickStateAction &other)
extern "C" Q_DECL_EXPORT
QQuickStateAction *ritual_ZN17QQuickStateActionC1ERKS_(
    const QQuickStateAction *other) {
  return new QQuickStateAction(*other);
}

//  reads the data member bool QQuickStateAction::restore
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickStateAction7restore(QQuickStateAction *self) {
  return self->restore;
}

//  writes the data member bool QQuickStateAction::restore
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction7restore(
    QQuickStateAction *self,
    bool value) {
  self->restore = value;
}

//  reads the data member bool QQuickStateAction::actionDone
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickStateAction10actionDone(QQuickStateAction *self) {
  return self->actionDone;
}

//  writes the data member bool QQuickStateAction::actionDone
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction10actionDone(
    QQuickStateAction *self,
    bool value) {
  self->actionDone = value;
}

//  reads the data member bool QQuickStateAction::reverseEvent
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickStateAction12reverseEvent(QQuickStateAction *self) {
  return self->reverseEvent;
}

//  writes the data member bool QQuickStateAction::reverseEvent
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction12reverseEvent(
    QQuickStateAction *self,
    bool value) {
  self->reverseEvent = value;
}

//  reads the data member bool QQuickStateAction::deletableToBinding
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickStateAction18deletableToBinding(
    QQuickStateAction *self) {
  return self->deletableToBinding;
}

//  writes the data member bool QQuickStateAction::deletableToBinding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction18deletableToBinding(
    QQuickStateAction *self,
    bool value) {
  self->deletableToBinding = value;
}

//  reads the data member QQmlProperty QQuickStateAction::property
extern "C" Q_DECL_EXPORT
QQmlProperty *ritual_get_17QQuickStateAction8property(
    QQuickStateAction *self) {
  return &self->property;
}

//  writes the data member QQmlProperty QQuickStateAction::property
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction8property(
    QQuickStateAction *self,
    const QQmlProperty *value) {
  self->property = *value;
}

//  reads the data member QVariant QQuickStateAction::fromValue
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_17QQuickStateAction9fromValue(QQuickStateAction *self) {
  return &self->fromValue;
}

//  writes the data member QVariant QQuickStateAction::fromValue
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction9fromValue(
    QQuickStateAction *self,
    const QVariant *value) {
  self->fromValue = *value;
}

//  reads the data member QVariant QQuickStateAction::toValue
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_17QQuickStateAction7toValue(QQuickStateAction *self) {
  return &self->toValue;
}

//  writes the data member QVariant QQuickStateAction::toValue
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction7toValue(
    QQuickStateAction *self,
    const QVariant *value) {
  self->toValue = *value;
}

//  reads the data member QQmlAnyBinding QQuickStateAction::fromBinding
extern "C" Q_DECL_EXPORT
QQmlAnyBinding *ritual_get_17QQuickStateAction11fromBinding(
    QQuickStateAction *self) {
  return &self->fromBinding;
}

//  writes the data member QQmlAnyBinding QQuickStateAction::fromBinding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction11fromBinding(
    QQuickStateAction *self,
    const QQmlAnyBinding *value) {
  self->fromBinding = *value;
}

//  reads the data member QQmlAnyBinding QQuickStateAction::toBinding
extern "C" Q_DECL_EXPORT
QQmlAnyBinding *ritual_get_17QQuickStateAction9toBinding(
    QQuickStateAction *self) {
  return &self->toBinding;
}

//  writes the data member QQmlAnyBinding QQuickStateAction::toBinding
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction9toBinding(
    QQuickStateAction *self,
    const QQmlAnyBinding *value) {
  self->toBinding = *value;
}

//  reads the data member QQuickStateActionEvent * QQuickStateAction::event
extern "C" Q_DECL_EXPORT
QQuickStateActionEvent *ritual_get_17QQuickStateAction5event(
    QQuickStateAction *self) {
  return self->event;
}

//  writes the data member QQuickStateActionEvent * QQuickStateAction::event
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction5event(
    QQuickStateAction *self,
    QQuickStateActionEvent *value) {
  self->event = value;
}

//  reads the data member QObject * QQuickStateAction::specifiedObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_17QQuickStateAction15specifiedObject(
    QQuickStateAction *self) {
  return self->specifiedObject;
}

//  writes the data member QObject * QQuickStateAction::specifiedObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction15specifiedObject(
    QQuickStateAction *self,
    QObject *value) {
  self->specifiedObject = value;
}

//  reads the data member QString QQuickStateAction::specifiedProperty
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickStateAction17specifiedProperty(
    QQuickStateAction *self) {
  return new QString(self->specifiedProperty);
}

//  writes the data member QString QQuickStateAction::specifiedProperty
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickStateAction17specifiedProperty(
    QQuickStateAction *self,
    const QString *value) {
  self->specifiedProperty = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStateAction, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStateAction() {
  return new QMetaType(QMetaType::fromType<QQuickStateAction>());
}

//  the QMetaType of QList<QQuickStateAction>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickStateAction() {
  return new QMetaType(QMetaType::fromType<QList<QQuickStateAction>>());
}

//  the QMetaSequence of QList<QQuickStateAction>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickStateAction() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickStateAction>>());
}
