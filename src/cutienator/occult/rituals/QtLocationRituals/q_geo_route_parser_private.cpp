//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeorouteparser_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeorouteparser_p.h>
#include <QtLocation/private/qgeorouteparser_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtLocation/qgeorouterequest.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <cstring>

//  A QGeoRouteParserPrivate that Python can take functions over in. Every QGeoRouteParserPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQGeoRouteParserPrivateCall0)(const void *, QList<QGeoRoute> *, QString *, const QByteArray *, int *);
typedef const QUrl * (*CuteQGeoRouteParserPrivateCall1)(const void *, const QGeoRouteRequest *, const QString *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGeoRouteParserPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGeoRouteParserPrivate : public QGeoRouteParserPrivate {
public:
  using QGeoRouteParserPrivate::QGeoRouteParserPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK22QGeoRouteParserPrivate10parseReplyER5QListI9QGeoRouteER7QStringRK10QByteArray")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QGeoRouteParserPrivate10requestUrlERK16QGeoRouteRequestRK7QString")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  QGeoRouteReply::Error
  //      QGeoRouteParserPrivate::parseReply(QList<QGeoRoute> &routes,
  //      QString &errorString, const QByteArray &reply) const
  QGeoRouteReply::Error parseReply(
      QList<QGeoRoute> &routes,
      QString &errorString,
      const QByteArray &reply) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQGeoRouteParserPrivateCall0 call = reinterpret_cast<CuteQGeoRouteParserPrivateCall0>(taken[0]);
      int given = call(this, &routes, &errorString, &reply, &handled);
      if (handled) return static_cast<QGeoRouteReply::Error>(given);
    }
    return QGeoRouteReply::Error();
  }

  //  QUrl QGeoRouteParserPrivate::requestUrl(const QGeoRouteRequest
  //      &request, const QString &prefix) const
  QUrl requestUrl(
      const QGeoRouteRequest &request,
      const QString &prefix) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQGeoRouteParserPrivateCall1 call = reinterpret_cast<CuteQGeoRouteParserPrivateCall1>(taken[1]);
      const QUrl * given = call(this, &request, &prefix, &handled);
      if (handled && given) return *given;
    }
    return QUrl();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQGeoRouteParserPrivateCall2 call = reinterpret_cast<CuteQGeoRouteParserPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGeoRouteParser *QGeoRouteParserPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGeoRouteParser *ritual_ZN22QGeoRouteParserPrivate6q_funcEv(
    QGeoRouteParserPrivate *self) {
  return self->q_func();
}

//  const QGeoRouteParser *QGeoRouteParserPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGeoRouteParser *ritual_ZNK22QGeoRouteParserPrivate6q_funcEv(
    const QGeoRouteParserPrivate *self) {
  return self->q_func();
}

//  QGeoRouteParserPrivate::~QGeoRouteParserPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGeoRouteParserPrivateD1Ev(QGeoRouteParserPrivate *self) {
  delete self;
}

//  QGeoRouteReply::Error QGeoRouteParserPrivate::parseReply(QList<QGeoRoute>
//      &routes, QString &errorString, const QByteArray &reply) const
extern "C" Q_DECL_EXPORT
QGeoRouteReply::Error ritual_ZNK22QGeoRouteParserPrivate10parseReplyER5QListI9QGeoRouteER7QStringRK10QByteArray(
    const QGeoRouteParserPrivate *self,
    QList<QGeoRoute> *routes,
    QString *errorString,
    const QByteArray *reply) {
  return self->parseReply(*routes, *errorString, *reply);
}

//  QUrl QGeoRouteParserPrivate::requestUrl(const QGeoRouteRequest &request,
//      const QString &prefix) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK22QGeoRouteParserPrivate10requestUrlERK16QGeoRouteRequestRK7QString(
    const QGeoRouteParserPrivate *self,
    const QGeoRouteRequest *request,
    const QString *prefix) {
  return new QUrl(self->requestUrl(*request, *prefix));
}

//  a Python function taken by a CuteQGeoRouteParserPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoRouteParserPrivate(
    QGeoRouteParserPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoRouteParserPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGeoRouteParser::TrafficSide
//      QGeoRouteParserPrivate::trafficSide
extern "C" Q_DECL_EXPORT
QGeoRouteParser::TrafficSide ritual_get_22QGeoRouteParserPrivate11trafficSide(
    QGeoRouteParserPrivate *self) {
  return self->trafficSide;
}

//  writes the data member QGeoRouteParser::TrafficSide
//      QGeoRouteParserPrivate::trafficSide
extern "C" Q_DECL_EXPORT
void ritual_set_22QGeoRouteParserPrivate11trafficSide(
    QGeoRouteParserPrivate *self,
    QGeoRouteParser::TrafficSide value) {
  self->trafficSide = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QGeoRouteParserPrivate::QGeoRouteParserPrivate()
extern "C" Q_DECL_EXPORT
QGeoRouteParserPrivate *ritual_ZN22QGeoRouteParserPrivateC1Ev() {
  return new CuteQGeoRouteParserPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoRouteParserPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoRouteParserPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoRouteParserPrivate>());
}
