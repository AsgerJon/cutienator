//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextinterface_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickTextInterface that Python can take functions over in. Every QQuickTextInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickTextInterfaceCall0)(const void *, int *);
class CuteQQuickTextInterface : public QQuickTextInterface {
public:
  using QQuickTextInterface::QQuickTextInterface;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QQuickTextInterface10invalidateEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QQuickTextInterface::invalidate()
  void invalidate() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickTextInterfaceCall0 call = reinterpret_cast<CuteQQuickTextInterfaceCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  void QQuickTextInterface::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickTextInterface10invalidateEv(
    QQuickTextInterface *self) {
  self->invalidate();
}

//  a Python function taken by a CuteQQuickTextInterface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTextInterface(
    QQuickTextInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTextInterface *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTextInterface::QQuickTextInterface()
extern "C" Q_DECL_EXPORT
QQuickTextInterface *ritual_ZN19QQuickTextInterfaceC1Ev() {
  return new CuteQQuickTextInterface();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextInterface, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextInterface() {
  return new QMetaType(QMetaType::fromType<QQuickTextInterface>());
}
