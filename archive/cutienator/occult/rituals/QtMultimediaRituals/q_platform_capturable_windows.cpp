//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformcapturablewindows_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformcapturablewindows_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qcapturablewindow.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qcapturablewindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>
#include <QtMultimedia/QCapturableWindow>
#include <QtCore/QString>

//  A QPlatformCapturableWindows that Python can take functions over in. Every QPlatformCapturableWindows
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QCapturableWindow> * (*CuteQPlatformCapturableWindowsCall0)(const void *, int *);
typedef bool (*CuteQPlatformCapturableWindowsCall1)(const void *, const QCapturableWindowPrivate *, int *);
class CuteQPlatformCapturableWindows : public QPlatformCapturableWindows {
public:
  using QPlatformCapturableWindows::QPlatformCapturableWindows;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK26QPlatformCapturableWindows7windowsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QPlatformCapturableWindows13isWindowValidERK24QCapturableWindowPrivate")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QList<QCapturableWindow> QPlatformCapturableWindows::windows() const
  QList<QCapturableWindow> windows() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformCapturableWindowsCall0 cuteCall = reinterpret_cast<CuteQPlatformCapturableWindowsCall0>(taken[0]);
      const QList<QCapturableWindow> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformCapturableWindows::windows();
  }

  //  bool QPlatformCapturableWindows::isWindowValid(const
  //      QCapturableWindowPrivate &a0) const
  bool isWindowValid(const QCapturableWindowPrivate &a0) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformCapturableWindowsCall1 cuteCall = reinterpret_cast<CuteQPlatformCapturableWindowsCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformCapturableWindows::isWindowValid(a0);
  }
};

//  QPlatformCapturableWindows::QPlatformCapturableWindows()
extern "C" Q_DECL_EXPORT
QPlatformCapturableWindows *ritual_ZN26QPlatformCapturableWindowsC1Ev() {
  return new CuteQPlatformCapturableWindows();
}

//  QPlatformCapturableWindows::~QPlatformCapturableWindows()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QPlatformCapturableWindowsD1Ev(
    QPlatformCapturableWindows *self) {
  delete self;
}

//  QList<QCapturableWindow> QPlatformCapturableWindows::windows() const
extern "C" Q_DECL_EXPORT
QList<QCapturableWindow> *ritual_ZNK26QPlatformCapturableWindows7windowsEv(
    const QPlatformCapturableWindows *self) {
  return new QList<QCapturableWindow>(self->windows());
}

//  bool QPlatformCapturableWindows::isWindowValid(const
//      QCapturableWindowPrivate &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QPlatformCapturableWindows13isWindowValidERK24QCapturableWindowPrivate(
    const QPlatformCapturableWindows *self,
    const QCapturableWindowPrivate *a0) {
  return self->isWindowValid(*a0);
}

//  q23::expected<QCapturableWindow, QString>
//      QPlatformCapturableWindows::fromQWindow(QWindow *a0) const
extern "C" Q_DECL_EXPORT
q23::expected<QCapturableWindow, QString> *ritual_ZNK26QPlatformCapturableWindows11fromQWindowEP7QWindow(
    const QPlatformCapturableWindows *self,
    QWindow *a0) {
  return new q23::expected<QCapturableWindow, QString>(
      self->fromQWindow(
          a0));
}

//  a Python function taken by a CuteQPlatformCapturableWindows, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformCapturableWindows(
    QPlatformCapturableWindows *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformCapturableWindows *>(self)->take(key, call);
}

//  bool QPlatformCapturableWindows::isWindowValid(const
//      QCapturableWindowPrivate &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK26QPlatformCapturableWindows13isWindowValidERK24QCapturableWindowPrivate(
    const QPlatformCapturableWindows *self,
    const QCapturableWindowPrivate *a0) {
  return self->QPlatformCapturableWindows::isWindowValid(*a0);
}

//  a q23::expected<QCapturableWindow, QString> a ritual of
//      QPlatformCapturableWindows gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformCapturableWindows__q23_expected_QCapturableWindow_QString(
    q23::expected<QCapturableWindow, QString> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QCapturableWindow> QPlatformCapturableWindows::windows() const
extern "C" Q_DECL_EXPORT
QList<QCapturableWindow> *ritual_own_ZNK26QPlatformCapturableWindows7windowsEv(
    const QPlatformCapturableWindows *self) {
  return new QList<QCapturableWindow>(
      self->QPlatformCapturableWindows::windows());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformCapturableWindows, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformCapturableWindows() {
  return new QMetaType(QMetaType::fromType<QPlatformCapturableWindows>());
}
