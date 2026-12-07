//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrunnable.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qrunnable.h>
#include <cstring>

//  A QRunnable::QGenericRunnable that Python can take functions over in. Every QRunnable::QGenericRunnable
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRunnable_QGenericRunnableCall0)(const void *, int *);
class CuteQRunnable_QGenericRunnable : public QRunnable::QGenericRunnable {
public:
  using QRunnable::QGenericRunnable::QGenericRunnable;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QRunnable3runEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QRunnable::QGenericRunnable::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQRunnable_QGenericRunnableCall0 call = reinterpret_cast<CuteQRunnable_QGenericRunnableCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QRunnable::QGenericRunnable::run();
  }
};

//  QRunnable::QGenericRunnable::~QGenericRunnable()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnable16QGenericRunnableD1Ev(
    QRunnable::QGenericRunnable *self) {
  delete self;
}

//  void QRunnable::QGenericRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnable16QGenericRunnable3runEv(
    QRunnable::QGenericRunnable *self) {
  self->run();
}

//  reads the data member HelperBase * QRunnable::QGenericRunnable::runHelper
extern "C" Q_DECL_EXPORT
QRunnable::QGenericRunnable::HelperBase *ritual_get_9QRunnable16QGenericRunnable9runHelper(
    QRunnable::QGenericRunnable *self) {
  return self->runHelper;
}

//  writes the data member HelperBase *
//      QRunnable::QGenericRunnable::runHelper
extern "C" Q_DECL_EXPORT
void ritual_set_9QRunnable16QGenericRunnable9runHelper(
    QRunnable::QGenericRunnable *self,
    QRunnable::QGenericRunnable::HelperBase *value) {
  self->runHelper = value;
}

//  a Python function taken by a CuteQRunnable_QGenericRunnable, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRunnable_QGenericRunnable(
    QRunnable::QGenericRunnable *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRunnable_QGenericRunnable *>(self)->take(key, call);
}

//  void QRunnable::QGenericRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QRunnable16QGenericRunnable3runEv(
    QRunnable::QGenericRunnable *self) {
  self->QRunnable::QGenericRunnable::run();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRunnable::QGenericRunnable, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRunnable_QGenericRunnable() {
  return new QMetaType(QMetaType::fromType<QRunnable::QGenericRunnable>());
}
