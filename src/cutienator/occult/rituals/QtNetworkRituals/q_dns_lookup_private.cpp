//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(dnslookup)
#include <QtNetwork/qdnslookup.h>
#endif
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qdnslookup_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QDnsLookupPrivate that Python can take functions over in. Every QDnsLookupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQDnsLookupPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQDnsLookupPrivate : public QDnsLookupPrivate {
public:
  using QDnsLookupPrivate::QDnsLookupPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDnsLookupPrivateCall0 cuteCall = reinterpret_cast<CuteQDnsLookupPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QDnsLookupPrivate::QDnsLookupPrivate()
extern "C" Q_DECL_EXPORT
QDnsLookupPrivate *ritual_ZN17QDnsLookupPrivateC1Ev() {
  return new CuteQDnsLookupPrivate();
}

//  void QDnsLookupPrivate::nameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDnsLookupPrivate11nameChangedEv(QDnsLookupPrivate *self) {
  self->nameChanged();
}

//  size_t QDnsLookupPrivate::_qt_property_name_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN17QDnsLookupPrivate24_qt_property_name_offsetEv() {
  return QDnsLookupPrivate::_qt_property_name_offset();
}

//  void QDnsLookupPrivate::nameserverChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDnsLookupPrivate17nameserverChangedEv(
    QDnsLookupPrivate *self) {
  self->nameserverChanged();
}

//  size_t QDnsLookupPrivate::_qt_property_nameserver_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN17QDnsLookupPrivate30_qt_property_nameserver_offsetEv() {
  return QDnsLookupPrivate::_qt_property_nameserver_offset();
}

//  void QDnsLookupPrivate::typeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDnsLookupPrivate11typeChangedEv(QDnsLookupPrivate *self) {
  self->typeChanged();
}

//  size_t QDnsLookupPrivate::_qt_property_type_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN17QDnsLookupPrivate24_qt_property_type_offsetEv() {
  return QDnsLookupPrivate::_qt_property_type_offset();
}

//  void QDnsLookupPrivate::nameserverPortChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDnsLookupPrivate21nameserverPortChangedEv(
    QDnsLookupPrivate *self) {
  self->nameserverPortChanged();
}

//  size_t QDnsLookupPrivate::_qt_property_port_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN17QDnsLookupPrivate24_qt_property_port_offsetEv() {
  return QDnsLookupPrivate::_qt_property_port_offset();
}

//  void QDnsLookupPrivate::nameserverProtocolChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDnsLookupPrivate25nameserverProtocolChangedEv(
    QDnsLookupPrivate *self) {
  self->nameserverProtocolChanged();
}

//  size_t QDnsLookupPrivate::_qt_property_protocol_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN17QDnsLookupPrivate28_qt_property_protocol_offsetEv() {
  return QDnsLookupPrivate::_qt_property_protocol_offset();
}

//  QDnsLookup *QDnsLookupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QDnsLookup *ritual_ZN17QDnsLookupPrivate6q_funcEv(QDnsLookupPrivate *self) {
  return self->q_func();
}

//  const QDnsLookup *QDnsLookupPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QDnsLookup *ritual_ZNK17QDnsLookupPrivate6q_funcEv(
    const QDnsLookupPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

//  reads the data member QDnsLookupReply QDnsLookupPrivate::reply
extern "C" Q_DECL_EXPORT
QDnsLookupReply *ritual_get_17QDnsLookupPrivate5reply(
    QDnsLookupPrivate *self) {
  return &self->reply;
}

//  writes the data member QDnsLookupReply QDnsLookupPrivate::reply
extern "C" Q_DECL_EXPORT
void ritual_set_17QDnsLookupPrivate5reply(
    QDnsLookupPrivate *self,
    const QDnsLookupReply *value) {
  self->reply = *value;
}

//  reads the data member QDnsLookupRunnable * QDnsLookupPrivate::runnable
extern "C" Q_DECL_EXPORT
QDnsLookupRunnable *ritual_get_17QDnsLookupPrivate8runnable(
    QDnsLookupPrivate *self) {
  return self->runnable;
}

//  writes the data member QDnsLookupRunnable * QDnsLookupPrivate::runnable
extern "C" Q_DECL_EXPORT
void ritual_set_17QDnsLookupPrivate8runnable(
    QDnsLookupPrivate *self,
    QDnsLookupRunnable *value) {
  self->runnable = value;
}

//  reads the data member bool QDnsLookupPrivate::isFinished
extern "C" Q_DECL_EXPORT
bool ritual_get_17QDnsLookupPrivate10isFinished(QDnsLookupPrivate *self) {
  return self->isFinished;
}

//  writes the data member bool QDnsLookupPrivate::isFinished
extern "C" Q_DECL_EXPORT
void ritual_set_17QDnsLookupPrivate10isFinished(
    QDnsLookupPrivate *self,
    bool value) {
  self->isFinished = value;
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtNetwork/qsslconfiguration.h>

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

#if QT_CONFIG(ssl)
//  reads the data member std::optional<QSslConfiguration>
//      QDnsLookupPrivate::sslConfiguration
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_get_17QDnsLookupPrivate16sslConfiguration(
    QDnsLookupPrivate *self) {
  return [](std::optional<QSslConfiguration> given) -> QSslConfiguration * {
    return given ? new QSslConfiguration(std::move(*given)) : nullptr;
  }(self->sslConfiguration);
}
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
//  writes the data member std::optional<QSslConfiguration>
//      QDnsLookupPrivate::sslConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_17QDnsLookupPrivate16sslConfiguration(
    QDnsLookupPrivate *self,
    const QSslConfiguration *value) {
  self->sslConfiguration = value ? std::optional<QSslConfiguration>(*value) : std::optional<QSslConfiguration>();
}
#endif  // QT_CONFIG(ssl)

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dnslookup)
#if QT_CONFIG(dnslookup)

//  a Python function taken by a CuteQDnsLookupPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDnsLookupPrivate(
    QDnsLookupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDnsLookupPrivate *>(self)->take(key, call);
}

//  the QMetaType of QDnsLookupPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDnsLookupPrivate() {
  return new QMetaType(QMetaType::fromType<QDnsLookupPrivate>());
}

#endif  // QT_CONFIG(dnslookup)
#endif  // QT_CONFIG(dnslookup)
