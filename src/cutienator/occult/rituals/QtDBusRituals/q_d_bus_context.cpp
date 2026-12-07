//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbuscontext.h, Qt 6.12.0. Changes made here are lost.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbuscontext.h>
#include <QtDBus/qdbusconnection.h>
#include <QtDBus/qdbusmessage.h>
#include <QtCore/qstring.h>

//  QDBusContext::QDBusContext()
extern "C" Q_DECL_EXPORT
QDBusContext *ritual_ZN12QDBusContextC1Ev() {
  return new QDBusContext();
}

//  QDBusContext::~QDBusContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusContextD1Ev(QDBusContext *self) {
  delete self;
}

//  bool QDBusContext::calledFromDBus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QDBusContext14calledFromDBusEv(const QDBusContext *self) {
  return self->calledFromDBus();
}

//  QDBusConnection QDBusContext::connection() const
extern "C" Q_DECL_EXPORT
QDBusConnection *ritual_ZNK12QDBusContext10connectionEv(
    const QDBusContext *self) {
  return new QDBusConnection(self->connection());
}

//  const QDBusMessage &QDBusContext::message() const
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_ZNK12QDBusContext7messageEv(const QDBusContext *self) {
  return new QDBusMessage(self->message());
}

//  bool QDBusContext::isDelayedReply() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QDBusContext14isDelayedReplyEv(const QDBusContext *self) {
  return self->isDelayedReply();
}

//  void QDBusContext::setDelayedReply(bool enable) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QDBusContext15setDelayedReplyEb(
    const QDBusContext *self,
    bool enable) {
  self->setDelayedReply(enable);
}

//  void QDBusContext::sendErrorReply(const QString &name, const QString
//      &msg) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QDBusContext14sendErrorReplyERK7QStringS2_(
    const QDBusContext *self,
    const QString *name,
    const QString *msg) {
  self->sendErrorReply(*name, *msg);
}

//  void QDBusContext::sendErrorReply(QDBusError::ErrorType type, const
//      QString &msg) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12QDBusContext14sendErrorReplyEN10QDBusError9ErrorTypeERK7QString(
    const QDBusContext *self,
    QDBusError::ErrorType type,
    const QString *msg) {
  self->sendErrorReply(type, *msg);
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusContext::QDBusContext(const QDBusContext &other)
extern "C" Q_DECL_EXPORT
QDBusContext *ritual_ZN12QDBusContextC1ERKS_(const QDBusContext *other) {
  return new QDBusContext(*other);
}

//  reads the data member QDBusContextPrivate * QDBusContext::d_ptr
extern "C" Q_DECL_EXPORT
QDBusContextPrivate *ritual_get_12QDBusContext5d_ptr(QDBusContext *self) {
  return self->d_ptr;
}

//  writes the data member QDBusContextPrivate * QDBusContext::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_12QDBusContext5d_ptr(
    QDBusContext *self,
    QDBusContextPrivate *value) {
  self->d_ptr = value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusContext() {
  return new QMetaType(QMetaType::fromType<QDBusContext>());
}

#endif  // !defined(QT_NO_DBUS)
