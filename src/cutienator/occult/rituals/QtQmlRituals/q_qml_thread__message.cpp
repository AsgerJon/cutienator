//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlthread_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlthread_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQmlThread::Message that Python can take functions over in. Every QQmlThread::Message
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlThread_MessageCall0)(const void *, QQmlThread *, int *);
class CuteQQmlThread_Message : public QQmlThread::Message {
public:
  using QQmlThread::Message::Message;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10QQmlThread7Message4callEPS_")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QQmlThread::Message::call(QQmlThread *a0)
  void call(QQmlThread *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlThread_MessageCall0 call = reinterpret_cast<CuteQQmlThread_MessageCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
  }
};

//  QQmlThread::Message::Message()
extern "C" Q_DECL_EXPORT
QQmlThread::Message *ritual_ZN10QQmlThread7MessageC1Ev() {
  return new CuteQQmlThread_Message();
}

//  QQmlThread::Message::~Message()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlThread7MessageD1Ev(QQmlThread::Message *self) {
  delete self;
}

//  void QQmlThread::Message::call(QQmlThread *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlThread7Message4callEPS_(
    QQmlThread::Message *self,
    QQmlThread *a0) {
  self->call(a0);
}

//  reads the data member Message * QQmlThread::Message::next
extern "C" Q_DECL_EXPORT
QQmlThread::Message *ritual_get_10QQmlThread7Message4next(
    QQmlThread::Message *self) {
  return self->next;
}

//  writes the data member Message * QQmlThread::Message::next
extern "C" Q_DECL_EXPORT
void ritual_set_10QQmlThread7Message4next(
    QQmlThread::Message *self,
    QQmlThread::Message *value) {
  self->next = value;
}

//  a Python function taken by a CuteQQmlThread_Message, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlThread_Message(
    QQmlThread::Message *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlThread_Message *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlThread::Message, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlThread_Message() {
  return new QMetaType(QMetaType::fromType<QQmlThread::Message>());
}
