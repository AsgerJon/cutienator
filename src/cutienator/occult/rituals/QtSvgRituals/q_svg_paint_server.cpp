//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgpaintserver_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgpaintserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <cstring>

//  A QSvgPaintServer that Python can take functions over in. Every QSvgPaintServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QBrush * (*CuteQSvgPaintServerCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgPaintServerCall1)(const void *, int *);
class CuteQSvgPaintServer : public QSvgPaintServer {
public:
  using QSvgPaintServer::QSvgPaintServer;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QSvgPaintServer5brushEP8QPainterPK8QSvgNodeR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QSvgPaintServer4typeEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QBrush QSvgPaintServer::brush(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  QBrush brush(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgPaintServerCall0 call = reinterpret_cast<CuteQSvgPaintServerCall0>(taken[0]);
      const QBrush * given = call(this, p, node, &states, &handled);
      if (handled && given) return *given;
    }
    return QBrush();
  }

  //  Type QSvgPaintServer::type() const
  QSvgPaintServer::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgPaintServerCall1 call = reinterpret_cast<CuteQSvgPaintServerCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgPaintServer::Type>(given);
    }
    return QSvgPaintServer::Type();
  }
};

//  QSvgPaintServer::~QSvgPaintServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgPaintServerD1Ev(QSvgPaintServer *self) {
  delete self;
}

//  QBrush QSvgPaintServer::brush(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN15QSvgPaintServer5brushEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgPaintServer *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  return new QBrush(self->brush(p, node, *states));
}

//  Type QSvgPaintServer::type() const
extern "C" Q_DECL_EXPORT
QSvgPaintServer::Type ritual_ZNK15QSvgPaintServer4typeEv(
    const QSvgPaintServer *self) {
  return self->type();
}

//  a Python function taken by a CuteQSvgPaintServer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgPaintServer(
    QSvgPaintServer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgPaintServer *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSvgPaintServer::QSvgPaintServer()
extern "C" Q_DECL_EXPORT
QSvgPaintServer *ritual_ZN15QSvgPaintServerC1Ev() {
  return new CuteQSvgPaintServer();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgPaintServer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgPaintServer() {
  return new QMetaType(QMetaType::fromType<QSvgPaintServer>());
}
