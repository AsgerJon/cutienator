//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlnotifyingblob_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlnotifyingblob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Only a class built on QQmlNotifyingBlob may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlNotifyingBlob : QQmlNotifyingBlob {
  using QQmlNotifyingBlob::completed;
  using QQmlNotifyingBlob::downloadProgressChanged;
};

//  void QQmlNotifyingBlob::registerCallback(Callback *callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlNotifyingBlob16registerCallbackEPNS_8CallbackE(
    QQmlNotifyingBlob *self,
    QQmlNotifyingBlob::Callback *callback) {
  self->registerCallback(callback);
}

//  void QQmlNotifyingBlob::unregisterCallback(Callback *callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlNotifyingBlob18unregisterCallbackEPNS_8CallbackE(
    QQmlNotifyingBlob *self,
    QQmlNotifyingBlob::Callback *callback) {
  self->unregisterCallback(callback);
}

//  void QQmlNotifyingBlob::completed()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlNotifyingBlob9completedEv(QQmlNotifyingBlob *self) {
  self->completed();
}

//  void QQmlNotifyingBlob::downloadProgressChanged(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlNotifyingBlob23downloadProgressChangedEd(
    QQmlNotifyingBlob *self,
    qreal a0) {
  self->downloadProgressChanged(a0);
}

//  void QQmlNotifyingBlob::completed()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlNotifyingBlob9completedEv(QQmlNotifyingBlob *self) {
  static_cast<OwnQQmlNotifyingBlob *>(self)->OwnQQmlNotifyingBlob::completed();
}

//  void QQmlNotifyingBlob::downloadProgressChanged(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlNotifyingBlob23downloadProgressChangedEd(
    QQmlNotifyingBlob *self,
    qreal a0) {
  static_cast<OwnQQmlNotifyingBlob *>(self)->OwnQQmlNotifyingBlob::downloadProgressChanged(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<Callback *> QQmlNotifyingBlob::m_callbacks
extern "C" Q_DECL_EXPORT
QList<QQmlNotifyingBlob::Callback *> *ritual_get_17QQmlNotifyingBlob11m_callbacks(
    QQmlNotifyingBlob *self) {
  return &self->m_callbacks;
}

//  writes the data member QList<Callback *> QQmlNotifyingBlob::m_callbacks
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlNotifyingBlob11m_callbacks(
    QQmlNotifyingBlob *self,
    const QList<QQmlNotifyingBlob::Callback *> *value) {
  self->m_callbacks = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlNotifyingBlob, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNotifyingBlob() {
  return new QMetaType(QMetaType::fromType<QQmlNotifyingBlob>());
}
