//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlparserstatus.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlparserstatus.h>
#include <cstring>

//  A QQmlParserStatus that Python can take functions over in. Every QQmlParserStatus
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlParserStatusCall0)(const void *, int *);
typedef void (*CuteQQmlParserStatusCall1)(const void *, int *);
class CuteQQmlParserStatus : public QQmlParserStatus {
public:
  using QQmlParserStatus::QQmlParserStatus;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QQmlParserStatus::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlParserStatusCall0 call = reinterpret_cast<CuteQQmlParserStatusCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QQmlParserStatus::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlParserStatusCall1 call = reinterpret_cast<CuteQQmlParserStatusCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QQmlParserStatus::QQmlParserStatus()
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_ZN16QQmlParserStatusC1Ev() {
  return new CuteQQmlParserStatus();
}

//  QQmlParserStatus::~QQmlParserStatus()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlParserStatusD1Ev(QQmlParserStatus *self) {
  delete self;
}

//  void QQmlParserStatus::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlParserStatus10classBeginEv(QQmlParserStatus *self) {
  self->classBegin();
}

//  void QQmlParserStatus::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlParserStatus17componentCompleteEv(
    QQmlParserStatus *self) {
  self->componentComplete();
}

//  a Python function taken by a CuteQQmlParserStatus, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlParserStatus(
    QQmlParserStatus *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlParserStatus *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member quintptr QQmlParserStatus::d
extern "C" Q_DECL_EXPORT
quintptr ritual_get_16QQmlParserStatus1d(QQmlParserStatus *self) {
  return self->d;
}

//  writes the data member quintptr QQmlParserStatus::d
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlParserStatus1d(
    QQmlParserStatus *self,
    quintptr value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlParserStatus, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlParserStatus() {
  return new QMetaType(QMetaType::fromType<QQmlParserStatus>());
}
