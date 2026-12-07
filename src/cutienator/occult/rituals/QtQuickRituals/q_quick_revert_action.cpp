//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>

//  QQuickRevertAction::QQuickRevertAction()
extern "C" Q_DECL_EXPORT
QQuickRevertAction *ritual_ZN18QQuickRevertActionC1Ev() {
  return new QQuickRevertAction();
}

//  QQuickRevertAction::QQuickRevertAction(const QQmlProperty &prop)
extern "C" Q_DECL_EXPORT
QQuickRevertAction *ritual_ZN18QQuickRevertActionC1ERK12QQmlProperty(
    const QQmlProperty *prop) {
  return new QQuickRevertAction(*prop);
}

//  QQuickRevertAction::QQuickRevertAction(QQuickStateActionEvent *e)
extern "C" Q_DECL_EXPORT
QQuickRevertAction *ritual_ZN18QQuickRevertActionC1EP22QQuickStateActionEvent(
    QQuickStateActionEvent *e) {
  return new QQuickRevertAction(e);
}

//  QQuickRevertAction::~QQuickRevertAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickRevertActionD1Ev(QQuickRevertAction *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickRevertAction::QQuickRevertAction(const QQuickRevertAction &other)
extern "C" Q_DECL_EXPORT
QQuickRevertAction *ritual_ZN18QQuickRevertActionC1ERKS_(
    const QQuickRevertAction *other) {
  return new QQuickRevertAction(*other);
}

//  reads the data member QQmlProperty QQuickRevertAction::property
extern "C" Q_DECL_EXPORT
QQmlProperty *ritual_get_18QQuickRevertAction8property(
    QQuickRevertAction *self) {
  return &self->property;
}

//  writes the data member QQmlProperty QQuickRevertAction::property
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickRevertAction8property(
    QQuickRevertAction *self,
    const QQmlProperty *value) {
  self->property = *value;
}

//  reads the data member QQuickStateActionEvent * QQuickRevertAction::event
extern "C" Q_DECL_EXPORT
QQuickStateActionEvent *ritual_get_18QQuickRevertAction5event(
    QQuickRevertAction *self) {
  return self->event;
}

//  writes the data member QQuickStateActionEvent * QQuickRevertAction::event
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickRevertAction5event(
    QQuickRevertAction *self,
    QQuickStateActionEvent *value) {
  self->event = value;
}

//  QList<QQuickRevertAction>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickRevertAction> *ritual_list_make_QQuickRevertAction() {
  return new QList<QQuickRevertAction>();
}

//  void QList<QQuickRevertAction>::append(const QQuickRevertAction &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickRevertAction(
    QList<QQuickRevertAction> *self,
    const QQuickRevertAction *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickRevertAction>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickRevertAction(
    const QList<QQuickRevertAction> *self) {
  return self->size();
}

//  const QQuickRevertAction &QList<QQuickRevertAction>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickRevertAction *ritual_list_at_QQuickRevertAction(
    const QList<QQuickRevertAction> *self,
    long long index) {
  return new QQuickRevertAction(self->at(index));
}

//  QList<QQuickRevertAction>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickRevertAction(QList<QQuickRevertAction> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickRevertAction, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRevertAction() {
  return new QMetaType(QMetaType::fromType<QQuickRevertAction>());
}

//  the QMetaType of QList<QQuickRevertAction>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickRevertAction() {
  return new QMetaType(QMetaType::fromType<QList<QQuickRevertAction>>());
}

//  the QMetaSequence of QList<QQuickRevertAction>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickRevertAction() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickRevertAction>>());
}
