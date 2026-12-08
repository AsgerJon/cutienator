//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible_base.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QAccessible::ActivationObserver that Python can take functions over in. Every QAccessible::ActivationObserver
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessible_ActivationObserverCall0)(const void *, bool, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessible_ActivationObserver : public QAccessible::ActivationObserver {
public:
  using QAccessible::ActivationObserver::ActivationObserver;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN11QAccessible18ActivationObserver26accessibilityActiveChangedEb")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  void QAccessible::ActivationObserver::accessibilityActiveChanged(bool
  //      active)
  void accessibilityActiveChanged(bool active) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessible_ActivationObserverCall0 cuteCall = reinterpret_cast<CuteQAccessible_ActivationObserverCall0>(taken[0]);
      cuteCall(this, active, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessible::ActivationObserver::~ActivationObserver()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAccessible18ActivationObserverD1Ev(
    QAccessible::ActivationObserver *self) {
  delete self;
}

//  void QAccessible::ActivationObserver::accessibilityActiveChanged(bool
//      active)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAccessible18ActivationObserver26accessibilityActiveChangedEb(
    QAccessible::ActivationObserver *self,
    bool active) {
  self->accessibilityActiveChanged(active);
}

//  QAccessible::ActivationObserver::ActivationObserver()
extern "C" Q_DECL_EXPORT
QAccessible::ActivationObserver *ritual_ZN11QAccessible18ActivationObserverC1Ev() {
  return new CuteQAccessible_ActivationObserver();
}

//  a Python function taken by a CuteQAccessible_ActivationObserver, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessible_ActivationObserver(
    QAccessible::ActivationObserver *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessible_ActivationObserver *>(self)->take(key, call);
}

//  the QMetaType of QAccessible::ActivationObserver, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessible_ActivationObserver() {
  return new QMetaType(QMetaType::fromType<QAccessible::ActivationObserver>());
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
