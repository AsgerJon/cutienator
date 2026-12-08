//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuahistoryreadresponse_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpcUa/qopcuahistoryreadresponse.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/private/qopcuahistoryreadresponse_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QOpcUaHistoryReadResponsePrivate that Python can take functions over in. Every QOpcUaHistoryReadResponsePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQOpcUaHistoryReadResponsePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQOpcUaHistoryReadResponsePrivate : public QOpcUaHistoryReadResponsePrivate {
public:
  using QOpcUaHistoryReadResponsePrivate::QOpcUaHistoryReadResponsePrivate;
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
      CuteQOpcUaHistoryReadResponsePrivateCall0 cuteCall = reinterpret_cast<CuteQOpcUaHistoryReadResponsePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QOpcUaHistoryReadResponse *QOpcUaHistoryReadResponsePrivate::q_func()
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadResponse *ritual_ZN32QOpcUaHistoryReadResponsePrivate6q_funcEv(
    QOpcUaHistoryReadResponsePrivate *self) {
  return self->q_func();
}

//  const QOpcUaHistoryReadResponse
//      *QOpcUaHistoryReadResponsePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOpcUaHistoryReadResponse *ritual_ZNK32QOpcUaHistoryReadResponsePrivate6q_funcEv(
    const QOpcUaHistoryReadResponsePrivate *self) {
  return self->q_func();
}

//  QOpcUaHistoryReadResponsePrivate::QOpcUaHistoryReadResponsePrivate(QOpcUa
//      HistoryReadResponseImpl *impl)
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadResponsePrivate *ritual_ZN32QOpcUaHistoryReadResponsePrivateC1EP29QOpcUaHistoryReadResponseImpl(
    QOpcUaHistoryReadResponseImpl *impl) {
  return new CuteQOpcUaHistoryReadResponsePrivate(impl);
}

//  QOpcUaHistoryReadResponsePrivate::~QOpcUaHistoryReadResponsePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpcUaHistoryReadResponsePrivateD1Ev(
    QOpcUaHistoryReadResponsePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQOpcUaHistoryReadResponsePrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpcUaHistoryReadResponsePrivate(
    QOpcUaHistoryReadResponsePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpcUaHistoryReadResponsePrivate *>(self)->take(key, call);
}

//  the QMetaType of QOpcUaHistoryReadResponsePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaHistoryReadResponsePrivate() {
  return new QMetaType(QMetaType::fromType<QOpcUaHistoryReadResponsePrivate>());
}
