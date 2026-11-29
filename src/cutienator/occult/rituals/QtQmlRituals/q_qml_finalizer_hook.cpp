//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlfinalizer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlfinalizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQmlFinalizerHook that Python can take functions over in. Every QQmlFinalizerHook
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlFinalizerHookCall0)(const void *, int *);
class CuteQQmlFinalizerHook : public QQmlFinalizerHook {
public:
  using QQmlFinalizerHook::QQmlFinalizerHook;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQmlFinalizerHook18componentFinalizedEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QQmlFinalizerHook::componentFinalized()
  void componentFinalized() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlFinalizerHookCall0 call = reinterpret_cast<CuteQQmlFinalizerHookCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QQmlFinalizerHook::~QQmlFinalizerHook()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlFinalizerHookD1Ev(QQmlFinalizerHook *self) {
  delete self;
}

//  void QQmlFinalizerHook::componentFinalized()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlFinalizerHook18componentFinalizedEv(
    QQmlFinalizerHook *self) {
  self->componentFinalized();
}

//  a Python function taken by a CuteQQmlFinalizerHook, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlFinalizerHook(
    QQmlFinalizerHook *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlFinalizerHook *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlFinalizerHook::QQmlFinalizerHook()
extern "C" Q_DECL_EXPORT
QQmlFinalizerHook *ritual_ZN17QQmlFinalizerHookC1Ev() {
  return new CuteQQmlFinalizerHook();
}

//  QList<QQmlFinalizerHook *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlFinalizerHook *> *ritual_list_make_QQmlFinalizerHook_ptr() {
  return new QList<QQmlFinalizerHook *>();
}

//  void QList<QQmlFinalizerHook *>::append(const QQmlFinalizerHook * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlFinalizerHook_ptr(
    QList<QQmlFinalizerHook *> *self,
    QQmlFinalizerHook *element) {
  self->append(element);
}

//  qsizetype QList<QQmlFinalizerHook *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlFinalizerHook_ptr(
    const QList<QQmlFinalizerHook *> *self) {
  return self->size();
}

//  const QQmlFinalizerHook * &QList<QQmlFinalizerHook *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlFinalizerHook *ritual_list_at_QQmlFinalizerHook_ptr(
    const QList<QQmlFinalizerHook *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlFinalizerHook *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlFinalizerHook_ptr(
    QList<QQmlFinalizerHook *> *self) {
  delete self;
}
