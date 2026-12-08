//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/qhttpserver.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_http_server_set_missing_handler,
//  ritual_cute_http_server_add_after_request_handler, written by hand on
//  2026-12-08 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#include <QtHttpServer/qhttpserver.h>
#include <QtCore/qstring.h>
#include <QtHttpServer/qhttpserverrequest.h>

//  const QMetaObject *QHttpServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QHttpServer10metaObjectEv(
    const QHttpServer *self) {
  return self->metaObject();
}

//  void *QHttpServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QHttpServer11qt_metacastEPKc(
    QHttpServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHttpServer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QHttpServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QHttpServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHttpServer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QHttpServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHttpServer::tr(s, c, n));
}



//  QHttpServer::QHttpServer(QObject *parent)
extern "C" Q_DECL_EXPORT
QHttpServer *ritual_ZN11QHttpServerC1EP7QObject(QObject *parent) {
  return new QHttpServer(parent);
}

//  QHttpServer::~QHttpServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QHttpServerD1Ev(QHttpServer *self) {
  delete self;
}

//  QHttpServerRouter *QHttpServer::router()
extern "C" Q_DECL_EXPORT
QHttpServerRouter *ritual_ZN11QHttpServer6routerEv(QHttpServer *self) {
  return self->router();
}

//  const QHttpServerRouter *QHttpServer::router() const
extern "C" Q_DECL_EXPORT
const QHttpServerRouter *ritual_ZNK11QHttpServer6routerEv(
    const QHttpServer *self) {
  return self->router();
}

//  void QHttpServer::clearMissingHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QHttpServer19clearMissingHandlerEv(QHttpServer *self) {
  self->clearMissingHandler();
}



//  bool QHttpServer::handleRequest(const QHttpServerRequest &request,
//      QHttpServerResponder &responder)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QHttpServer13handleRequestERK18QHttpServerRequestR20QHttpServerResponder(
    QHttpServer *self,
    const QHttpServerRequest *request,
    QHttpServerResponder *responder) {
  return self->handleRequest(*request, *responder);
}

//  void QHttpServer::missingHandler(const QHttpServerRequest &request,
//      QHttpServerResponder &responder)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QHttpServer14missingHandlerERK18QHttpServerRequestR20QHttpServerResponder(
    QHttpServer *self,
    const QHttpServerRequest *request,
    QHttpServerResponder *responder) {
  self->missingHandler(*request, *responder);
}


#if QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Written by hand on 2026-12-08, for QHttpServer.setMissingHandler and
//  QHttpServer.addAfterRequestHandler with a handler of Python: Qt's
//  public templates with a functor of C++ that calls 'call' with 'key'
//  and what Qt hands it, laid out as Qt lays out the arguments of a slot:
//  'args[0]' no place of a return value, 'args[i]' the address of
//  argument i. Qt makes its own slot object of the functor and calls it
//  while 'context' lives. 'drop' is called with 'key' when the last copy
//  of the functor goes, as the shared pointer counts the copies, so
//  Python holds its handler exactly as long as Qt keeps it.
#include <QtHttpServer/qhttpserverresponder.h>
#include <QtHttpServer/qhttpserverresponse.h>
#include <memory>

extern "C" Q_DECL_EXPORT
void ritual_cute_http_server_set_missing_handler(
    QHttpServer *self,
    const QObject *context,
    void (*call)(void *, void **),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  self->setMissingHandler(
      context,
      [call, held](const QHttpServerRequest &request,
                   QHttpServerResponder &responder) {
        void *args[] = {
            nullptr, const_cast<QHttpServerRequest *>(&request),
            &responder};
        call(held.get(), args);
      });
}

extern "C" Q_DECL_EXPORT
void ritual_cute_http_server_add_after_request_handler(
    QHttpServer *self,
    const QObject *context,
    void (*call)(void *, void **),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  self->addAfterRequestHandler(
      context,
      [call, held](const QHttpServerRequest &request,
                   QHttpServerResponse &response) {
        void *args[] = {
            nullptr, const_cast<QHttpServerRequest *>(&request),
            &response};
        call(held.get(), args);
      });
}
