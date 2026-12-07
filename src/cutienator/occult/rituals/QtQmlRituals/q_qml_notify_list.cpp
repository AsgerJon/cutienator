//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlnotifylist_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlnotifylist_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlNotifyList::layout()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlNotifyList6layoutEv(QQmlNotifyList *self) {
  self->layout();
}

//  void QQmlNotifyList::layout(QQmlNotifierEndpoint *endpoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlNotifyList6layoutEP20QQmlNotifierEndpoint(
    QQmlNotifyList *self,
    QQmlNotifierEndpoint *endpoint) {
  self->layout(endpoint);
}

//  QQmlNotifyList::~QQmlNotifyList()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlNotifyListD1Ev(QQmlNotifyList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlNotifyList::QQmlNotifyList()
extern "C" Q_DECL_EXPORT
QQmlNotifyList *ritual_ZN14QQmlNotifyListC1Ev() {
  return new QQmlNotifyList();
}

//  QQmlNotifyList::QQmlNotifyList(const QQmlNotifyList &other)
extern "C" Q_DECL_EXPORT
QQmlNotifyList *ritual_ZN14QQmlNotifyListC1ERKS_(
    const QQmlNotifyList *other) {
  return new QQmlNotifyList(*other);
}

//  reads the data member QQmlNotifierEndpoint * QQmlNotifyList::todo
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint *ritual_get_14QQmlNotifyList4todo(
    QQmlNotifyList *self) {
  return self->todo;
}

//  writes the data member QQmlNotifierEndpoint * QQmlNotifyList::todo
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlNotifyList4todo(
    QQmlNotifyList *self,
    QQmlNotifierEndpoint *value) {
  self->todo = value;
}

//  reads the data member QQmlNotifierEndpoint ** QQmlNotifyList::notifies
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint **ritual_get_14QQmlNotifyList8notifies(
    QQmlNotifyList *self) {
  return self->notifies;
}

//  writes the data member QQmlNotifierEndpoint ** QQmlNotifyList::notifies
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlNotifyList8notifies(
    QQmlNotifyList *self,
    QQmlNotifierEndpoint **value) {
  self->notifies = value;
}

//  reads the data member quint16 QQmlNotifyList::maximumTodoIndex
extern "C" Q_DECL_EXPORT
quint16 ritual_get_14QQmlNotifyList16maximumTodoIndex(QQmlNotifyList *self) {
  return self->maximumTodoIndex;
}

//  writes the data member quint16 QQmlNotifyList::maximumTodoIndex
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlNotifyList16maximumTodoIndex(
    QQmlNotifyList *self,
    quint16 value) {
  self->maximumTodoIndex = value;
}

//  reads the data member quint16 QQmlNotifyList::notifiesSize
extern "C" Q_DECL_EXPORT
quint16 ritual_get_14QQmlNotifyList12notifiesSize(QQmlNotifyList *self) {
  return self->notifiesSize;
}

//  writes the data member quint16 QQmlNotifyList::notifiesSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlNotifyList12notifiesSize(
    QQmlNotifyList *self,
    quint16 value) {
  self->notifiesSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlNotifyList, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNotifyList() {
  return new QMetaType(QMetaType::fromType<QQmlNotifyList>());
}
